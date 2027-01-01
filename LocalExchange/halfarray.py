"""Worst-case single-group test of a known conserved unit."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import combinations,product
from scipy.optimize import linprog
from scipy.stats import binom

name='halfarray'
rng=np.random.default_rng(77008)
def score(x,key):
    return np.sin(np.pi*x)**2 if key=='circle' else 4*x*(1-x)
def cap(m,k,key,r=.25):
    if key=='circle':
        return (k*score(r*(m-k)/(m-1),key)+(m-k)*score(r*k/(m-1),key))/m
    return 8*r*(1-r)*k*(m-k)/(m*(m-1))
def masks(m,k):
    rows=list(combinations(range(m),k))
    x=np.zeros((len(rows),m))
    if k:
        x[np.arange(len(x))[:,None],np.array(rows)]=1
    return x
def hard(m,key,r):
    if key=='circle':
        return np.full((m,m),r/(m-1))+np.eye(m)*(1-r-r/(m-1))
    return np.array([(1-r)*np.eye(m)[i]+r*np.eye(m)[j] for i,j in combinations(range(m),2)])
rows=[]
for m in range(2,26):
    for key in ['circle','quadratic']:
        for k in range(m+1):
            value=cap(m,k,key)
            assert value<=cap(m,m//2,key)+1e-12
            rows.append(dict(m=m,score=key,k=k,worst=value))
save(name+'-data',rows)
# Upper bound by allowing an arbitrary distribution on all masks and
# testing just the finite hard family. The proof covers every other input.
checks=[]
for m in range(2,11):
    M=np.array(list(product([0.,1.],repeat=m)))
    for key in ['circle','quadratic']:
        for r in [.08,.17,.25]:
            payoff=score(hard(m,key,r)@M.T,key)
            n=len(M)
            lp=linprog(np.r_[np.zeros(n),-1.],A_ub=np.c_[-payoff,np.ones(len(payoff))],
                  b_ub=np.zeros(len(payoff)),A_eq=np.r_[np.ones(n),0.][None,:],b_eq=[1.],
                  bounds=(0,None),method='highs')
            assert lp.success
            plan=cap(m,m//2,key,r)
            diff=abs(lp.x[-1]-plan)
            assert diff<1e-8
            checks.append(dict(m=m,score=key,minority=r,all_masks=n,lp=lp.x[-1],
                          theory=plan,error=diff))
save(name+'-checks',checks)
# Independent sorted integer compositions of a unit, up to permutations.
def splits(L,n,M):
    if n==1:
        if L<=M:
            yield (L,)
        return
    for k in range((L+n-1)//n,min(M,L)+1):
        for x in splits(L-k,n-1,k):
            yield (k,)+x
grids=[]
for m in range(2,10):
    W=masks(m,m//2)
    for den in [8,16,32,48]:
        X=np.array(list(splits(den,m,den*3//4)))/den
        vals=X@W.T
        for key in ['circle','quadratic']:
            a=score(vals,key).mean(axis=1)
            j=np.argmin(a)
            gap=a[j]-cap(m,m//2,key)
            assert gap>-1e-12
            grids.append(dict(m=m,denominator=den,cases=len(X),score=key,lowest=a[j],
                              gap=gap,largest_share=X[j,0]))
save(name+'-grids',grids)
m=9
k=4
W=masks(m,k)
samples=[]
for key in ['circle','quadratic']:
    for label,y in [('spread',hard(m,'circle',.25)[0]),('pair',hard(m,'quadratic',.25)[0]),
                    ('equal',np.ones(m)/m),('single',np.eye(m)[0])]:
        v=score(W@y,key)
        x=v[rng.integers(len(v),size=2**18)]
        for n in [1024,16384,len(x)]:
            samples.append(dict(case=label,score=key,n=n,estimate=x[:n].mean(),truth=v.mean(),
                               se=x[:n].std()/np.sqrt(n)))
        assert abs(x.mean()-v.mean())<.005
save(name+'-sampling',samples)
# Adapting to the chosen mask makes any random allocation test invalid.
for mask in W:
    adaptive=mask/mask.sum()
    assert max(adaptive)<=.75 and abs(score(mask@adaptive,'quadratic'))<1e-12
# Sample a mixture with exactly the hardest two-site pattern.
N=4000
cut=.003+np.sqrt(np.log(1000)/(2*N))
trials=[]
for frac,bias in [(0,.003),(.2,-.003)]:
    q=frac*cap(m,k,'quadratic')+bias
    sim=rng.binomial(N,q,50000)
    trials.append(dict(capped=frac,mean=q,cut=cut,n=N,reject=np.mean(sim/N>cut),
                      exact_reject=binom.sf(np.floor(cut*N),N,q),
                      tail=np.exp(-2*N*(q-cut)**2)))
assert trials[1]['tail']<.05
save(name+'-trials',trials)
fig,(a,b)=figure(name,'When the full action is one, a nearly equal partition wins',(11,4.2))
x=np.arange(10)
for key,c,label in [('quadratic',blue,'Quadratic'),('circle',orange,'Sine squared')]:
    a.plot(x,[cap(m,j,key) for j in x],marker='o',color=c,label=label)
a.set(xticks=x,xlabel='Cells selected out of nine',ylabel='Smallest possible mean score',
      title='No cell holds more than 75%',ylim=(-.015,.54))
a.legend(ncol=2,fontsize=9,loc='upper center')
x=np.arange(9)
b.bar(x-.18,hard(9,'quadratic',.25)[0],.36,color=blue,label='Hardest for quadratic')
b.bar(x+.18,hard(9,'circle',.25)[0],.36,color=orange,label='Hardest for sine squared')
b.set(xticks=x,xticklabels=x+1,xlabel='Cell',ylabel='Action fraction',title='Two different limiting cases',ylim=(0,.83))
b.legend(fontsize=9)
finish(fig,name)
