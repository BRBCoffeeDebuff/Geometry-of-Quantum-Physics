"""Paid words with causal debits and a carry diagnostic under repeated random splitting."""
from common import np,blue,orange,green,gray,save,figure,finish
from itertools import product,permutations
from math import exp,factorial
from scipy.stats import binom
from collections import Counter
name='thirdload'
rng=np.random.default_rng(79020)
def union(a,C,h):
    ranges=[]
    for w in product([0,1],repeat=3):
        if w[1]!=w[2]:continue
        lo=0.;hi=1.
        for i in range(3):
            lo=max(lo,h*sum(w[:i+1])-a-.5*i)
            hi=min(hi,C-a+1+.5*i-h*(i+1-sum(w[:i+1])))
        if hi>=lo:ranges.append((lo,hi))
    size=last=0.
    for lo,hi in sorted(ranges):
        size+=max(0.,hi-max(last,lo));last=max(last,hi)
    return size
def bound(C,h):return min(1.,C+4-5*h)
scan=[]
for C in [1.,1.001,1.03,1.12,1.45,1.85,2.,3.1]:
    for h in [.80,.84,.9,.95,.99,1.]:
        vals=np.array([union(a,C,h) for a in np.linspace(0,C,401)])
        assert abs(vals.max()-bound(C,h))<1.e-11
        assert abs(vals[0]-vals.max())<1.e-11
        scan.append(dict(C=C,h=h,min_fill_score=vals.min(),max_fill_score=vals.max(),edge=vals[0],ceiling=bound(C,h)))
save(name+'-data',scan)
def settle(a,C,h,q,loss=0.):
    # All A-after-first and all B-after-first words by direct debit, no formula for intervals.
    good=np.zeros(q.size,bool)
    for first in [0,1]:
        for second in [0,1]:
            left=a+q;right=C-a+1-q
            ok=np.ones(q.size,bool)
            for j,w in enumerate([first,second,second]):
                if j:
                    left+=.5;right+=.5
                if w:left-=h
                else:right-=h
                ok&=(left>=-1.e-13)&(right>=-1.e-13)
                left*=1-loss;right*=1-loss
            good|=ok
    return good
grid=[]
for C,h in [(1.,1.),(1.03,.99),(.85,.99),(1.44,.914),(2.,1.)]:
    for frac in [0,.17,.5,.83,1]:
        for m in [500,5000,50000]:
            q=(np.arange(m)+.5)/m
            actual=settle(C*frac,C,h,q).mean()
            exact=union(C*frac,C,h)
            assert abs(actual-exact)<=4/m+1e-13
            grid.append(dict(C=C,h=h,fraction=frac,n=m,observed=actual,exact=exact,difference=actual-exact))
save(name+'-grid',grid)
N=350000
trials=[]
def log(case,x,p):
    assert abs(x.mean()-p)<.005
    trials.append(dict(case=case,n=len(x),estimate=x.mean(),expected=p,se=x.std(ddof=1)/np.sqrt(len(x))))
q=rng.random(N)
for C,h in [(1.,1.),(1.03,.99),(.85,.99),(1.44,.914),(2.,1.)]:
    log('edge %.2f %.3f'%(C,h),settle(0.,C,h,q),union(0.,C,h))
    log('symmetric %.2f %.3f'%(C,h),settle(.5*C,C,h,q),union(.5*C,C,h))
# The first payment can always be B from the initially loaded pad.
# Then try B again whenever it can afford both. Otherwise try A twice.
a=q.copy();b=1.03+1-q-.99
sameB=(b+1>=2*.99)
can=np.ones(N,bool)
for i in range(2):
    a+=.5-.99*(~sameB)
    b+=.5-.99*sameB
    can&=(a>=0)&(b>=0)
log('edge policy',can,.08)
lost=settle(0.,1.03,.99,q,loss=.12)
lostgrid=settle(0.,1.03,.99,(np.arange(200000)+.5)/200000,loss=.12)
log('12 percent loss',lost,lostgrid.mean())
assert (lost<=settle(0.,1.03,.99,q)).all()
log('informed fill',settle(1-q,1.,1.,q),1.)
log('fresh independent reset',rng.integers(0,2,N)==rng.integers(0,2,N),.5)
pclean=rng.random((N,3))<.90
repeat=rng.random(N)<.5
log('independent photons',repeat,.5)
log('clean only',repeat&pclean.all(axis=1),.5*.90**3)
log('recovery blocks 40 percent of repeats',repeat&(rng.random(N)>.4),.3)
# No resets, random split on every gate. Simulate actual balances at both pads.
r=rng.random(N);s=1-r;records=[];start=r.copy()
for j in range(7):
    z=rng.random(N);r+=z;s+=1-z
    pay=r>=1
    assert np.array_equal(~pay,s>=1)
    r-=pay;s-=~pay
    assert abs(r+s-1).max()<1e-12
    records.append(pay)
log('random pair',records[1]==records[0],1/3)
log('lag two',records[2]==records[0],.5)
count=np.array(records).sum(axis=0)
perm=Counter(sum(v[i+1]<v[i] for i in range(7)) for v in permutations(range(8)))
theory=[]
for m in range(8):
    f=perm[m]/factorial(8)
    p=(count==m).mean()
    assert abs(p-f)<.005
    theory.append(dict(A=m,permutation=f,observed=p,independent=binom.pmf(m,7,.5)))
save(name+'-counts',theory)
save(name+'-trials',trials)
null=.08+.015;alt=.5*.9**3-.015;n=200;k=44
size=exp(-2*n*(k/n-null)**2);miss=exp(-2*n*(alt-k/n)**2)
assert max(size,miss)<.01
save(name+'-test',[dict(n=n,cut=k,size=size,miss=miss,binomial_size=binom.sf(k,n,null),binomial_miss=binom.cdf(k,n,alt))])
fig,(p,b)=figure(name,'A random first split tests what the pads can still afford',(11.8,4.25))
x=np.linspace(0,1.6,241)
for h,col in [(1,blue),(.99,orange),(.96,green)]:
    vals=[union(0,c,h) for c in x]
    p.plot(x,vals,label='Each payment ≥ '+str(h),lw=2.1,color=col)
p.axhline(.5,ls='--',color=gray,lw=1.3,label='Independent ideal photons')
p.scatter([1.03],[.08],color=orange,s=43)
p.set(xlabel='Total energy stored before the three launches',ylabel='Fraction with two final payments alike',
      title='First pad empty, second pad preloaded',xlim=(.8,1.6),ylim=(-.035,.92))
p.legend(fontsize=8,loc='upper left')
x=np.arange(8)
b.bar(x-.18,[r['permutation'] for r in theory],width=.36,color=blue,label='No exchange, one in reserve')
b.bar(x+.18,[r['independent'] for r in theory],width=.36,color=orange,label='Independent photons')
b.set(title='If all seven splits are random',xlabel='Payments at pad A',ylabel='Probability',xticks=x,ylim=(0,.64))
b.legend(loc='upper center',fontsize=8)
finish(fig,name)
