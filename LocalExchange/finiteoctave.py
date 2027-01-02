"""Read the high versus low sign with a limited number of high energy windows."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from math import sqrt,comb
from itertools import combinations
rng=np.random.default_rng(69012)
tol=1e-9
def cover(p,d,width):
    # Disjoint intervals suffice on this integer grid. A selected last
    # interval ends on or before the current point.
    sums=np.r_[0,np.cumsum(p)]
    V=np.zeros((d+1,len(p)+1))
    for r in range(1,d+1):
        for i in range(1,len(sums)):
            k=max(0,i-1-width)
            V[r,i]=max(V[r,i-1],V[r-1,k]+sums[i]-sums[k])
    return min(V[-1,-1],1.)
def brute(p,d,width):
    return max(sum(x for j,x in enumerate(p) if any(i<=j<=i+width for i in starts))
               for starts in combinations(range(len(p)),d))
def total(p,n):
    q=np.ones(1)
    for _ in range(n):q=np.convolve(q,p)
    return q
def miss(n,d,a):
    gap=[]
    for k in range(n+1):
        terms=sorted(comb(k,j) for j in range(k+1))
        gap.append(sum(terms[:max(0,k+1-d)])/2**k)
    return binom.pmf(np.arange(n+1),n,2*a)@gap
def root(d,S,tau=0):
    F=max(0.,2*S-1)
    delta=min(1.,sqrt(tau)+sqrt(max(0,1-F*F)))**2
    return (1-delta**(1/d)) if delta<.5**d else 0.
def physical(P,Q):
    # Independently sum the positive eigenvalues of the signed difference.
    z=np.r_[np.sqrt(P),np.zeros(len(P))]
    y=np.r_[np.zeros(len(P)),np.sqrt(Q)]
    A=np.outer(z+y,z+y)/2
    B=np.outer(z-y,z-y)/2
    lab=np.tile(np.arange(len(P)),2)
    M=(A-B)*(lab[:,None]==lab[None,:])
    return .5+.5*np.maximum(0,np.linalg.eigvalsh(M)).sum()
data=[]
for d in [1,2,3,4,6,8,12]:
    for a in [.01,.10,.20,.35,.50]:
        q=total(np.array([1-a,a]),d)
        P=q.copy()
        P[-1]=0
        P/=P.sum()
        S=physical(P,q)
        cap=(1+sqrt(1-a**d))/2
        assert abs(S-cap)<tol and abs(miss(d,d,a)-a**d)<tol
        assert abs(cover(q,d,0)-(1-a**d))<tol
        data.append(dict(n=d,D=d,lesser_mass=a,largest=1-a,miss=a**d,
                   upper=cap,achieved=S,errors=.5*a**d/(1+sqrt(1-a**d))))
save('finiteoctave-data',data)
checks=[]
for n,d,w in [(2,2,0),(2,2,1),(3,3,2),(4,2,1),(6,2,0),(8,3,2),(12,4,1),(2,3,0)]:
    gaps=[]
    for it in range(100):
        p=rng.dirichlet(np.ones(8)*.45)
        low=cover(p,1,w)
        a=max(0,min(1-low,.5))
        q=total(p,n)
        best=cover(q,d,w)
        if len(q)<=22 and it<4:assert abs(brute(q,d,w)-best)<tol
        z=miss(n,d,a)
        assert best+z<=1+tol
        gaps.append(1-best-z)
    checks.append(dict(n=n,D=d,width=w,count=len(gaps),min_slack=min(gaps)))
save('finiteoctave-checks',checks)
rows=[]
for w in (0,1,2,3,5,8,10):
    p=np.zeros(13)
    p[:3]=.8/3
    p[-3:]=.2/3
    q=total(p,2)
    s=cover(q,2,w)
    S=(1+sqrt(s))/2
    low=cover(p,1,w)
    assert root(2,S)<=low+tol
    rows.append(dict(width=w,low_max=low,high_cover=s,success_limit=S,inferred=root(2,S)))
save('finiteoctave-width',rows)
rows=[]
n=10000
K=50000
for label,r in [('null',.5*(1-sqrt(.96))-.0005),('near ideal',.0015)]:
    risk=binom.cdf(40,n,r) if label=='null' else binom.sf(40,n,r)
    assert risk<.001
    x=rng.binomial(n,r,K)
    se=sqrt(r*(1-r)/(n*K))
    assert abs(x.mean()/n-r)<5*se
    rows.append(dict(case=label,N=n,cut=40,error=r,risk=risk,batches=K,simulated=x.mean()/n,
             se=se,pass_fraction=np.mean(x<=40)))
save('finiteoctave-trials',rows)
extra=[]
for tau in (0.,1e-5,.001,.01,.03,.04):
    for f in (0.,.0001,.001,.005,.01):
        extra.append(dict(tail=tau,phase_failure=f,low_floor=root(2,1-f,tau)))
save('finiteoctave-tail',extra)
fig,(a,b)=figure('finiteoctave','How many distinct totals can the high alternative accommodate?',(10.8,3.95))
p=np.array([.8,.2])
q=np.convolve(p,p)
x=np.array([2,4,6])
a.bar(x-.22,q,.44,color=blue,label='two independent lows')
a.bar(x+.22,[2/3,1/3,0],.44,color=orange,label='best two-level high')
a.set(xticks=x,ylabel='probability',xlabel='possible total charge',ylim=(0,.88))
a.legend(fontsize=8)
for d,col in [(2,blue),(3,orange),(6,green)]:
    a0=np.linspace(.01,.5,150)
    b.semilogy(100*a0,[.5*e**d/(1+sqrt(1-e**d)) for e in a0],label=f'{d} lows, {d} high levels',color=col)
b.set(xlabel='less frequent low value (%)',ylabel='least sign error',ylim=(1e-13,1.))
b.legend(fontsize=8,loc='lower right')
finish(fig,'finiteoctave')
