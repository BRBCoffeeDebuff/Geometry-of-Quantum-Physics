"""Balanced octave sign with a separately conserved additive ledger."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from scipy.integrate import quad
from math import sqrt,pi,exp
rng=np.random.default_rng(69009)
tol=1e-9
def affinity(p,q):
    return np.sqrt(p)@np.sqrt(q)
def diagonal(p,q):
    # Two labeled alternatives, each with arbitrary normalized vectors by level.
    n=len(p)
    energy=np.tile(np.arange(n),2)
    a=np.r_[np.sqrt(p),np.zeros(n)]
    b=np.r_[np.zeros(n),np.sqrt(q)]
    diff=(np.outer(a,b)+np.outer(b,a))*(energy[:,None]==energy[None,:])
    return .5+np.linalg.norm(np.linalg.eigvalsh(diff),1)/4
def bound(F,eta=0.):
    h=max(0,2*(1-F))
    return min(.25,(sqrt(2*h)+sqrt(3*h+eta))**2)
def compare(p):
    q=np.convolve(p,p)
    h=np.zeros_like(q)
    h[::2]=p
    return h,q
def score(p):
    return p@np.exp(-np.arange(len(p)))
data=[]
for name,low in [('sharp',[0,1]),('even',[.5,.5]),('three',[.2,.5,.3]),('broad',[.4,.1,.2,.3])]:
    p=np.array(low)
    P,Q=compare(p)
    mu=score(p)
    v=score(P)-mu**2
    for kind,U,W in [('scale',P,Q),('scale removed',Q,Q),('independence removed',P,P)]:
        F=affinity(U,W)
        succ=diagonal(U,W)
        eta=abs(score(U)-score(P))
        delta=np.linalg.norm(np.sqrt(W)-np.sqrt(Q))
        b=bound(1-.5*(sqrt(max(0,2-2*F))+delta)**2,eta)
        assert abs(succ-(1+F)/2)<tol and v<=b+tol
        data.append(dict(low=name,variant=kind,sign=succ,affinity=F,variance=v,scale=eta,
                independence_distance=delta,bound=b))
save('octavesign-data',data)
checks=[]
for n in [3,5,8,15]:
    slack=[]
    err=[]
    for rep in range(100):
        low=rng.dirichlet(np.ones(n)*.3)
        P,Q=compare(low)
        high=P if rep%2 else rng.dirichlet(np.ones(2*n-1))
        eta=abs(score(high)-score(P))
        F=affinity(high,Q)
        err.append(abs(diagonal(high,Q)-(1+F)/2))
        v=score(P)-score(low)**2
        slack.append(bound(F,eta)-v)
    assert max(err)<tol and min(slack)>-tol
    checks.append(dict(n=n,laws=100,max_error=max(err),min_slack=min(slack)))
save('octavesign-checks',checks)
# Reference assisted evasion. Orthogonal alternatives at ledgers zero and one.
ref=[]
for L in (1,2,4,8,16,32,64,128):
    a=np.sin(np.arange(1,L+1)*pi/(L+1))*sqrt(2/(L+1))
    r=a*a
    P=np.r_[r,0]
    Q=np.r_[0,r]
    val=diagonal(P,Q)
    assert abs(val-.5*(1+np.cos(pi/(L+1))))<tol
    ref.append(dict(levels=L,assisted=val,bare=.5))
save('octavesign-reference',ref)
rare=[]
for j in (1,2,3,4,5,6,7,8):
    z=10.**(-j)
    p=np.array([1-z,z])
    P,Q=compare(p)
    F=affinity(P,Q)
    # Price E=1 normally, E=1+1/z rarely. Labels 0,1 encode these two values.
    v=z*(1-z)*(exp(-1)-exp(-1-1/z))**2
    rare.append(dict(probability=z,mean=2,variance=(1-z)/z,score_variance=v,
               sign=(1+F)/2,score_bound=bound(F)))
save('octavesign-rare',rare)
F=sqrt(pi)/(2*sqrt(2)*.75**1.5)
numeric=quad(lambda t:sqrt(.5*t)*np.exp(-.75*t),0,np.inf,epsabs=1e-12,epsrel=1e-12)[0]
assert abs(F-numeric)<tol
mesh=[]
for n in [32,128,512,2048,8192,32768]:
    # Uniform midpoint energies to 60.
    w=60/n
    x=(np.arange(n)+.5)*w
    value=w*np.sqrt(.5*x*np.exp(-1.5*x)).sum()
    mesh.append(dict(cells=n,quadrature=value,gap=abs(value-F),adaptive=numeric,exact=F))
assert abs(value-F)<1e-5
save('octavesign-grid',mesh)
trials=[]
for N,cut in [(10000,9850),(20000,19780)]:
    for name,s,bias in [('scaled exponential',.5*(1+F),.002),('sharp aligned',.995,-.002)]:
        q=s+bias
        error=binom.sf(cut-1,N,q) if bias>0 else binom.cdf(cut-1,N,q)
        if N==20000:assert error<.0005
        K=50000
        a=rng.binomial(N,q,K)
        se=sqrt(q*(1-q)/(N*K))
        assert abs(a.mean()/N-q)<5*se
        trials.append(dict(design='failed' if N==10000 else 'replacement',N=N,cut=cut,
          law=name,unbiased=s,adverse=q,exact_risk=error,batches=K,simulated=a.mean()/N,se=se,
          simulated_risk=np.mean(a>=cut) if bias>0 else np.mean(a<cut)))
save('octavesign-trials',trials)
fig,(a,b)=figure('octavesign','Can the phase of one high note match a pair of low notes?',(10.6,3.95))
x=np.linspace(0,10,600)
u=.5*np.exp(-x/2)
v=x*np.exp(-x)
a.plot(x,u,color=blue,label='double one payment')
a.plot(x,v,color=orange,label='add independent payments')
a.fill_between(x,u,v,color=gray,alpha=.13)
a.set(xlabel='total energy in low-mean units',ylabel='probability density',xlim=(0,10),ylim=(0,.56))
a.legend(fontsize=8)
for field,label,col in [('variance','raw variance in chosen units',orange),('score_variance','bounded score variance',blue),('score_bound','guarantee from phase',green)]:
    b.loglog([1-r['sign'] for r in rare],[r[field] for r in rare],label=label,color=col,marker='.',ms=5)
b.set(xlabel='failure probability of the optimal sign reader',ylabel='variance or bound')
b.legend(fontsize=8,loc='center left')
finish(fig,'octavesign')
