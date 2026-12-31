"""Uniform late pairing and bounded correlations in the crossed pair comparison."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from itertools import combinations
rng=np.random.default_rng(69016)
tol=1e-9
def count(x):
    n=len(x)
    k=np.unique(x,return_counts=True)[1]
    s=1-(n*n-k@k)/(2*n*(n-1))
    found=np.mean([.5+.5*(i==j) for i,j in combinations(x,2)])
    assert abs(s-found)<tol
    return s
N=20
rows=[]
for k in range(N+1):
    batch=np.r_[np.ones(k),np.zeros(N-k)]
    s=count(batch)
    early=.5+.5*np.mean(batch[::2]==batch[1::2])
    rows.append(dict(ones=k,late=s,fixed_adjacent=early,
                     fresh_iid=1-k*(N-k)/N**2,shared=1.,changed_after_choice=1.))
save('latepair-data',rows)
checks=[]
for n in (4,10,20,50):
    delta=[]
    for _ in range(120):
        x=rng.zipf(1.65,n)
        s=count(x)
        m=np.unique(x,return_counts=True)[1].max()/n
        delta.append(m-(1-2*(n-1)*(1-s)/n))
    checks.append(dict(n=n,N=len(delta),minimum=min(delta)))
    assert min(delta)>-tol
save('latepair-checks',checks)
# Stationary chain, copy with probability c, redraw with 1-c.
markov=[]
p=np.array([.1,.1,.8])
for c in (0.,.25,.65,.95,1.):
    T=c*np.eye(3)+(1-c)*np.tile(p,(3,1))
    for d in (1,2,5,10,20,100,200):
        J=np.diag(p)@np.linalg.matrix_power(T,d)
        match=np.trace(J)
        corr=np.linalg.svd(J/np.sqrt(np.outer(p,p)),compute_uv=False)[1]
        assert abs(corr-c**d)<tol
        assert abs(match-corr-(1-corr)*(p@p))<tol
        markov.append(dict(copy=c,distance=d,max_corr=corr,match=match,success=(1+match)/2))
save('latepair-markov',markov)

def shift(x,J,w):
    # Integrate exactly in the shift, splitting at every point of change.
    V=np.unique(np.r_[0.,x%w,w])
    y=0.
    for a,b in zip(V,V[1:]):
        k=np.floor((x-(a+b)/2)/w)
        y+=(b-a)/w*J[k[:,None]==k[None,:]].sum()
    return y

bins=[]
for n in (3,7,12,20):
    for copy in (.0,.6,.9):
        delta=[]
        for _ in range(60):
            x=rng.standard_t(2.,n)
            p=rng.dirichlet(np.ones(n))
            d=abs(np.subtract.outer(x,x))
            W=.6
            g=.025
            J=copy*np.diag(p)+(1-copy)*np.outer(p,p)
            a=shift(x,J,W)
            q=max(p[(x>=z)&(x<=z+W)].sum() for z in x)
            top=copy+(1-copy)*q
            lower=J[d<=g].sum()*(1-g/W)
            assert abs(a-(J*np.maximum(0.,1-d/W)).sum())<tol
            assert lower<=a+tol and a<=top+tol
            delta.append([a-lower,top-a])
        bins.append(dict(n=n,copy=copy,N=len(delta),min_lower=min(t[0] for t in delta),
                         min_upper=min(t[1] for t in delta)))
save('latepair-bins',bins)
trials=[]
for name,r in [('null',16*4/(20*19)-.005),('shared',.015)]:
    n=300
    K=50000
    risk=binom.cdf(15,n,r) if name=='null' else binom.sf(15,n,r)
    assert risk<.001
    y=rng.binomial(n,r,K)
    se=np.sqrt(r*(1-r)/(K*n))
    assert abs(y.mean()/n-r)<5*se
    trials.append(dict(case=name,N=n,cut=15,error=r,risk=risk,batches=K,simulated=y.mean()/n,
                    se=se,pass_fraction=(y<=15).mean()))
save('latepair-trials',trials)
fig,(a,b)=figure('latepair','What changes when we choose two members after preparation?',(10.6,3.85))
x=np.arange(N+1)
for v,name,col in [('late','random partners',blue),('fixed_adjacent','fixed neighbors',orange)]:
    a.plot(x,[r[v] for r in rows],'.-',color=col,label=name)
a.set(xticks=[0,5,10,15,20],xlabel='number of ones in a sorted batch of 20',ylabel='optimal sign success',ylim=(.64,1.02))
a.legend(fontsize=8,loc='lower center')
for c,col in [(1.,green),(.95,orange),(.65,blue)]:
    vals=[v for v in markov if v['copy']==c]
    b.semilogx([z['distance'] for z in vals],[z['success'] for z in vals],'o-',color=col,label=f'copy probability {c:g}',ms=4)
b.axhline(.5+.5*(p@p),color=gray,ls=':',lw=1.5)
b.set(xlabel='distance in source steps',ylabel='optimal sign success',ylim=(.68,1.02))
b.legend(fontsize=8,loc='lower center',ncol=1)
finish(fig,'latepair')
