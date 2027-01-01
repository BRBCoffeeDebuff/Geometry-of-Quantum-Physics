"""Single-pulse energy constraints from sums, with a reused two-state store."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.linalg import expm
from scipy.special import logsumexp
from scipy.stats import binom

name='trainlaw'
rng=np.random.default_rng(76005)
signal=np.array([1.,1j])/np.sqrt(2)
store=np.ones(2)/np.sqrt(2)
g=np.zeros((4,4))
g[1,2]=g[2,1]=1.
H=np.diag([1.,2.,2.,3.])
U=expm(-.63j*g)
assert np.linalg.norm(U@H-H@U)<1.e-10
K=(U@np.kron(signal[:,None],np.eye(2))).reshape(2,2,2)
assert np.linalg.norm(sum(a.conj().T@a for a in K)-np.eye(2))<1.e-9
u=.25
def full(n):
    # Use full output amplitudes and sum probabilities at equal readings.
    v=store.copy()
    for _ in range(n):
        a=np.kron(v.reshape(-1,2),signal[:,None].T).reshape(-1,2,2)
        incoming=a.swapaxes(1,2).reshape(-1,4)
        v=(incoming@U.T).ravel()
    law=abs(v.reshape(-1,2))**2
    bins=np.array([j.bit_count() for j in range(2**n)])
    return np.bincount(bins,weights=law.sum(axis=1))


def lines(z,t):
    return abs(np.exp(1j*t*z[0])@z[1])


def loglap(z,s):
    E,p=z
    return logsumexp(-s*E,b=p)


def stat(z):
    E,p=z
    return E@p,np.sqrt(((E-E@p)**2)@p)


def angle(x):
    return np.arccos(np.clip(x,0.,1.))


def results(lab,n,x,y,err=0.):
    mi,sd=stat(x)
    mo,spread=stat(y)
    modulus=lines(y,u)
    theta=angle(modulus)
    src=lines(x,u)
    lap=loglap(y,1)/n
    target=loglap(x,1)
    true_theta=angle(src**n)
    left=np.cos(min(np.pi/2,theta+u))**(1/n) if theta+u<np.pi/2 else 0.
    right=np.cos(max(0.,theta-u))**(1/n)
    gap=abs(theta-true_theta)
    if lab!='correlated':
        assert left-1.e-8<=src<=right+1.e-8
        assert gap<=u+1.e-8 and abs(lap-target)<=1/n+1.e-8
        assert abs(np.sqrt(n)*sd-spread)<=1+1.e-8
        assert abs(mo-n*mi)<=1+1.e-8
    return dict(law=lab,n=n,sd=sd,low=max(0.,spread-1)/np.sqrt(n),high=(spread+1)/np.sqrt(n),
                laplace=lap,target=target,angle_gap=gap,modulus=modulus,source=src,
                left=left,right=right,cosine=modulus**2,error=err)


levels=np.array([1.,2.])
fair=(levels,np.ones(2)/2)
other=(np.array([.5,1.5,2.5]),np.array([.125,.75,.125]))
sharp=(np.array([1.5]),np.ones(1))
D=np.outer(store,store.conj())[None,:,:]
rows=[]
laws={}
for n in range(1,257):
    tmp=np.zeros((n+1,2,2),complex)
    for j,A in enumerate(K):
        tmp[j:j+n]+=A@D@A.conj().T
    D=tmp
    if n not in (4,8,16,32,64,128,256):continue
    weights=D.trace(axis1=1,axis2=2).real
    assert weights.min()>-1.e-10 and abs(weights.sum()-1.)<1.e-8
    weights=np.maximum(weights,0.)
    weights/=weights.sum()
    err=np.max(abs(weights-full(n))) if n<=8 else 0.
    assert err<1.e-9
    lev=np.arange(n+1)
    alt=np.array([1.])
    for _ in range(n):
        alt=np.convolve(alt,other[1])
    setups=[('coherent',fair,(n+lev,weights)),
            ('delay',fair,(n+lev,binom.pmf(lev,n,.5))),
            ('same variance',other,(n*.5+np.arange(2*n+1),alt)),
            ('sharp',sharp,(np.array([1.5*n]),np.ones(1))),
            ('correlated',fair,(np.array([1.5*n]),np.ones(1)))]
    # A sharp train flips the store between its two endpoints once.
    setups.append(('worst sharp',sharp,(np.array([1.5*n-1,1.5*n+1]),np.ones(2)/2)))
    for lab,x,y in setups:
        rows.append(results(lab,n,x,y,err if lab=='coherent' else 0.))
        if n==64:
            laws[lab]=y
save(name+'-data',rows)
# Large exponential averages require accurate sampling of rare small totals.
N=2**15
rep=20000
logcost=[]
for xlab,x in [('fair',fair),('same variance',other)]:
    for n in [4,8,16,32,64,128,256]:
        v=n*(loglap(x,2)-2*loglap(x,1))
        logcost.append(dict(law=xlab,n=n,log_second_ratio=v,relative_se=np.sqrt(np.expm1(v)/N)))
save(name+'-tails',logcost)
lap=[]
for n in [16,64,256]:
    p=binom.pmf(np.arange(n+1),n,.5)
    counts=rng.multinomial(N,p,size=rep)
    estimate=np.log(counts@np.exp(-np.arange(n+1))/N)/n-1.
    exact=loglap(fair,1)
    lap.append(dict(n=n,target=exact,median=np.median(estimate),p05=np.quantile(estimate,.05),
                    p95=np.quantile(estimate,.95),outside=sum(abs(estimate-exact)>1/n),repeats=rep))
save(name+'-samples',lap)
# Fresh exchange or battery replenishment on every pulse violates the width budget.
laws['reset']=(64+np.arange(65),binom.pmf(np.arange(65),64,.5))
eps=np.sqrt(2*np.log(1000)/N)+.005
cut=np.cos(u)**2-eps
tests=[]
for lab,(E,p) in laws.items():
    # Each E support here has constant spacing.
    step=E[1]-E[0] if len(E)>1 else 0.
    dist=np.convolve(p,p[::-1])
    dist/=dist.sum()
    x=step*np.arange(1-len(p),len(p))
    score=np.cos(u*x)
    assert abs(dist@score-lines((E,p),u)**2)<1.e-8
    alias=dist@np.cos(2*np.pi*x)
    obs=rng.multinomial(N,dist,size=rep)@score/N
    for bias in [0.,.005 if dist@score<cut else -.005]:
        tests.append(dict(law=lab,n=64,N=N,shift=bias,mean=dist@score,cut=cut,alias=alias,
                       median=np.median(obs+bias),reject=sum(obs+bias<cut),repeats=rep))
save(name+'-trials',tests)
fig,(l,r)=figure(name,'The total over many pulses reveals variation in the source',(11.5,4.3))
z=[row for row in rows if row['law']=='coherent']
ns=np.array([row['n'] for row in z])
l.fill_between(ns,[row['low'] for row in z],[row['high'] for row in z],
                 color=blue,alpha=.22,label='Allowed from exact output variance')
l.axhline(.5,color=blue,lw=2,label='Actual input spread')
l.axhline(0,color=orange,lw=2,ls='--',label='Sharp input')
l.set(xscale='log',xlabel='Number of pulses per train',ylabel='Input standard deviation',
      title='One reused store, energy width one',ylim=(-.06,1.42))
l.set_xticks(ns,[str(x) for x in ns])
l.legend(fontsize=8,loc='upper right')
r.semilogy(ns,[x['relative_se'] for x in logcost if x['law']=='fair'],marker='o',color=orange,lw=2)
r.axhline(1,color=gray,ls='--',lw=1.5,label='Error as large as the mean')
r.set(xscale='log',xlabel='Number of pulses per train',ylabel='Relative standard error',
      title='The exponential average becomes unreliable')
r.set_xticks(ns,[str(x) for x in ns])
r.legend(loc='upper left',fontsize=8)
finish(fig,name)
