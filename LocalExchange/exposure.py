"""Exposure of a mark. All finite windows start with an empty auxiliary."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp
from scipy.linalg import expm
rng=np.random.default_rng(630301)
def requirements(d):
    return 1-np.sqrt(max(0.,1-d*d))
def bright(L,det,scale=1.,exact=False):
    def rhs(t,z):
        a,b,w=z
        v=.5*scale/np.cosh(.5*t)
        return [-1j*v*b,-1j*(v*a+det*b),abs(b)**2]
    def shape(t):
        u=2*det
        return np.array([(1j*u-np.tanh(.5*t))/(1+1j*u),-1j/(np.cosh(.5*t)*(1+1j*u))])
    init=np.r_[shape(-2*L) if exact else [1.+0j,0j],0j]
    sol=solve_ivp(rhs,(-2*L,2*L),init,rtol=2.e-13,atol=3.e-15,method='DOP853',dense_output=True)
    assert sol.success
    if exact:
        ts=np.linspace(-2*L,2*L,601)
        err=np.max(abs(sol.sol(ts)[:2]-shape(ts)))
        assert err<1.e-8
        return err
    return sol.y[:,-1],sol.sol
def measure(v,r):
    a,b,w=v
    return abs(np.sqrt(1-r)-1j*np.sqrt(r)*a)**2/2,r*abs(b)**2,r*w.real
def midpoint(L,det,n):
    dt=4*L/n
    t=-2*L+dt*(np.arange(n)+.5)
    v=.5/np.cosh(.5*t)
    a=1.+0j;b=0j;w=0.
    z=det/2
    k=np.hypot(v,z)
    p=np.exp(-1j*dt*z)
    c=p*np.cos(dt*k);s=-1j*p*np.sin(dt*k)/k
    # midpoint constant-H exponentials, trapezoidal integration of occupation
    for u,f,h in zip(c-z*s,c+z*s,v*s):
        w+=abs(b)**2
        a,b=u*a+h*b,h*a+f*b
    return np.array([a,b,(w+.5*abs(b)**2)*dt])
data=[];profiles=[]
for L in [2,4,6,8,10,12,16]:
    for h,scale in [(.75,1.),(.75,1.1),(.9,1.)]:
        A,left=bright(L,h-.25,scale)
        B,right=bright(L,h-1.25,scale)
        analytic=bright(L,h-.25,1.,True)
        for r in [0.,.1,.25,.5,.8]:
            p,x,u=measure(A,r);q,y,v=measure(B,r)
            signal=abs(p-q)
            ov=1-r+r*np.vdot(A[:2],B[:2])
            assert requirements(signal)<=1-ov.real+1.e-8<=np.sqrt(u*v)+2.e-8
            data.append(dict(L=L,span=4*L,h=h,scale=scale,r=r,plus_low=p,plus_high=q,
                             signal=signal,down_low=x,down_high=y,cost_low=u,cost_high=v,
                             needed=requirements(signal),ideal_profile_error=analytic))
        if L==6 and h==.75 and scale==1.:
            target=A
            for t in np.linspace(-12,12,601):
                a,b=left(t),right(t)
                profiles.append(dict(t=t,down=.5*abs(a[1])**2,ideal=.25/np.cosh(.5*t)**2,
                                     change=1-(.5+.5*np.vdot(a[:2],b[:2])).real,cost=a[2].real*.5))
save('exposure-data',data);save('exposure-series',profiles)
steps=[]
for n in [256,1024,4096,16384,65536,131072]:
    test=midpoint(6,.5,n)
    steps.append(dict(n=n,vector=np.linalg.norm(target[:2]-test[:2]),cost=abs(target[2]-test[2])/2))
assert max(steps[-1]['vector'],steps[-1]['cost'])<1.e-8
save('exposure-steps',steps)
def randomtest(j):
    # 3 marked and 3 unmarked states. Control acts on both.
    Q=np.diag([0.]*3+[1.]*3)
    z=np.eye(6,dtype=complex)[0]
    sol=[];cost=[];ctrl=[]
    for k in range(10):
        m=rng.normal(size=(6,6))+1j*rng.normal(size=(6,6))
        ctrl.append((m+m.conj().T)/8)
    for d in [.25,1.25]:
        x=z.copy();w=0.
        for m in ctrl:
            H=m-d*Q
            # integrate the occupation exactly in the eigenbasis
            e,U=np.linalg.eigh(H);y=U.conj().T@x
            t=.2
            u=t*(e[:,None]-e[None,:])/2
            w+=t*np.vdot(y,(U.conj().T@Q@U*np.sinc(u/np.pi)*np.exp(1j*u))@y).real
            x=expm(-1j*t*H)@x
        sol.append(x);cost.append(w)
    diff=abs(1-np.vdot(*sol));bound=np.sqrt(cost[0]*cost[1])
    assert diff<=bound+1.e-8
    return dict(test=j,diff=diff,bound=bound)
checks=[randomtest(j) for j in range(32)]
# Deliberate tag in the marked subspace. Common-control assumption fails.
u=expm(-1j*np.pi/2*np.array([[0,1],[1,0]]))
checks.append(dict(test='tag',diff=abs(1-u[0,0]),bound=0.))
save('exposure-tests',checks)
fig,(a,b)=figure('exposure','A smoother pulse reduces the time with a missing mark',size=(10,3.8))
t=np.array([z['t'] for z in profiles])
a.plot(t,[z['down'] for z in profiles],color=blue,label='Truncated smooth pulse')
a.plot(t,np.where(abs(t)<=np.pi,.375*np.cos(t/2)**2,0.),ls='--',color=orange,label='Square cycle')
a.set(xlabel='Time from midpoint',ylabel='Probability of absence',ylim=(0,.49))
a.legend(fontsize=8)
r=np.linspace(0,.5,200)
b.plot(2*r,2*np.sqrt(r*(1-r)),color=blue,label='Infinite pulse limit')
sel=[z for z in data if z['L']==6 and z['h']==.75 and z['scale']==1. and z['r']<=.5]
b.scatter([z['cost_low'] for z in sel],[z['signal'] for z in sel],color=green,label='Finite simulations')
b.scatter([3*np.pi/8],[1],marker='s',color=orange,label='Square cycle')
b.set(xlabel='Mean integrated absence × frequency gap',ylabel='Probability difference',ylim=(-.04,1.10),xlim=(-.05,1.28))
b.legend(fontsize=8,loc='lower right')
finish(fig,'exposure')
print(sel[-1],steps[-1])
