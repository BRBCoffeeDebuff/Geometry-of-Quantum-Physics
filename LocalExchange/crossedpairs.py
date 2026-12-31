"""Compare signs on two pairs with distinct axes. Momentum labels in c=1 units."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import sqrt,pi,erf,exp
from collections import defaultdict
from scipy.stats import binom
tol=1e-9
rng=np.random.default_rng(69015)

def components(x,p,axis,shared,energy):
    J=(1-shared)*np.outer(p,p)+shared*np.diag(p)
    vals=[]
    for i,u in enumerate(x):
        for j,v in enumerate(x):
            if not J[i,j]:continue
            label=() if energy else tuple((u-v)*axis)
            vals.append(((u+v,)+label,sqrt(J[i,j])))
    return vals

def physical(A,B):
    # Full +/- matrices. Restrict each effect to conserved sectors.
    lab=[v[0] for v in A+B]
    z=np.array([v[1] for v in A+B])/sqrt(2)
    y=z.copy()
    y[len(A):]*=-1
    m=np.outer(z,z)-np.outer(y,y)
    mask=np.array([[a==b for b in lab] for a in lab])
    positive=np.maximum(0,np.linalg.eigvalsh(m*mask)).sum()
    return .5+.5*positive
def mass(A):
    p=defaultdict(float)
    for l,v in A:p[l]+=v*v
    return p
def aff(P,Q):return sum(sqrt(p*Q.get(x,0.)) for x,p in P.items())

def test(x,p,shared=0.,parallel=False,energy=False):
    A=components(x,p,np.array([1,0]),shared,energy)
    B=components(x,p,np.array([1,0] if parallel else [0,1]),shared,energy)
    s=physical(A,B)
    assert abs(2*s-1-aff(mass(A),mass(B)))<tol
    expect=1 if parallel or energy else shared+(1-shared)*sum(p**2)
    assert abs(2*s-1-expect)<tol
    return s
rows=[]
for x,p in [([1,3],[.8,.2]),([1,3],[.5,.5]),([1,2,3],[.1,.65,.25]),
             ([1,2,3,4],[.97,.01,.01,.01]),([5],[1.])]:
    x,p=np.array(x),np.array(p)
    for name,c,q,e in [('cross',0,False,False),('parallel',0,True,False),
                          ('shared',1,False,False),('energy only',0,False,True)]:
        s=test(x,p,c,q,e)
        rows.append(dict(case=name,law='/'.join(str(v) for v in p),
             success=s,equal_probability=(1-c)*sum(p*p)+c,largest=max(p)))
save('crossedpairs-data',rows)

# A square momentum reference with a coherent uniform superposition.
p=np.array([.8,.2])
x=np.array([1,3])
def smeared(axis,L):
    d=defaultdict(float)
    for (E,u,v),a in components(x,p,axis,0,False):
        for i in range(L):
            for j in range(L):
                d[E,u+i,v+j]+=a*a/L**2
    return d
ref=[]
for L in [1,2,3,4,6,8,16,32,64]:
    a=smeared(np.array([1,0]),L)
    b=smeared(np.array([0,1]),L)
    v=aff(a,b)
    assert abs(sum(a.values())-1)<tol and abs(sum(b.values())-1)<tol
    ref.append(dict(side=L,success=(1+v)/2,affinity=v))
save('crossedpairs-recoil',ref)

# Normal action of standard deviation s. Add isotropic Gaussian residual
# momentum with RMS per component a. Sum energy is independent of difference.
def analytic(s,a,t):
    lam=a*a
    D=lam*(lam+2*s*s)
    return sqrt(D/(D+s**4*np.sin(t)**2))
def integrate(s,a,t,N):
    L=9*sqrt(a*a+2*s*s)
    u=(np.arange(N)+.5)*(2*L/N)-L
    x,y=np.meshgrid(u,u)
    def density(th):
        j=x*np.cos(th)+y*np.sin(th)
        k=y*np.cos(th)-x*np.sin(th)
        return np.exp(-.5*(j*j/(a*a+2*s*s)+(k/a)**2))/(2*pi*a*sqrt(a*a+2*s*s))
    return np.sum(np.sqrt(density(0)*density(t)))*(2*L/N)**2
g=[]
for s in [.002,.01,.035]:
    for t in [pi/2,pi/6,pi/30,0]:
        a=.006
        v=analytic(s,a,t)
        for N in (64,128,256,512):
            z=integrate(s,a,t,N)
            if N==512: assert abs(v-z)<tol
            g.append(dict(sigma=s,residual=a,angle=t*180/pi,n=N,affinity=v,quadrature=z,
                          error=abs(v-z)))
save('crossedpairs-gaussian',g)
checks=[]
for n in (2,3,5,7):
    dev=[]
    for _ in range(80):
        p=rng.dirichlet(np.ones(n)*.4)
        s=test(np.arange(1,n+1),p)
        dev.append(abs((2*s-1)-sum(p*p)))
    checks.append(dict(test='matrix',n=n,count=len(dev),worst_error=max(dev)))
for theta in (90,30,12,2):
    sn=np.sin(theta*pi/180)
    gaps=[]
    for _ in range(100):
        # Independently discretized arbitrary residuals within radius R.
        # Use a second transverse axis with integer labels.
        R=.01
        x=np.sort(rng.uniform(.97,1.03,7))
        p=rng.dirichlet(np.ones(7))
        d=(x[:,None]-x[None,:]).ravel()
        joint=np.outer(p,p).ravel()
        h=.0005
        laws=[]
        for t in [0.,theta*pi/180]:
            # Round totals only after leaving room for possible rounding error.
            base=np.array([np.cos(t),np.sin(t)])
            phi=rng.random((len(d),9))*2*pi
            r=(R-h)*rng.random(phi.shape)**.5
            delta=r[...,None]*np.stack([np.cos(phi),np.sin(phi)],axis=2)
            uv=np.rint((d[:,None,None]*base+delta)/h).astype(int)
            a=defaultdict(float)
            for item,prob in zip(uv.reshape(-1,2),np.repeat(joint/9,9)):
                a[tuple(item)]+=prob
            laws.append(a)
        F=aff(*laws)
        near=joint[abs(d)<=2*R/sn].sum()
        maxmass=max(sum(p[(x>=u)&(x<=u+4*R/sn)]) for u in x)
        gaps.append(max(0.,F-near,near-maxmass))
    assert max(gaps)<tol
    checks.append(dict(test='angle',n=theta,count=len(gaps),worst_error=max(gaps)))
save('crossedpairs-checks',checks)
trials=[]
for name,r in [('null',.095),('near ideal',.01)]:
    n=500
    K=40000
    risk=binom.cdf(20,n,r) if name=='null' else binom.sf(20,n,r)
    assert risk<.001
    y=rng.binomial(n,r,K)
    se=sqrt(r*(1-r)/(K*n))
    assert abs(y.mean()/n-r)<5*se
    trials.append(dict(case=name,N=n,cut=20,error=r,risk=risk,batches=K,simulated=y.mean()/n,
                    se=se,pass_fraction=(y<=20).mean()))
save('crossedpairs-trials',trials)
fig,(a,b)=figure('crossedpairs','When can an observer tell two opposite pairs apart?',(10.4,4.1))
a.axhline(0,color=blue,alpha=.45)
a.axvline(0,color=orange,alpha=.55)
for axis,col,name,mark in [(np.array([1,0]),blue,'horizontal pair','o'),(np.array([0,1]),orange,'vertical pair','s')]:
    z=np.outer([-2.,0.,2.],axis)
    a.scatter(*z.T,s=[110,380 if mark=='o' else 140,110],label=name,c=col,marker=mark)
a.set(xlim=(-2.7,2.7),ylim=(-2.9,2.9),xlabel='total horizontal momentum',ylabel='total vertical momentum')
a.legend(fontsize=8,loc='lower right')
a.text(.16,.43,'only shared point',fontsize=9)
t=np.linspace(0,90,181)
for a0,c in [(.001,blue),(.006,orange),(.02,green)]:
    b.plot(t,[.5+.5*analytic(.01,a0,x*pi/180) for x in t],color=c,label=f'recoil spread {a0}')
b.set(xlabel='angle between axes (degrees)',ylabel='optimal sign success',ylim=(.49,1.03))
b.legend(fontsize=8,loc='lower left')
finish(fig,'crossedpairs')
