"""Angular speed, area and independent polarization overlap comparisons."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from math import sqrt
rng=np.random.default_rng(69019)
tol=1e-9
pi=np.pi
models={'ordinary':(1,sqrt(2),1),'two outputs':(1,0,1),'extra middle':(1,2.4,1),
        'warped':(1,2*sqrt(2),4)}
def vector(t,p,w):
    x=np.cos(t/2)
    y=np.sin(t/2)*np.exp(1j*p)
    v=np.stack([x*x,x*y,y*y],axis=-1)*np.asarray(w)
    return v/np.linalg.norm(v,axis=-1,keepdims=True)

def rayrate(t,w):
    # derivative of relative azimuth acts by m = 0,1,2
    v=vector(t,0,w)
    p=abs(v)**2
    mu=p@np.arange(3.)
    var=np.sum(p*(np.arange(3.)-mu[...,None])**2,axis=-1)
    return np.sqrt(var)/np.sin(t)
def speed(t,w,d):
    # Independently differentiate by symmetric projective chord.
    x=vector(t-d,0,w)
    y=vector(t+d,0,w)
    return np.linalg.norm(y-x,axis=-1)/(2*d)
def linked(v,u):
    return np.sum(u.conj()*v,axis=-1)
def flux(w,N):
    p=pi*np.arange(2*N)/N
    points=vector(np.linspace(0,pi,N+1)[:,None]+0*p,p,w)
    a,b=points[:-1],points[1:]
    c=np.roll(b,-1,axis=1)
    d=np.roll(a,-1,axis=1)
    z=linked(a,b)*linked(b,c)*linked(c,d)*linked(d,a)
    return np.angle(z).sum()/(2*pi)
def frame(t,p):
    x=np.c_[np.cos(t)*np.cos(p),np.cos(t)*np.sin(p),-np.sin(t)]
    y=np.c_[-np.sin(p),np.cos(p),np.zeros_like(t)]
    return (x+1j*y)/sqrt(2)

rows=[]
test=[]
t=np.linspace(.0001,pi-.0001,16001)
for name,w in models.items():
    z=rayrate(t,w)
    for d in [.1,.01,.001,.0001]:
        probe=t[(t>.2)&(t<pi-.2)][::20]
        err=max(abs(speed(probe,w,d)-rayrate(probe,w)))
        if d==.0001:assert err<1e-6
        test.append(dict(case=name,step=d,error=err))
    for n in [8,16,32,64,128]:
        f=flux(w,n)
        assert abs(f+2)<tol
        x,G=np.polynomial.legendre.leggauss(n)
        energy=(G*rayrate(np.arccos(x),w)**2).sum()
        if n==128: assert abs(energy-1)<tol
        a,b=vector(np.array([pi/2,pi/2]),np.array([0.,pi/2]),w)
        c,e=vector(np.array([pi/2,pi/2]),np.array([0.,pi]),w)
        rows.append(dict(case=name,steps=n,C=f,mean_square_sum=energy,
                        sampled_peak=max(z),xy=abs(np.vdot(a,b))**2,opposite=abs(np.vdot(c,e))**2))
save('slowbend-data',rows)
save('slowbend-steps',test)
# Cross-check coordinate formulas against real-space directions and frames.
p=rng.uniform(0,2*pi,1000)
q=rng.uniform(0,2*pi,1000)
s=np.arccos(rng.uniform(-1,1,len(p)))
t=np.arccos(rng.uniform(-1,1,len(p)))
cos=np.cos(s)*np.cos(t)+np.sin(s)*np.sin(t)*np.cos(p-q)
value=((1+cos)/2)**2
pol=abs(linked(frame(s,p),frame(t,q)))**2
assert max(abs(pol-value))<tol
checks=[]
for name,w in models.items():
    a=vector(s,p,w)
    b=vector(t,q,w)
    eta=(1+.6*np.cos(s))*np.exp(1j*np.sin(p)*np.sin(s))
    aa=a*eta[:,None]
    z=abs(linked(a,b))**2
    zd=abs(linked(aa/np.linalg.norm(aa,axis=1)[:,None],b))**2
    err=max(abs(z-value))
    if name=='ordinary':assert err<tol
    assert max(abs(zd-z))<tol and max(abs(z-abs(linked(a.conj(),b.conj()))**2))<tol
    checks.append(dict(case=name,n=len(p),max_deviation=err,mean_deviation=abs(z-value).mean(),
                       gain_error=max(abs(zd-z)),frame_error=max(abs(pol-value))))
save('slowbend-checks',checks)
trials=[]
for label,r in [('minimum',.19),('other',.02)]:
    K=50000
    n=600
    risk=binom.cdf(65,n,r) if label=='minimum' else binom.sf(65,n,r)
    assert risk<.001
    x=rng.binomial(n,r,K)
    se=sqrt(r*(1-r)/(n*K))
    assert abs(x.mean()/n-r)<5*se
    trials.append(dict(case=label,N=n,cut=65,acceptance=r,risk=risk,batches=K,
                  simulated=x.mean()/n,se=se,reject_fraction=(x<=65).mean()))
save('slowbend-trials',trials)
fig,(a,b)=figure('slowbend','Same total twist and mean squared change, different peak speeds',(10.6,4.1))
t=np.linspace(.0001,pi-.0001,601)
for (name,w),color in zip(models.items(),[blue,orange,gray,green]):
    a.plot(t*180/pi,rayrate(t,w),label=name,color=color)
    x=vector(pi/2,0,w)
    y=vector(np.full_like(t,pi/2),t,w)
    b.plot(t*180/pi,abs(y@x.conj())**2,color=color)
a.legend(fontsize=8,loc='upper right')
a.set(xlabel='polar angle (degrees)',ylabel='ray angle per radian',xticks=[0,45,90,135,180],ylim=(0,1.52))
b.set(xlabel='equatorial separation (degrees)',ylabel='matched fraction before loss',xticks=[0,45,90,135,180])
finish(fig,'slowbend')
