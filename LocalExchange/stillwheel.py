"""Invariant permutations. Build actual states, then read them. Separate small exhaustive matching."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product,chain
from functools import lru_cache
from collections import Counter
name='stillwheel'
def capcount(m,k):
    r=min(k,m+1-k)
    n=0;j=0
    while j<m:
        j+=min(j+1,r);n+=1
    return n
def levels(m,i):
    s=1;below={}
    while True:
        left=2*(s-1)
        n=m-2*left-(m+4)%s
        if n<=0:break
        c=min(n,max(0,i-left))
        whole=np.zeros(m,dtype=int);pre=whole.copy()
        whole[left:left+n]=n
        pre[left:left+n]=s*(c//s)
        pre[left:left+(n//s)*(c%s)]+=s
        below[s]=whole,pre
        s*=2
    return below
def construct(m,i):
    bank=levels(m,i)
    first=[];weights=[];perm=[];offset=0
    for s,(a,b) in bank.items():
        u,v=bank.get(s*2,(0,0))
        counts=(a-u)//s
        incoming=(b-v)//s
        assert np.all((incoming>=0)&(incoming<=counts))
        slots=np.repeat(np.arange(m),counts)
        rank=np.arange(len(slots))-(np.cumsum(counts)-counts)[slots]
        got=rank<incoming[slots]
        step=np.r_[np.flatnonzero(got),np.flatnonzero(~got)]
        perm.append(step+offset)
        first.append(slots);weights.append(np.full(len(slots),s))
        offset+=len(slots)
    return np.concatenate(first),np.concatenate(weights),np.concatenate(perm)
def test(m):
    for i in range(1,m):
        k,w,P=construct(m,i)
        if i==1:pk,pw=k,w
        assert np.array_equal(pk,k) and np.array_equal(pw,w)
        assert np.array_equal(np.sort(P),np.arange(len(P))) and np.array_equal(w,w[P])
        hist=np.zeros((2,m),dtype=int)
        np.add.at(hist,((k<i).astype(int),k[P]),w)
        assert np.all(hist[1]==i) and np.all(hist[0]==m-i)
    prob=w/m**2
    return dict(m=m,lower=sum(capcount(m,j) for j in range(1,m+1)),states=len(P),fixed=m*m,
                savings=m*m-len(P),bits=-prob@np.log2(prob),excess=-prob@np.log2(prob)-np.log2(m))
def parts(m,cap,limit=1):
    if m==0:yield ()
    for s in range(limit,min(cap,m)+1):
        for t in parts(m-s,cap,s):yield (s,)+t
def complete(x):
    v={0}
    for a in x:v|={b+a for b in v}
    return len(v)==1+sum(x)
@lru_cache(None)
def subsets(x,i):
    counts=Counter(x)
    return [tuple(z) for z in product(*(range(counts[w]+1) for w in range(1,1+sum(x))))
             if sum((a+1)*b for a,b in enumerate(z))==i]
def works(bins):
    m=len(bins)
    for i in range(1,m):
        need=Counter(chain(*bins[:i]))
        possible={tuple(need[t] for t in range(1,m+1))}
        for x in bins:
            possible={tuple(a-b for a,b in zip(v,w)) for v in possible for w in subsets(x,i)
                      if all(a>=b for a,b in zip(v,w))}
            if not possible:return i
    return 0
def small(m):
    banks=[[x for x in parts(m,min(j,m+1-j)) if complete(x)] for j in range(1,m+1)]
    base=sum(capcount(m,j) for j in range(1,m+1))
    ordered=[sorted(pool,key=lambda x:(len(x),x)) for pool in banks]
    naive=tuple(p[0] for p in ordered)
    count=0
    for b in product(*[[x for x in p if len(x)==len(p[0])] for p in ordered]):
        assert sum(map(len,b))==base
        count+=1
        if not works(b):
            return dict(m=m,bound=base,integer_min=sum(map(len,b)),checked=count,naive_fails_at=works(naive),piles=str(b))
    raise AssertionError()
def run():
    rows=[test(m) for m in [*range(2,65),97,128,255,512]]
    trials=[small(m) for m in range(2,10)]
    save(name+'-data',rows);save(name+'-trials',trials)
    example=[]
    for i in range(1,8):
        k,w,P=construct(8,i)
        for a in range(len(k)):
            example.append(dict(cut=i,state=a,units=w[a],start=k[a]+1,target=P[a],end=k[P[a]]+1))
    save(name+'-moves',example)
    fig,(a,b)=figure(name,'Reversible motion without changing the starting distribution',(11,4.2))
    x=[r['m'] for r in rows]
    for key,col,label in [('fixed',gray,'Fixed motion'),('states',blue,'Stationary construction'),('lower',orange,'Necessary count')]:
        a.plot(x,[r[key] for r in rows],color=col,label=label,lw=2)
    a.set(xscale='log',yscale='log',xlabel='Number of bins',ylabel='Initial states',title='Two readings')
    a.legend()
    t=trials[2];z=np.arange(4)
    b.bar(z,[4,2,2,4],color=blue,label='Unit weights')
    b.bar(z,[0,2,2,0],bottom=[4,2,2,4],color=orange,label='Double weights')
    for j,h in enumerate([4,2,2,4]):
        for y in range(1,h):b.hlines(y,j-.41,j+.41,color='white',lw=1.5)
    b.set(xticks=z,xticklabels=['1','2','3','4'],xlabel='First bin',ylabel='Mass in sixteenths',
          ylim=(0,5.4),title=f"Four bins need {t['integer_min']} states")
    b.legend(ncol=2,loc='upper center')
    finish(fig,name)
if __name__=='__main__':run()
