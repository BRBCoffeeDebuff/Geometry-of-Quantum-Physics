"""Extremize one temporal match at fixed radial law. c=1 in test units."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import sqrt,pi
from scipy.linalg import expm
from scipy.stats import binom
rng=np.random.default_rng(70008)
def match(w,p,t):
    return abs(np.exp(-1j*np.outer(t,w))@p)**2
def moment(x,p):
    return p@((x-p@x)**2)
def analyze(x,y,p,t):
    L=np.ptp(x)
    X=x[:,None]-x
    Y=y[:,None]-y
    assert max((abs(Y)-abs(X)).ravel())<1e-9
    lo=match(x,p,t)[0]
    val=match(y,p,t)[0]
    err=val-lo
    assert abs(p@np.cos(t*Y)@p-val)<1e-9
    V=moment(x,p)
    W=moment(y,p)
    D=V-W
    C=abs(p@((x-p@x)*(y-p@y)))
    dist=min(moment(x-y,p),moment(x+y,p))
    lower=t*t*np.sinc(t*L/pi)*D
    upper=t*t*D
    assert err>=lower-1e-9 and err<=upper+1e-9
    assert abs(dist-(V+W-2*C))<1e-9
    assert dist*(V+W+2*C)<=L*L*D+1e-9
    assert dist<=L*sqrt(max(D,0))+1e-9
    if V>1e-10:
        assert dist<=L*L*(err+1e-12)/(V*t*t*np.sinc(t*L/pi))+1e-9
    return dict(delay=t,reference=lo,match=val,excess=err,lower=lower,upper=upper,variance=V,
                deficit=D,fit_squared=dist)
x=np.array([1.,2.,3.])
p=np.array([.25,.50,.25])
t0=pi/4
data=[]
for key,y in [('linear',x),('reversed',7-x),('flat end',np.array([1.,2.,2.])),('folded',abs(x-2)),
              ('slow',.7*x),('offset',4.13+x),('massive',np.sqrt(4+x*x))]:
    result=analyze(x,y,p,t0)
    a=np.sqrt(p)
    prob=abs(a@expm(-1j*t0*np.diag(y))@a)**2
    assert abs(result['match']-prob)<1e-9
    data.append(dict(case=key,**result))
save('fastlight-data',data)
random=[]
for k in range(1500):
    m=rng.integers(2,22)
    R=np.sort(rng.uniform(.1,3.,size=m))
    g=rng.dirichlet(np.ones(m))
    slopes=rng.uniform(-1,1,m-1) if k%2 else rng.choice([-1.,1.],m-1)
    w=np.r_[0.,np.cumsum(slopes*np.diff(R))]
    dt=rng.uniform(.1,.97)*pi/np.ptp(R)
    ans=analyze(R,w,g,dt)
    random.append(dict(index=k,excess=ans['excess'],below=ans['excess']-ans['lower'],
                       above=ans['upper']-ans['excess'],fit_squared=ans['fit_squared'],
                       bound=np.ptp(R)*sqrt(max(0,ans['deficit']))))
save('fastlight-random',random)
# Convergence of a continuous shell distribution, with independent angular projection.
def integral(n,m):
    z,g=np.polynomial.legendre.leggauss(n)
    r=2+z
    g=g/2
    u,v=np.polynomial.legendre.leggauss(m)
    w=np.sqrt(1+r*r)
    full=g@np.exp(1j*(r[:,None]*u*3.5-t0*w[:,None]))@(v/2)
    projected=g@(np.sinc(3.5*r/pi)*np.exp(-1j*t0*w))
    out=analyze(r,w,g,t0)
    assert abs(out['reference']-np.sinc(t0/pi)**2)<1e-9
    return dict(n=n,angles=m,match=out['match'],spatial=abs(full)**2,angle_error=abs(full-projected))
rows=[integral(n,m) for n in (8,16,32,64) for m in (6,12,24,48)]
assert rows[-1]['angle_error']<1e-9 and abs(rows[-1]['match']-rows[-5]['match'])<1e-9
save('fastlight-grid',rows)
# Directional law w=k_z passes the full beat support test. Temporal comparison can beat the radial bound.
# Exact uniform direction on each shell. Independent samples.
N=150000
R=rng.choice(x,p=p,size=N)
z=rng.uniform(-1,1,N)
T=np.exp(-1j*t0*R*z)
direction=(p@np.sinc(x*t0/pi))**2
assert abs(T.mean()-p@np.sinc(x*t0/pi))<5*T.std(ddof=1)/sqrt(N)
assert direction<data[0]['match']
# A frequency splitting at fixed radius defeats the beat cap.
assert match(np.array([-1.,1.]),np.array([.5,.5]),t0)[0]<.6
zero=analyze(np.ones(2),np.full(2,2.),np.full(2,.5),t0)
assert abs(zero['match']-1)<1e-9
# Two equal shells at x=0,1. At 2pi a half rate gives zero instead of one.
tt=np.linspace(0,2*pi,241)
full=match([0,1],[.5,.5],tt)
half=match([0,.5],[.5,.5],tt)
assert half[-1]<1e-9 and full[-1]>1-1e-9
save('fastlight-controls',[dict(case='directional',analytic=direction,observed=abs(T.mean())**2,n=N,
                                se_amplitude=T.std(ddof=1)/sqrt(N)),
                          dict(case='late full',analytic=1.,observed=full[-1],n=0,se_amplitude=0.),
                          dict(case='late half',analytic=0.,observed=half[-1],n=0,se_amplitude=0.)])
trials=[]
for name,rate in [('null',.8*data[0]['match']+.006),('alternative',.8*data[2]['match']-.006)]:
    N=1600
    risk=binom.sf(1039,N,rate) if name=='null' else binom.cdf(1039,N,rate)
    assert risk<.001
    v=rng.binomial(N,rate,50000)
    se=sqrt(rate*(1-rate)/N/len(v))
    assert abs(v.mean()/N-rate)<5*se
    trials.append(dict(case=name,N=N,cut=1040,risk=risk,rate=rate,batches=len(v),mean=v.mean()/N,se=se,
                       reject=np.mean(v>=1040)))
save('fastlight-trials',trials)
fig,(a,b)=figure('fastlight','At short delays the fastest change selects a linear spectrum',(10.6,4))
t=np.linspace(0,pi/2,301)
for key,w,col in [('linear',x,blue),('flat end',[1,2,2],orange),('folded',[1,0,1],green)]:
    a.plot(t/pi,match(w,p,t),color=col,label=key)
a.axvline(.25,color=gray,ls=':')
a.set(xlabel='delay in units of π',ylabel='three-shell match',ylim=(.1,1.22))
a.legend(ncol=3,fontsize=9)
b.plot(tt/pi,full,color=blue,label='full speed')
b.plot(tt/pi,half,color=orange,label='half speed')
b.axvspan(1,2,color=gray,alpha=.1)
b.set(xlabel='delay in units of π',ylabel='two-shell match',ylim=(-.03,1.22))
b.legend(ncol=2,fontsize=9)
finish(fig,'fastlight')
