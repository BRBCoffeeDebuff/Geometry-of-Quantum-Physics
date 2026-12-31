"""Causal cosine comparison with arbitrary visible mode weights. Front c=1."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from math import sqrt,pi
from scipy.stats import binom
rng=np.random.default_rng(70014)
def matrix(k,m=2.,a=1.2,v=.5):
    return np.array([[k*k,1j*a*k],[-1j*a*k,m*m+(v*k)**2]])
def coupled(k,t):
    w,g=np.linalg.eigh(matrix(k))
    return abs(g[0])**2@np.cos(np.sqrt(np.maximum(0,w))*t)
def direct(k,t):
    I=np.eye(2)
    return expm(t*np.block([[0*I,I],[-matrix(k),0*I]]))[0,0].real
def pair(k,t):
    return .6*np.cos(k*t)+.4*np.cos(k*t/2)
data=[]
for t in (.1,.5,1.,pi,6.):
    for k in (0,.0001,.01,.1,.5,1.,2.5,6.):
        w,g=np.linalg.eigh(matrix(k))
        z=abs(g[0])**2
        C=direct(k,t)
        assert abs(C-coupled(k,t))<1e-9
        assert abs(w@z-k*k)<1e-9
        data.append(dict(t=t,k=k,response=C,ideal=np.cos(k*t),frequency1=sqrt(w[0]),
                         frequency2=sqrt(w[1]),weight1=z[0],weight2=z[1],second=w@z))
save('fullspeed-data',data)
def defect(t):
    return .36*(1-np.sinc(t/pi)**2)
# Interpolate using exact even sampling identity in units y=k*t/pi.
series=[]
for name,F,D in [('coupled',coupled,defect(pi)),('mixed',pair,.3),('free',lambda k,t:np.cos(k*t),0.)]:
    for N in (20,100,500,2500):
        n=np.arange(1,N+1,dtype=float)
        d=1-(-1.)**n*np.array([F(i,pi) for i in n])
        assert min(d)>-1e-9
        eta=4/pi**2*sum(d/n**2)
        assert -1e-9<=D-eta<=8/pi**2/N+1e-9
        for y in (.25,.73,1.5,3.2):
            est=np.cos(pi*y)+2*y*np.sin(pi*y)/pi*sum(d/(n*n-y*y))
            bound=4*abs(y*np.sin(pi*y))/(pi*N*(1-(y/N)**2))
            err=abs(F(y,pi)-est)
            assert err<=bound+1e-9
            series.append(dict(law=name,N=N,y=y,error=err,bound=bound,curvature=eta,
                               exact=D,curvature_error=D-eta))
save('fullspeed-sums',series)
# Finite differences of the coupled generator, checked at decreasing steps.
control=[]
for t in (.25,1.,2.,pi):
    for h in (.1,.01,.001,.0001):
        estimate=1-2*(1-coupled(h,t))/(t*h)**2
        control.append(dict(t=t,h=h,estimate=estimate,limit=defect(t)))
    assert abs(estimate-defect(t))<2e-6
save('fullspeed-steps',control)
# Independent speed mixtures. Random unbounded-frequency continua at fixed k can fail locality.
rows=[]
for j in range(500):
    v=rng.uniform(size=rng.integers(2,16))
    v[0]=1
    p=rng.dirichlet(np.ones(len(v)))
    N=512
    n=np.arange(1,N+1)
    d=1-(-1.)**n*(np.cos(np.outer(n*pi,v))@p)
    err=(1-p@v**2)-4/pi**2*sum(d/n**2)
    z=rng.uniform(.01,.99)
    residual=p@np.cos(pi*z*v)-np.cos(pi*z)
    assert residual>=-1e-9 and -1e-9<=err<=8/(pi**2*N)
    rows.append(dict(index=j,defect=1-p@v**2,curvature_error=err,residual=residual))
save('fullspeed-random',rows)
# Broken controls. A signed local response and a bent frequency with low-k speed one.
assert np.cos(pi)+np.cos(pi)-np.cos(pi/2)<-1.9
assert abs(np.cos(pi*np.sqrt(2))+1)>.1
# Continuum of speeds from zero to one.
z,g=np.polynomial.legendre.leggauss(64)
assert max(abs((g/2)@np.cos(np.outer((1+z)/2,np.arange(20)))-np.sinc(np.arange(20)/pi)))<1e-9
trials=[]
for name,C,err in [('free',np.cos(pi),.01),('mixed',pair(1,pi),-.01)]:
    rate=.8*(1+C)/2+err
    risk=binom.sf(34,500,rate) if err>0 else binom.cdf(34,500,rate)
    assert risk<.001
    for n in (5000,50000):
        b=rng.binomial(500,rate,n)
        se=sqrt(rate*(1-rate)/500/n)
        assert abs(b.mean()/500-rate)<5*se
        trials.append(dict(case=name,N=500,cut=35,worst=rate,risk=risk,batches=n,observed=b.mean()/500,se=se))
save('fullspeed-trials',trials)
fig,(a,b)=figure('fullspeed','A uniform mode can stand still while the moving modes disagree',(11.4,4.2))
k=np.linspace(0,2,301)
a.plot(k,np.cos(pi*k),label='one speed',color=blue)
a.plot(k,pair(k,pi),label='two speeds',color=orange)
a.plot(k,[coupled(w,pi) for w in k],label='coupled',color=green)
a.set(xlabel='wave number',ylabel='return amplitude at time π',ylim=(-1.08,1.38))
a.legend(ncol=3,fontsize=9)
t=np.linspace(0,2*pi,301)
b.plot(t/pi,defect(t),color=green,label='coupled')
b.axhline(.3,label='two speeds',color=orange)
b.axhline(0,color=blue,label='one speed')
b.set(xlabel='time in units of π',ylabel='fractional curvature deficit',ylim=(-.03,.48))
b.legend(ncol=3,fontsize=9)
finish(fig,'fullspeed')
