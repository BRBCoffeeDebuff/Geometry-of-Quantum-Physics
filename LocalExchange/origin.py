"""One return as a timing reference for another. All times divided by T."""
from common import np,save,figure,finish,blue,orange,green,gray
from numpy.polynomial.legendre import leggauss
from scipy.optimize import minimize_scalar
from functools import lru_cache
pi=np.pi
@lru_cache(None)
def grid(n):
    return leggauss(n)
def quad(a,b,n=24):
    u,w=grid(n)
    return a+(b-a)*(u+1)/2,w*(b-a)/2
def y(t,s):
    c=np.cos(2*pi*t)
    return np.where((t>=0)&(t<=1),(.5+c+1j*s*(1-c)/np.sqrt(2))/np.sqrt(1.5),0j)
def counters(t,r,ph,s):
    return abs((y(t,s)+np.array([[1],[-1]])*np.exp(1j*ph)*y(t-r,s))/2)**2
def joint(r,ph=pi/2,offset=0.,eff=1.,launch=0.,n=24):
    # Integrate the raw two-dimensional densities in each decision region.
    edges=sorted(set(np.clip([0,r,1,1+r,r/2-offset,1+r/2-offset],0,1+r)))
    ans=[]
    for s in (1,-1):
        hit=total=0.
        for a,b in zip(edges,edges[1:]):
            t,w=quad(a,b,n)
            c=counters(t,r,ph,s)
            cut=np.clip(((launch+t)+offset)-launch-r/2,0,1)
            for p,(x,z) in enumerate([(cut,1),(0,cut)]):
                u,v=quad(np.array(x)[...,None],np.array(z)[...,None],n)
                ref=(v*abs(y(u,s))**2).sum(axis=-1)
                hit+=w@(ref*c[p if s==1 else 1-p])
                total+=w@(ref*c.sum(axis=0))
        assert abs(total-1)<1.e-8 or n<12
        ans.append(eff**2*hit+(1-eff**2)/2)
    return ans
def reduced(r,ph=pi/2,offset=0.,eff=1.):
    if r>=1:return .5
    m=(1-r)/2
    pts=sorted(set(np.clip([-m,m,-.5-offset,.5-offset],-m,m)))
    score=0.
    for a,b in zip(pts,pts[1:]):
        x,w=quad(a,b,32)
        u=np.clip(x+.5+offset,0,1)
        F=u+np.sin(4*pi*u)/(8*pi)
        score+=w@((2*F-1)*np.sin(2*pi*x))
    return .5+eff**2*np.sin(ph)*np.sin(pi*r)*score/np.sqrt(2)
def overlap(v,n=32):
    t,w=quad(v,1,n)
    return abs(w@(y(t,1).conj()*y(t-v,-1)))
def bins(n):
    # Three aligned cells per unit, n subdivisions per cell. Count ties fairly.
    x=(np.arange(4*n)+.5)/(3*n)
    p,q=counters(x,1/3,pi/2,1)/(3*n)
    ref=abs(y(x[:3*n],1))**2/(3*n)
    f=np.r_[0,np.cumsum(ref)]
    def cdf(k):return f[np.clip(k,0,3*n)]
    left=np.arange(4*n)-n//2
    weight=(cdf(left)+cdf(left+1))/2
    return p@(1-weight)+q@weight
table=[]
for case,r,ph,offset,eff,launch in [
        *[('delay',x,pi/2,0,1,0) for x in (0.,.2,1/3,.5,.8,1.,1.25)],
        ('common',1/3,pi/2,0,1,17),('relative',1/3,pi/2,.2,1,0),
        ('lost',1/3,pi/2,0,.75,0),('real',1/3,0.,0,1,0)]:
    a,b=joint(r,ph,offset,eff,launch)
    s=reduced(r,ph,offset,eff)
    assert max(abs(a-s),abs(b-s))<1.e-8
    table.append(dict(test=case,delay=r,phase=ph,offset=offset,eff=eff,origin=launch,
                      low=a,high=b,reduced=s))
save('origin-data',table)
score=reduced(1/3)
steps=[]
for n in [4,8,16,32,64,128,256,512]:
    k=min(n,48)
    steps.append(dict(order=k,quadrature=abs(joint(1/3,n=k)[0]-score),
                      bins=3*n,binned=bins(n),absolute_error=abs(bins(n)-score)))
save('origin-steps',steps)
assert steps[-1]['absolute_error']<1.e-6
opt=minimize_scalar(lambda x:-overlap(x),bounds=(.001,.999),method='bounded')
assert opt.success and overlap(0)<1.e-12
curve=[]
for r in np.linspace(0,1,301):
    s=reduced(r)
    z=overlap(r)
    curve.append(dict(fraction=r,relative=s,trigger=.5+np.sin(pi*r)*(1+np.cos(pi*r))/(pi*np.sqrt(2)),
                      cross=z,two_ceiling=(1+np.sqrt(1-z**4))/2))
save('origin-series',curve)
fig,(A,B)=figure("origin","A second pulse can supply a time comparison",size=(10.2,3.7))
x=[v['fraction'] for v in curve]
for key,color,label in [('trigger',gray,'One pulse with trigger'),('relative',blue,'Two pulses, time difference')]:
    A.plot(x,[v[key] for v in curve],color=color,label=label)
A.scatter([1/3],[score],color=orange)
A.set(xlabel='Interferometer delay / duration',ylabel='Probability of correct decision',ylim=(.46,.95))
A.legend(fontsize=8)
B.plot(x,[v['cross'] for v in curve],color=green)
B.scatter([1/3],[overlap(1/3)],color=orange)
B.set(xlabel='Shift between candidate waves / duration',ylabel='Magnitude of wave overlap',ylim=(0,.85))
finish(fig,'origin')
print(score,opt.x,-opt.fun,overlap(1/3),steps[-1])
