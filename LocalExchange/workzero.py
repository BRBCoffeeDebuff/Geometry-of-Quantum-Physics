"""A sector offset in a cyclic work protocol and in an arm-selective interaction."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm,block_diag
from scipy.integrate import solve_ivp
from scipy.stats import binom

name='workzero'
rng=np.random.default_rng(71017)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
I=np.eye(2)
plus=np.ones(2)/np.sqrt(2)
ground=I[0]
labels=(.8,1.2)

def stages(v,t,z):
    e=np.diag([0.,v])
    return [e+t*X+z*I,e+.67*t*Y+z*I,e-.4*t*X+z*I]

def run(st,tol=None):
    u=np.eye(len(st[0]),dtype=complex)
    for dt,h in zip([.23,.49,.28],st):
        if tol is None:
            u=expm(-1j*dt*h)@u
        else:
            size=len(h)
            def rhs(_,x):
                return (-1j*h@x.reshape((size,size))).ravel()
            u=solve_ivp(rhs,(0,dt),u.ravel(),method='DOP853',rtol=tol,atol=tol/100).y[:,-1].reshape(u.shape)
    return u

rows=[]
echoes=[]
for v in labels:
    z=(v-1)*2.5*np.pi
    for t in [0.,.3,1.2,3.7]:
        first=stages(v,t,0.)
        second=stages(v,t,z)
        u,w=run(first),run(second)
        coarse=np.linalg.norm(run(second,1e-4)-w)
        fine=np.linalg.norm(run(second,1e-12)-w)
        assert fine<1e-9 and np.max(abs(abs(u)**2-abs(w)**2))<1e-12
        probs=np.array([.71,.29])
        for ini in range(2):
            for out in range(2):
                e0=v*ini
                e1=v*out
                p0,p1=probs[ini]*abs(u[out,ini])**2,probs[ini]*abs(w[out,ini])**2
                assert abs((e1+z)-(e0+z)-(e1-e0))<1e-12
                rows.append(dict(v=v,angle=t,initial=ini,final=out,p=p0,p_shift=p1,
                                 work=e1-e0,cyclic=(e1+z)-(e0+z),changed_end=e1+z-e0,
                                 coarse=coarse,fine=fine))
        for mode,side in [('common',second),('one_arm',first)]:
            joint=run([block_diag(h1,h2) for h1,h2 in zip(side,second)])
            psi=(joint@np.kron(plus,ground)).reshape(2,2)
            p=np.linalg.norm(plus@psi)**2
            assert abs(p-(1. if mode=='common' else .5))<1e-12
            echoes.append(dict(v=v,angle=t,mode=mode,p_plus=p))
save(name+'-data',rows)
save(name+'-echo',echoes)

controls=[]
for weight in [.5,.17]:
    for mode in ['common','one_arm']:
        p=sum(w*next(d['p_plus'] for d in echoes if d['v']==v and d['mode']==mode and d['angle']==3.7)
              for v,w in zip(labels,[weight,1-weight]))
        p=np.clip(p,0,1)
        for n in [200,20000]:
            pp=rng.binomial(n,p)/n
            assert abs(pp-p)<=5*np.sqrt(p*(1-p)/n)+1e-10
            worst=.98 if mode=='common' else .52
            tail=binom.cdf(149,200,worst) if mode=='common' else binom.sf(149,200,worst)
            risk=np.exp(-400*(worst-.75)**2)
            assert tail<=risk<.001
            controls.append(dict(weight=weight,mode=mode,n=n,p=p,observed=pp,
                                 worst=worst,risk200=risk,binomial200=tail))
save(name+'-trials',controls)

# A measurement forbidden by sector superselection. Coherently prepare and mix the labels.
mix=[]
for z in np.linspace(0,np.pi,101):
    u=expm(-1j*np.diag([-z,z]))
    p=abs(plus@u@plus)**2
    assert abs(p-np.cos(z)**2)<1e-12
    mix.append(dict(phase=z,coherent=p,allowed_p0=abs((u@plus)[0])**2))
save(name+'-mix',mix)

fig,(a,b)=figure(name,'When does the choice of energy zero leave a signal?',(11,4))
t=np.linspace(0,5,151)
for v,col in zip(labels,[blue,orange]):
    for z,ls in [(0.,'-'),((v-1)*2.5*np.pi,'')]:
        x=t if z==0 else t[::10]
        a.plot(x,[abs(run(stages(v,angle,z))[1,0])**2 for angle in x],ls=ls,
               marker='o' if z else None,mfc='none',color=col,
               label=f'scale {v:g}, '+('shifted' if z else 'unshifted'))
a.set(xlabel='Drive coefficient',ylabel='Excitation probability',title='The same cyclic work probabilities')
a.legend(fontsize=8)
z=np.linspace(0,np.pi,201)
b.plot(z,np.ones_like(z),color=blue,label='both arms')
b.plot(z,(1+np.cos(z))/2,color=orange,label='one arm')

b.plot([r['phase'] for r in mix],[r['coherent'] for r in mix],ls='--',color=gray,label='mix the two sectors')
b.axvline(np.pi/2,ls=':',color=gray)
b.set(xlabel='Magnitude of offset phase (radians)',ylabel='Plus probability',title='Three different physical controls')
b.legend(fontsize=8)
finish(fig,name)
