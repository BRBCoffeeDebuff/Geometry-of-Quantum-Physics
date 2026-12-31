"""Rotation of a joint spectrum, and a noncompact counterexample."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import pi,sqrt,factorial
from scipy.special import spherical_jn
from scipy.stats import binom,poisson
rng=np.random.default_rng(70007)
def norm(z):
    return np.linalg.norm(z,axis=-1)
def s(x):
    return np.sinc(x/pi)
def sphere(L):
    z,w=np.polynomial.legendre.leggauss(L)
    z=np.r_[(z-1)/2,(z+1)/2]
    w=np.tile(w,2)/4
    M=2*L
    t=np.arange(M)*2*pi/M
    a=np.sqrt(1-z*z)
    return np.stack([(a[:,None]*np.cos(t)).ravel(),(a[:,None]*np.sin(t)).ravel(),
                     np.repeat(z,M)],axis=1),np.repeat(w/M,M)
def jump(X):
    r=norm(X)
    return s(r)+1j*spherical_jn(1,r)*np.divide(X[...,0],r,out=np.zeros_like(r),where=r>0)
def characteristic(X):
    return np.exp(.5*(jump(X)-1))
carrier=np.array([2.,-3.,1.])
X=rng.normal(size=(50,3))
X[0]=0
t=rng.uniform(-2,2,len(X))
target=.3*s(norm(X))*np.exp(-1j*t)+.7*s(2*norm(X))*np.exp(-4j*t)
checks=[]
for L in [6,12,24,48]:
    n,w=sphere(L)
    Y=np.exp(1j*X@n.T)
    ans=.3*(Y@w)*np.exp(-1j*t)+.7*((Y**2)@w)*np.exp(-4j*t)
    m=Y@(w*(1+n[:,0]))
    # Coupling the frequency to the hemisphere leaves equal-time data unchanged.
    z=np.sign(n[:,2])
    r=np.linspace(0,6,61)
    def component(d):
        return np.exp(1j*r[:,None]*n[:,d]-1j*z)@w
    D=component(2)
    E=component(0)
    err=max(abs(D-s(r/2)*np.cos(r/2-1)))
    err2=max(abs(E-s(r)*np.cos(1)))
    H=ans*np.exp(1j*X@carrier)
    checks.append(dict(L=L,modes=len(n),shell=max(abs(ans-target)),jump=max(abs(m-jump(X))),
                       carrier=max(abs(abs(H)**2-abs(ans)**2)),north=err,east=err2))
assert max(list(checks[-1].values())[2:])<1e-9
save('roundwave-checks',checks)
# Recover the real spatial amplitude through the zeros, starting at +1.
rows=[]
r=np.linspace(0,9,181)
f=.3*s(r)+.7*s(2*r)
for i,x in enumerate(r):
    rows.append(dict(r=x,amplitude=f[i],modulus=abs(f[i]),intensity=f[i]**2,
                     north=(s(x/2)*np.cos(x/2-1))**2,east=(s(x)*np.cos(1))**2))
assert max(abs(f-abs(f)))>.1
save('roundwave-data',rows)
def loop(g):
    return g[0]*g[1]*g[2]
Z=np.array([[2.5,0.,0.],[2.5,0.,0.],[-5.,0.,0.]])
B=loop(characteristic(Z))
assert B.imag>0 and abs(loop(characteristic(-Z))-B.conjugate())<1e-9
assert abs(loop(characteristic(Z)*np.exp(1j*Z@carrier))-B)<1e-9
cuts=[]
for N in [0,1,2,3,4,6,8,10,12]:
    def F(Y):
        v=jump(Y)
        w=np.array([.5**k/factorial(k) for k in range(N+1)])
        return sum(b*v**k for k,b in enumerate(w))/sum(w)
    d=np.linspace(0,8,401)
    x=np.stack([d,0*d,0*d],axis=1)
    y=np.roll(x,1,axis=1)
    gap=max(abs(abs(F(x))**2-abs(F(y))**2))
    assert gap<=8*poisson.sf(N,.5)+1e-9
    cuts.append(dict(cut=N,span=gap,tail_bound=8*poisson.sf(N,.5),imag=loop(F(Z)).imag))
save('roundwave-cut',cuts)
# Generate random sums directly, without Bessel functions.
samples=[]
for key in ['symmetric','dipole']:
    N=200000
    k=rng.poisson(.5,N)
    idx=np.repeat(np.arange(N),k)
    h=rng.random(len(idx))
    a=2*(np.sqrt(h) if key=='dipole' else h)-1
    b=np.sqrt(1-a*a)*np.cos(rng.uniform(0,2*pi,len(idx)))
    for d,U in enumerate([a,b]):
        y=np.bincount(idx,weights=U,minlength=N)
        for r in (2.5,5.):
            z=np.exp(1j*y*r)
            goal=characteristic(np.eye(3)[d]*r) if key=='dipole' else np.exp(.5*(s(r)-1))
            se=z.std(ddof=1)/sqrt(N)
            assert abs(z.mean()-goal)<5*se
            samples.append(dict(case=key,axis='xy'[d],r=r,N=N,re=z.real.mean(),im=z.imag.mean(),
                                expected_re=goal.real,expected_im=goal.imag,se=se))
save('roundwave-sample',samples)
trials=[]
for name,p in [('null',.5025),('alternative',.5*(1+.8*B.imag-.005))]:
    N=12000
    risk=binom.sf(6239,N,p) if name=='null' else binom.cdf(6239,N,p)
    assert risk<.001
    x=rng.binomial(N,p,50000)
    se=sqrt(p*(1-p)/N/len(x))
    assert abs(x.mean()/N-p)<5*se
    trials.append(dict(case=name,N=N,cut=6240,risk=risk,rate=p,batches=len(x),mean=x.mean()/N,
                       se=se,reject=np.mean(x>=6240)))
save('roundwave-trials',trials)
fig,(a,b)=figure('roundwave','Equal spatial matches can hide a preferred direction',(10.35,4))
for k,c,label in [('north',orange,'along z, delayed'),('east',blue,'along x, delayed')]:
    a.plot([v['r'] for v in rows],[v[k] for v in rows],color=c,label=label)
r=np.linspace(0,9,181)
a.plot(r,s(r)**2,color=green,ls='--',label='either axis, zero delay')
a.set(xlabel='separation',ylabel='match with a hemisphere frequency tag')
a.legend(fontsize=9)
t=np.linspace(0,pi,201)
x=np.stack([np.cos(t),np.sin(t),0*t],axis=1)*2.5
b.plot(t*180/pi,abs(characteristic(x))**2,color=blue,label='pair intensity')
b.plot(t*180/pi,(characteristic(x)**2*characteristic(-2*x)).imag,color=orange,label='imaginary loop signal')
b.set(xticks=[0,45,90,135,180],xlabel='angle from the preferred axis (degrees)',ylabel='unbounded spectrum',ylim=(-.18,.59))
b.legend(fontsize=9)
finish(fig,'roundwave')
