"""Cross-frequency stability from a single quarter-period reading."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import sqrt,pi,ceil
from scipy.linalg import expm
from scipy.stats import binom
rng=np.random.default_rng(70015)
p=pi/2
b=1-p/2
F=1/(1-1/pi**2)
K=4*F/(3*b)
def H(k,m,g,v):
    return np.array([[k*k,1j*g*m*k],[-1j*g*m*k,m*m+(v*k)**2]])
def diagonal(k,m,g,v):
    w,e=np.linalg.eigh(H(k,m,g,v))
    return np.sqrt(np.maximum(w,0)),abs(e[0])**2
def direct(k,t,m,g,v):
    I=np.eye(2)
    return expm(t*np.block([[0*I,I],[-H(k,m,g,v),0*I]]))[0,0].real
def D(t,m,g,v):
    return g*g*(1-np.sinc(t*m/(2*pi))**2)
def check(k,w,q,epsilon,d0,d1):
    x=w/k
    ms=q@((x-1)**2)
    resp=q@np.cos(p*x)
    n=ceil(1/k)
    assert q@(x**2)<=1+1e-9
    assert ms*b<=resp+1e-9
    assert pi*d1/4<=resp+1e-9 and resp<=pi*d1/3+1e-9
    assert d1<=n*n*F*d0+1e-9
    assert ms<=K*n*n*epsilon+1e-9
    return dict(k=k,calibration=epsilon,curvature=d1,held=resp,squared=ms,limit=K*n*n*epsilon)
data=[]
for m in (2.,.2,.02,.002):
    arg=(m,.6,.5)
    eps=direct(1.,p,*arg)
    for k in np.geomspace(.0001,100.,61):
        w,q=diagonal(k,*arg)
        ans=check(k,w,q,eps,D(p,*arg),D(p/k,*arg))
        assert abs(direct(k,p/k,*arg)-ans['held'])<1e-9
        data.append(dict(m=m,**ans))
save('onequarter-data',data)
random=[]
for j in range(1500):
    k=10**rng.uniform(-2,2)
    if j%2:
        arg=(10**rng.uniform(-2,1.3),rng.uniform(),rng.uniform())
        w0,q0=diagonal(1.,*arg)
        w,q=diagonal(k,*arg)
        ans=check(k,w,q,q0@np.cos(p*w0),D(p,*arg),D(p/k,*arg))
    else:
        v=rng.random(rng.integers(2,24))
        v[0]=1
        q=rng.dirichlet(np.ones(len(v)))
        d=1-q@(v**2)
        ans=check(k,k*v,q,q@np.cos(p*v),d,d)
    random.append(dict(index=j,**ans))
save('onequarter-random',random)
# Test cosine minorant, time comparison and the need for a static uniform mode.
steps=[]
for N in (1000,10000,100000):
    x=np.linspace(0,9,N+1)
    gap=np.cos(p*x)-(p/2)*(1-x*x)-b*(x-1)**2
    assert min(gap)>-1e-9
    z=rng.uniform(0,250,N)
    ratio=rng.uniform(.001,10,N)
    rhs=F*np.ceil(ratio)**2*(1-np.sinc(z/pi)**2)
    margin=rhs-(1-np.sinc(ratio*z/pi)**2)
    assert min(margin)>-1e-9
    # The limiting constant b is reached for a law at 0 and 1+h with E x^2=1.
    h=1/N
    prob=(1+h)**-2
    c=(1-prob+prob*np.cos(p*(1+h)))/(1-prob+prob*h*h)
    steps.append(dict(N=N,smallest_gap=min(gap),margin=min(margin),ratio=c,target=b))
save('onequarter-limits',steps)
control=[]
for name,f,t in [('restoring force',lambda k:np.sqrt(8+k*k),p),
                 ('late alias',lambda k:k/3,3*p),('bent',lambda k:k*(1+.1*(k-1)**2),p)]:
    assert abs(np.cos(t*f(1)))<1e-9
    control.append(dict(case=name,t=t,uniform=np.cos(t*f(0)),reading=np.cos(t*f(1)),
                        other=np.cos(p*f(2)/2),other_expected=0.))
save('onequarter-controls',control)
trials=[]
for name,C,err in [('free',0.,.005),('mixed',.4*np.cos(p/2),-.005)]:
    r=.8*(1+C)/2+err
    risk=binom.sf(2269,5000,r) if err>0 else binom.cdf(2269,5000,r)
    assert risk<.001
    for m in (5000,50000):
        a=rng.binomial(5000,r,m)
        se=sqrt(r*(1-r)/5000/m)
        assert abs(a.mean()/5000-r)<5*se
        trials.append(dict(case=name,N=5000,cut=2270,rate=r,risk=risk,batches=m,
                           observed=a.mean()/5000,se=se))
save('onequarter-trials',trials)
fig,(a,bx)=figure('onequarter','One measured quarter turn constrains shorter waves',(11.3,4.25))
for m,col in zip((2.,.2,.02,.002),(blue,orange,green,gray)):
    sub=[r for r in data if r['m']==m]
    a.loglog([r['k'] for r in sub],[r['squared'] for r in sub],color=col,label=f'{m:g}')
    bx.scatter(sub[0]['calibration'],sub[0]['squared'],color=col,s=37)
a.axvline(1,color=gray,ls=':')
a.set(title='Changing the hidden rest frequency',xlabel='wave number relative to calibration',ylabel='mean square relative error')
a.legend(ncol=2,fontsize=9)
u=np.geomspace(1e-7,1,150)
bx.loglog(u,K*u,color=blue,label='upper bound at k ≥ 1')
bx.scatter([],[],color=gray,label='actual error at k = 0.0001')
bx.set(title='Longer waves can still disagree',xlabel='measured response at calibration',ylabel='mean square relative error',ylim=(1e-7,10))
bx.legend(loc='lower right')
finish(fig,'onequarter')
