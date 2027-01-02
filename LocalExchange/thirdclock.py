"""Interrupt a pole swap on one qubit. Calibrate the same ray-speed cap on two and four modes."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.linalg import expm
from scipy.optimize import minimize
from scipy.integrate import solve_ivp

name='thirdclock'
rng=np.random.default_rng(75013)
pi=np.pi
s2=np.sqrt(2.)
P=np.array([[[0.,1.],[1.,0.]],[[0.,-1j],[1j,0.]],[[1.,0.],[0.,-1.]]])
X,Y,N=np.eye(3)
M=(X+Y)/s2
axes=np.array([X,M,Y])


def sqrt_rho(r):
    q=(np.eye(2)+np.einsum('i,ijk->jk',r,P))/2
    d,v=np.linalg.eigh(q)
    return (v*np.sqrt(d))@v.conj().T


def targets(a):
    # Row at each end chosen so the global endpoint is pure with that arm.
    p=sqrt_rho(a*X)
    q=sqrt_rho(a*Y)
    T=[np.outer([1.,0.],s2*p[0]),p,np.eye(2)/s2,q,np.outer([0.,1.],s2*q[1])]
    return [v.ravel() for v in T]


def step(x,y):
    overlap=np.vdot(x,y)
    assert abs(overlap.imag)<1.e-10 and overlap.real>=0
    orth=y-overlap*x
    v=orth/np.linalg.norm(orth)
    return 1j*(np.outer(v,x.conj())-np.outer(x,v.conj()))


def arm(v):
    mat=v.reshape(2,2)
    return np.einsum('kij,ji->k',P,mat@mat.conj().T).real


def partner(a):
    g=np.arcsin(a)
    times=[pi/4,g/2,g/2,pi/4]
    targets4=targets(a)
    wave=targets4[0]
    ode=wave.copy()
    trace=[]
    out=[]
    generators=[]
    elapsed=0.
    for i,(t,left,right) in enumerate(zip(times,targets4,targets4[1:])):
        H=step(left,right)
        spectrum=np.linalg.eigvalsh(H)
        assert max(abs(H-H.conj().T).ravel())<1.e-10
        assert max(abs(spectrum-[-1.,0.,0.,1.]))<1.e-9
        for u in range(4):
            for v in range(4):
                generators.append(dict(a=a,segment=i+1,duration=t,row=u,col=v,
                                       real=H[u,v].real,imag=H[u,v].imag))
        for tau in np.linspace(0,t,25):
            z=expm(-1j*tau*H)@wave
            r=arm(z)
            var=np.linalg.norm(H@z)**2-(np.vdot(z,H@z).real)**2
            assert abs(var-1.)<1.e-8
            trace.append(dict(a=a,segment=i+1,time=elapsed+tau,x=r[0],y=r[1],z=r[2],
                              purity=(1+r@r)/2,variance=var))
        ode=solve_ivp(lambda t,y:-1j*H@y,[0.,t],ode,rtol=1.e-11,atol=1.e-13,
                      method='DOP853').y[:,-1]
        wave=expm(-1j*t*H)@wave
        elapsed+=t
        assert max(np.linalg.norm(wave-right),np.linalg.norm(ode-right))<1.e-8
        out.append(arm(wave))
    assert np.linalg.norm(out[-1]+N)<1.e-9
    return np.array(out[:3]),trace,generators


def spheres(z):
    return np.column_stack([np.sin(z[:3])*np.cos(z[3:]),np.sin(z[:3])*np.sin(z[3:]),
                            np.cos(z[:3])])


def weights(k):
    return np.array([1.,-s2*k,1.])


def score(R,k):
    return weights(k)@np.sum(axes*R,axis=1)


def solve(a,slack=0.,runs=28):
    k=np.sqrt(1-a*a)
    s=np.sin(2*slack)
    d=np.cos(np.arcsin(a)+2*slack)
    def caps(z):
        A,B,C=spheres(z)
        return np.array([A[2]+s,A@B-d,B@C-d,s-C[2]])
    trials=[]
    fails=0
    for i in range(runs):
        start=rng.uniform([0.,0.,0.,-pi,-pi,-pi],[pi,pi,pi,pi,pi,pi])
        result=minimize(lambda z:-score(spheres(z),k),start,
                        bounds=[(0.,pi)]*3+[(-4*pi,4*pi)]*3,
                        constraints=[dict(type='ineq',fun=caps)],method='SLSQP',
                        options={'ftol':1.e-12,'maxiter':350})
        if result.success and min(caps(result.x))>=-1.e-9:
            trials.append(-result.fun)
        else:
            fails+=1
    return max(trials),min(trials),fails,sum(abs(q-max(trials))>1.e-5 for q in trials)


def saturated(a,sign):
    k=np.sqrt(1-a*a)
    b=M*sign
    sep=(X-Y)/s2
    return np.array([k*b+a*sep,b,k*b-a*sep])


data=[]
traces=[]
generators=[]
for a in [.02,.10,.179,.225,.28,.30,1/3,.4,.5,.70710678118655,.85]:
    k=np.sqrt(1-a*a)
    R,tr,gen=partner(a)
    S=score(R,k)
    assert np.linalg.norm(R-[a*X,0*N,a*Y])<1.e-9 and abs(S-2*a)<1.e-9
    for sign in [-1.,1.]:
        Q=saturated(a,sign)
        assert abs(score(Q,k)-s2*a)<1.e-10 and np.min(Q[[0,2]]@Q[1])>=k-1.e-10
    best,worst,fail,sub=solve(a)
    if a<=1/3:
        assert abs(best-s2*a)<1.e-5
    data.append(dict(a=a,gamma=np.arcsin(a),four_mode=S,planar_attained=s2*a,search=best,
                     worst=worst,failed=fail,suboptimal=sub,guaranteed=int(a<=1/3)))
    if a==.30:
        traces=tr
        generators=gen
save(name+'-data',data)
save(name+'-trace',traces)
save(name+'-generators',generators)

a=.30
g=np.arcsin(a)
k=np.cos(g)
slack=[]
for e in [0.,.001,.002,.005,.01,.025]:
    eta=2*e+.001
    ap=np.sin(g+2*e+eta)
    kp=np.cos(g+2*e+eta)
    upper=s2*(ap+abs(kp-k))+2*eta
    best,worst,fail,sub=solve(a,e,14)
    if ap<=1/3:
        assert best<=upper+1.e-7
    slack.append(dict(added=e,a_prime=ap,upper=upper if ap<=1/3 else '',search=best,
                      failed=fail,suboptimal=sub))
save(name+'-slack',slack)
n=16384
coef=weights(k)
cut=slack[1]['upper']+.006*sum(abs(coef))+np.sqrt(2*(coef@coef)*np.log(1000)/n)
tests=[]
# Remove the speed cap, keep exact pure qubits and reproduce all three means.
# Choose antipodal pairs on the equator independently at the three stops.
for label,means,bias in [('boundary',[a/s2,0.,a/s2],0.),('boundary adverse',[a/s2,0.,a/s2],.003),
                         ('partner',[a,0.,a],0.),('partner adverse',[a,0.,a],-.003),
                         ('free pure',[a,0.,a],0.)]:
    p=(1+np.array(means))/2+bias*np.sign(coef)
    values=(2*rng.binomial(n,p,size=(20000,3))/n-1)@coef
    tests.append(dict(case=label,n=n,mean=values.mean(),cut=cut,
                      reject=(values>cut).sum(),repeats=len(values)))
save(name+'-trials',tests)

fig,(l,r)=figure(name,'The same speed limit permits different intermediate signals',(11.7,4.3))
t=np.array([v['time'] for v in traces])
for component,col in [('x',blue),('y',orange),('purity',green)]:
    l.plot(t,[v[component] for v in traces],color=col,lw=2.2,
           label=component.upper() if len(component)==1 else 'Visible purity')
for j in [24,49,74]:
    l.axvline(t[j],color=gray,ls=':',lw=.9)
l.set(xlim=(0,t[-1]),ylim=(-.05,1.1),xlabel='Time at unit maximum ray speed',
      ylabel='Visible signal',title='Four-mode pulse, observe just one pair of arms')
l.legend(loc='center left',fontsize=8)
q=np.linspace(0,1/3,200)
r.plot(q,s2*q,color=blue,lw=2.4,label='Pure two-mode ceiling')
r.plot(q,2*q,color=orange,lw=2.4,label='Four-mode construction')
r.scatter([v['a'] for v in data if v['guaranteed']],[v['search'] for v in data if v['guaranteed']],
          ec=blue,fc='white',s=28,label='Unrestricted two-mode search',zorder=4)
r.vlines(.30,s2*.30,.60,color=gray,ls='--')
r.set(xlim=(0,.35),ylim=(0,.71),xlabel='Sine of the inner angular allowance',
      ylabel='Three-reading score',title='A gap even with random pure paths')
r.legend(loc='upper left',fontsize=8)
finish(fig,name)
