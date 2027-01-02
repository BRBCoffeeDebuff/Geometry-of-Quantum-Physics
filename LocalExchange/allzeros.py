"""Prepare a rotation from componentwise deficits and two totals. No score ordering."""
from common import np,save,figure,finish,green,orange,blue,gray
from scipy.linalg import expm
from scipy.integrate import solve_ivp
name='allzeros'
def velocity(z,p):
    X=abs(z)**2
    taking=X<p
    B=np.sum(np.where(taking,0,X),axis=1)
    A=np.sqrt(np.maximum(0,p-X))
    C=np.sum(np.sqrt(X)*A,axis=1)/B
    D=np.sqrt(np.maximum(0,(1-np.sum(A*A,axis=1))/B-C*C))
    return np.where(taking,-A*z/abs(z),(C+1j*D)[:,None]*z)
def generator(z,v):
    def proj(x):
        return np.outer(x,x.conj())/np.vdot(x,x)
    return proj(z+1j*v)-proj(z-1j*v)
def search(z,H):
    def mark(t,y):
        return min((y*z.conj()).real/abs(z))
    mark.terminal=True
    s=solve_ivp(lambda t,y:-1j*H@y,(0,np.pi/2),z,events=mark,
             method='DOP853',rtol=5e-13,atol=5e-15,max_step=.025)
    assert s.success and s.status==1
    return s.t[-1],s.y[:,-1]
def wave(n,p,rng):
    z=rng.normal(size=(n,len(p)))+1j*rng.normal(size=(n,len(p)))
    return z/np.linalg.norm(z,axis=1,keepdims=True)
rng=np.random.default_rng(8501)
cases=[[.7,.3],[.6,.3,.1],[.24,.75,.01],[.24,.01,.75],[.4,.3,.2,.1],[.125]*8]
rows=[]
controls=[]
for case in cases:
    p=np.array(case)
    m=len(p)
    z=wave(40,p,rng)
    if m==3:
        # Symmetric extra preparations with two equal deficits in the first two arms.
        if p[0]==.6:
            p=np.array([.375,.375,.25])
            z[:2]=np.sqrt(np.array([[.125,.125,.75],[.125+1.e-8,.125-1.e-8,.75]]))
    vs=velocity(z,p)
    for i,(r,v) in enumerate(zip(z,vs)):
        H=generator(r,v)
        err=max(abs(H@r-1j*v))
        assert err<1e-8
        T,y=search(r,H)
        X=abs(r)**2
        target=np.arcsin(np.sqrt((X/p).min()))
        sel=X<p
        nulls=[]
        for j in np.flatnonzero(sel):
            s=np.arcsin(np.sqrt(X[j]/p[j]))
            nulls.append(abs((expm(-1j*H*s)@r)[j]))
        assert max(max(nulls),abs(T-target))<1e-8
        w=int(np.argmin(X/p))
        assert abs(y[w])<1e-8
        rows.append(dict(m=m,p1=p[0],p2=p[1],case=i,contacts=sum(sel),T=T,err=abs(T-target),
                null=max(nulls),generator=err,first_zero=sum(abs(y)<1e-9),
                speed=np.sqrt(max(0.,1-abs(np.vdot(r,v))**2))))
        # Freeze the controller, perturb phases of the input only.
        phases=rng.normal(size=m)
        for sigma in (0.,.001,.01):
            wv=r*np.exp(1j*sigma*phases)
            pv=(H@H)@wv
            def power(s):
                return abs((wv+(np.cos(s)-1)*pv-1j*np.sin(s)*(H@wv))[w])**2
            controls.append(dict(m=m,p1=p[0],case=i,phase=sigma,original_winner=w+1,
                                  scheduled_power=power(target)))
save(name+'-checks',rows)
save(name+'-phase',controls)
data=[]
trials=[]
fig,(a,b)=figure(name,'A rotation can meet every scheduled zero',(11.,4.2))
p=np.array([.4,.35,.25])
z=np.sqrt([.08,.21,.71]).astype(complex)
v=velocity(z[None,:],p)[0]
s=np.linspace(0,np.pi/2,401)
u=abs(np.cos(s[:,None])*z+np.sin(s[:,None])*v)**2
for j,col in enumerate([blue,orange,green]):
    a.plot(s,u[:,j],color=col,label=f'Port {j+1}')
    if abs(z[j])**2<p[j]:
        a.axvline(np.arcsin(abs(z[j])/np.sqrt(p[j])),ls=':',color=col)
a.set(title='Two potential dark times',xlabel='Time × speed bound',ylabel='Intensity fraction')
a.legend(loc='center left',fontsize=9)
for ii,p in enumerate((np.array(cases[2]),np.array(cases[3]))):
    N=2**18
    z=wave(N,p,rng)
    v=velocity(z,p)
    X=abs(z)**2
    # Now use independent score formula only to identify time for the readout.
    W=np.argmin(X/p,axis=1)
    R=np.min(X/p,axis=1)
    hit=np.sqrt(1-R[:,None])*z+np.sqrt(R[:,None])*v
    q=abs(hit)**2
    planned=(X-R[:,None]*p)/(1-R[:,None])
    assert max(abs(q.sum(axis=1)-1))<1e-10
    assert max(q[np.arange(N),W])<1e-20
    event=(W==0)&(R>.55)
    for label,y in [('all',q[:,1]),('plan',planned[:,1])]:
        rate=np.mean(event&(y>.5))
        data.append(dict(p2=p[1],method=label,N=N,first=np.mean(W==0),timed=np.mean(event),
                     event=rate,SE=np.sqrt(rate*(1-rate)/N),
                     min_event=np.mean(event&(y>.54)),max_event=np.mean(event&(y>.46)),
                     mean_if_first_and_late=y[event].mean()))
    b.hist(q[event,1],bins=np.linspace(0,1,31),weights=np.ones(sum(event))/sum(event),
           color=[blue,orange][ii],alpha=.73,label=f'Input 2 at {p[1]:.0%}')
b.axvline(.5,color=gray,ls=':')
b.set(xlabel='Intensity left in port 2',ylabel='Fraction per bin within the late group',title='Port 1 first and late, three ports')
b.legend(fontsize=9)
finish(fig,name)
save(name+'-data',data)
gap=.24*.45**2*.5
n=int(np.ceil(8*np.log(1000)/gap**2))
for tag,p1,p2 in [('endpoints',.24*.45**2*.25,.24*.45**2*.75),('fixed',.5,.5)]:
    a=rng.binomial(n,p1,20000)
    b=rng.binomial(n,p2,20000)
    trials.append(dict(model=tag,N_per=n,cut=gap/2,tests=len(a),exceeded=sum((b-a)/n>gap/2)))
save(name+'-trials',trials)
print(max(a['err'] for a in rows),max(a['null'] for a in rows))
for s in (0.,.001,.01):
    print(s,np.median([a['scheduled_power'] for a in controls if a['phase']==s]))
