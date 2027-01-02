"""Independent input tilts and detector thresholds. No other chapter is imported."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import pi,sqrt
from scipy.special import roots_jacobi,eval_legendre,eval_gegenbauer
from scipy.special import betainc
from scipy.integrate import quad
name='oneknob'
rng=np.random.default_rng(79010)
rim=1/sqrt(2)
def qbeta(N,a,b):
    u,w=roots_jacobi(N,b-1,a-1)
    return (1+u)/2,w/w.sum()
def quadlaw(N,source,mid,reweight=True):
    c=1 if source else .5
    u,w=qbeta(N,c,1.25-c)
    if mid:x,g=np.array([.5]),np.array([1.])
    else:
        x,g=qbeta(N,1.25,1.)
        x=x/2
        g*=(1-x)**.25
        g/=g.sum()
    y=(x[:,None]*u).ravel()
    weight=(g[:,None]*w).ravel()
    if reweight:weight/=np.sqrt(1-y) if source else (1-y)
    return np.sqrt(1-y if source else y),weight/weight.sum()
cases=[('edge source',True,False,True),('edge meter',False,True,True),
       ('two edges',True,True,True),('two bands',False,False,True),
       ('unweighted',True,False,False)]
spec=[];design=[]
for label,f,g,reweight in cases:
    u,a=quadlaw(80,True,f,reweight)
    t,b=quadlaw(80,False,g,reweight)
    for l in range(1,42,2):
        source=a@eval_legendre(l,u)
        meter=(2*l+1)/(l*(l+1))*(b@((1-t*t)*eval_gegenbauer(l-1,1.5,t)))
        if label in ('edge source','edge meter'):
            assert abs(source*meter-(l==1))<1e-10,(label,l,source,meter)
        spec.append(dict(pair=label,degree=l,source=source,meter=meter,product=source*meter))
    design.append(dict(pair=label,mean_alignment=a@u,threshold_second=b@(t*t),
            slope=1.5*(a@u)*(1-b@(t*t)),motion=(1+b@(t*t))/4))
save(name+'-spectrum',spec)
save(name+'-design',design)
# Conditional fraction of azimuth over a horizontal circle, with the two threshold signs.
def angular(z,u,a,t,b):
    x=(z*u)[:,None]
    d=np.sqrt((1-z*z)*(1-u*u))[:,None]
    def side(t):
        v=t[None,:]-x
        if abs(z)==1:return (v<0).astype(float)
        return np.arccos(np.clip(v/d,-1,1))/pi
    return a@((side(t)+side(-t))@b)/2
zs=np.r_[-1.,-.99731,-.941,-.809,-rim,-.537,-.22,-.041,0,.093,.3542,.5,rim,.8052,.97,.999,1.]
rows=[]
for label,f,g,reweight in cases:
    for N in ([12,28,60,112] if not(f==g==False) else [12,28,48]):
        u,a=quadlaw(N,True,f,reweight)
        t,b=quadlaw(N,False,g,reweight)
        for z in zs:
            rate=angular(z,u,a,t,b)
            p=(1+z)/2
            if N==112 and label in ('edge source','edge meter'):
                assert abs(rate-p)<.001,(label,N,z,rate,p)
            rows.append(dict(pair=label,order=N,z=z,rate=rate,target=p,error=abs(rate-p)))
save(name+'-data',rows)
# Independent recipes. No target probabilities or spherical harmonics in these draws.
def draw(n,source,mid,weighted):
    chunks=[];count=0;c=1 if source else .5
    while count<n:
        m=n-count+1000
        z=.5 if mid else rng.beta(1.25,1.25,m)
        if not mid:z=np.minimum(z,1-z)
        y=z*rng.beta(c,1.25-c,m)
        ok=np.ones(m,dtype=bool)
        if weighted:ok=rng.random(m)<(.5/(1-y))**(.5 if source else 1)
        chunks.append(y[ok])
        count+=ok.sum()
    y=np.concatenate(chunks)[:n]
    if source:return np.sqrt(1-y)
    return np.sqrt(y)*rng.choice([-1.,1.],n)
trials=[];profile=[]
for row,(label,f,g,reweight) in zip(design,cases):
    n=240000
    u=draw(n,True,f,reweight)
    T=draw(n,False,g,reweight)
    az=rng.uniform(0,2*pi,n)
    h=np.sqrt(1-u*u)
    def input_share(z):
        return (1+u*z+h*np.sqrt(1-z*z)*np.cos(az-rng.uniform(0,2*pi)))/2
    q=input_share(rng.uniform(-1,1,n))
    W=np.abs((2*q-1>T)-q)
    assert abs(u.mean()-row['mean_alignment'])<.006 and abs(W.mean()-row['motion'])<.006
    for z in zs:
        q=input_share(z)
        p=np.mean(2*q-1>T)
        target=(1+z)/2
        if label in ('edge source','edge meter'):assert abs(p-target)<.006
        trials.append(dict(pair=label,n=n,z=z,rate=p,target=target,error=abs(p-target),
                      mean_U=u.mean(),mean_W=W.mean(),se_W=W.std(ddof=1)/sqrt(n)))
    if label in ('edge source','edge meter'):
        t=np.unique(np.r_[np.linspace(-1,1,601),[-rim,rim]])
        F=np.searchsorted(np.sort(T),t)/n
        for x,p in zip(t,F):profile.append(dict(pair=label,imbalance=x,yes=p))
assert max(row['error'] for row in trials if row['pair']=='two edges')>.006
save(name+'-trials',trials)
save(name+'-profiles',profile)
# Direct threshold densities after integrating out the auxiliary beta variable.
def weight(x,edge):
    if edge:return (.5-x*x)**(-.25)/(1-x*x)
    return betainc(.75,1.25,max(0,(.5-x*x)/(1-x*x)))
bench=[]
for edge,label in [(0,'edge source'),(1,'edge meter')]:
    def w(x):return weight(x,edge)
    total=quad(w,0,rim,epsabs=1e-10,epsrel=1e-10)[0]
    for x in [.12,.4,.5,.65,.7]:
        p=.5+.5*quad(w,0,x,epsabs=1e-10)[0]/total
        observed=next(r['yes'] for r in profile if r['pair']==label and abs(r['imbalance']-x)<1e-10)
        assert abs(observed-p)<.006
        bench.append(dict(pair=label,imbalance=x,rate=p,empirical=observed))
save(name+'-bench',bench)
fig,(ax,bx)=figure(name,'Two independent sources of randomness, one angular law',(11.65,4.4))
for label,col in [('edge source',blue),('edge meter',orange)]:
    d=[r for r in profile if r['pair']==label]
    ax.plot([r['imbalance'] for r in d],[r['yes'] for r in d],lw=2.5,color=col,label=label.capitalize())
for v in (-rim,rim):ax.axvline(v,lw=.9,color=gray,ls=':',zorder=-1)
ax.plot([-1,1],[0,1],ls='--',color=gray,label='Uniform threshold')
ax.set(xlabel='Imbalance arriving at the detector',ylabel='Chance of a plus answer',
       title='Different increasing responses to a given split',xlim=(-1,1),ylim=(-.03,1.03))
ax.legend(fontsize=8,loc='upper left',frameon=True,framealpha=1,edgecolor='none')
for label,col in [('edge source',blue),('edge meter',orange),('two edges',green),('unweighted',gray)]:
    d=[r for r in rows if r['pair']==label and r['order']==112]
    bx.plot([r['z'] for r in d],[100*(r['rate']-r['target']) for r in d],
           lw=2 if col==blue else 1.55,color=col,label=label.capitalize(),ls='--' if col==orange else '-')
bx.set(title='Matching the two distributions matters',xlabel='Height of the analyzer setting',
       ylabel='Rate error in percentage points',xlim=(-1,1))
bx.legend(fontsize=8,ncol=2,loc='upper center')
lo,hi=bx.get_ylim();bx.set_ylim(lo,hi*1.47)
finish(fig,name)
