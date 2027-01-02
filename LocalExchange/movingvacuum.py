"""Visible spectral positivity in moving frames. Programmed signs, no counter model."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from math import sqrt
rng=np.random.default_rng(70020)
def unit(x):
    return x/np.linalg.norm(x,axis=-1,keepdims=True)
def curl(k):
    x,y,z=k
    return 1j*np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
def fraction(x,p,beta):
    return p@np.maximum(0,1-x/beta)/2
beta=.9
data=[]
grid=[]
for label,x,p in [('fast',[1.],[1.]),('two speeds',[1.,.5],[.6,.4]),
                  ('below resolution',[1.,.91],[.1,.9]),('moment only',[.5,2.],[.8,.2])]:
    x,p=np.array(x),np.array(p)
    exact=fraction(x,p,beta)
    for n in (30,300,3000):
        u=2*(np.arange(n)+.5)/n-1
        mid=p@np.mean(x[:,None]<beta*u,axis=1)
        assert abs(mid-exact)<=1/n+1e-9
        grid.append(dict(case=label,n=n,estimate=mid,exact=exact,error=abs(mid-exact)))
    for n in (10000,100000,400000):
        k=unit(rng.normal(size=(n,3)))
        v=beta*unit(rng.normal(size=(n,3)))
        w=rng.choice(x,p=p,size=n)
        hits=w-np.sum(k*v,axis=1)<0
        se=sqrt(exact*(1-exact)/n)
        assert abs(hits.mean()-exact)<5*se+1e-9
        data.append(dict(case=label,draws=n,exact=exact,mean=hits.mean(),se=se,
                         squared=p@((x-1)**2),upper=2*(1-beta*(1-2*exact))))
save('movingvacuum-data',data)
save('movingvacuum-grid',grid)
rows=[]
for j in range(1500):
    x=rng.lognormal(size=rng.integers(2,19))
    p=rng.dirichlet(np.ones(len(x)))
    x=x*rng.uniform(.2,1)/sqrt(p@(x*x))
    b=rng.uniform(.1,.999)
    d=fraction(x,p,b)
    ms=p@((x-1)**2)
    bound=2*(1-b*(1-2*d))
    assert ms<=bound+1e-9
    rows.append(dict(index=j,speed=b,negative=d,squared=ms,bound=bound))
save('movingvacuum-random',rows)
# Complex transverse transition and a slow response sharing Faraday but missing Ampere.
res=[]
for v in (1.,.5):
    for j in range(200):
        k=rng.normal(size=3)
        w=v*np.linalg.norm(k)
        C=curl(k)
        E=unit(C@(rng.normal(size=3)+1j*rng.normal(size=3)))
        B=C@E/(1j*w)
        gap=np.linalg.norm(-1j*w*E-C@B)/w
        assert abs(gap-abs(1-v**-2))<1e-9
        assert np.linalg.norm(k@B)+np.linalg.norm(k@E)<1e-9
        assert np.linalg.norm(-1j*w*E-v*v*C@B)<1e-9
        res.append(dict(speed=v,index=j,relative_gap=gap,faraday=np.linalg.norm(C@E-1j*w*B)))
save('movingvacuum-amplitudes',res)
# Curl-filtered massive sector. ell=mu=c=1. A second curl removes the longitudinal electric mode.
controls=[]
for r in np.geomspace(.05,5,81):
    k=r*unit(rng.normal(size=3))
    C=curl(k)
    BB=C@C
    EE=BB+np.eye(3)
    KB=C+C@C@C
    MB=BB+C@BB@C
    ME=BB+C@EE@C
    assert np.linalg.norm(C@KB-MB)<1e-9
    assert np.linalg.norm(ME@k)<1e-9
    assert np.linalg.norm(C@ME@C-r*r*BB-(1+r*r)*C@BB@C)<1e-9
    x=np.array([1.,np.hypot(1,r)/r])
    p=np.array([1.,r*r])/(1+r*r)
    assert fraction(x,p,beta)==0
    assert abs(p@(x*x)-1-1/(1+r*r))<1e-9
    controls.append(dict(k=r,slow_negative=0.,massive_fraction=p[1],
                         normalized_second=p@(x*x),longitudinal_raw=np.linalg.norm(EE@k)/r))
save('movingvacuum-contacts',controls)
trials=[]
for label,d,err in [('free',0.,.004),('mixture',fraction(np.array([1.,.5]),np.array([.6,.4]),beta),-.004)]:
    z=.8*d+err
    risk=binom.sf(17,600,z) if err>0 else binom.cdf(17,600,z)
    assert risk<.001
    b=rng.binomial(600,z,50000)
    se=sqrt(z*(1-z)/600/len(b))
    assert abs(b.mean()/600-z)<5*se
    trials.append(dict(case=label,N=600,cut=18,rate=z,risk=risk,batches=len(b),observed=b.mean()/600,se=se))
save('movingvacuum-trials',trials)
fig,(a,b)=figure('movingvacuum','A moving reference reveals slow components but misses a massive one',(11.5,4.15))
u=np.linspace(.1,1,451)
for v,col,key in [(.5,blue,'slow speed 0.5'),(.91,orange,'slow speed 0.91')]:
    a.plot(u,.2*np.maximum(1-v/u,0),color=col,label=key)
a.axvline(.9,color=gray,ls=':')
a.set(xlabel='reference speed as fraction of front speed',ylabel='negative fraction',title='Forty percent weight in a slower wave')
a.legend()
r=[q['k'] for q in controls]
b.semilogx(r,[q['massive_fraction'] for q in controls],color=green,label='extra massive fraction')
b.semilogx(r,[q['normalized_second'] for q in controls],color=orange,label='normalized second moment')
b.axhline(1,color=gray,ls=':')
b.set(xlabel='wave number',ylabel='dimensionless value',title='A higher derivative in the field contact',ylim=(-.05,2.5))
b.legend(ncol=2,fontsize=9)
finish(fig,'movingvacuum')
