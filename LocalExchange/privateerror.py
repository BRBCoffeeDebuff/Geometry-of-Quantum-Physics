"""Unequal private timing biases. Static prediction and direct weighted clock assignments."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog,linear_sum_assignment
from itertools import permutations,product
from functools import lru_cache
from pathlib import Path
import csv
from fractions import Fraction as F
from math import isqrt
name='privateerror'
rng=np.random.default_rng(78024)
P='457';Q='1238'
E='15 17 24 25 34 37 48 78'.split()
profiles=('','13','28')
def sides(on):
    return (P,''.join(u for u in Q if u not in on)) if on else (Q,P)
@lru_cache(None)
def choices(on,stay=True,deleted=True):
    # List signed coefficient vectors. All essential vertices have one partner.
    H,R=sides(on)
    out=set()
    for pick in product(*[([None] if stay else [])+[e for e in E if v in e and
              (deleted or not set(on)&set(e))] for v in H]):
        if all(any(e and u in e for e in pick) for u in R):
            out.add(tuple(int(e in pick)*(1 if on else -1) for e in E))
    return sorted(out)
def dot(c,x):return sum(a*b for a,b in zip(c,x,strict=True))
def span(x,on,*args):
    z=[dot(c,x) for c in choices(on,*args)]
    return max(z)-min(z)
def values(x,*args):return tuple(span(x,on,*args) for on in profiles)
def B(x,*args):return max(values(x,*args))

def calc(x,h,n):
    c=tuple(max(F(0),1-F(k,n)) for k in values(x))
    r=[min(F(1),F(abs(k),n)) for k in h]
    rates=[max(r)]+r
    def benefit(v,b):
        return min(v,v+b*(1-2*v))
    cand=[benefit(v,b) for v,b in zip(c,rates)]
    v=min(*cand,1-max(r))
    return v,c,r,cand
def vertices(h,n):
    h=min(abs(h),n)
    return sorted({(0,0),(n,n),(0,h),(h,0),(n-h,n),(n,n-h)})
def clock(x,h,W):
    # W is an integer or half-integer. Each public shift is integral, even for a short cell.
    # Use half-step units for probabilities. Integrate the two layer sizes separately.
    assert (2*W)%1==0
    den=int(2*W)
    def both(n):
        # Benefit matrix between public Q points and P points. A singleton can
        # be matched to its own dummy. Any unused entry can score zero.
        mat=np.zeros((7*n,7*n),int)
        for e,d in zip(E,x):
            v=next(z for z in e if z in P);u=e.replace(v,'')
            j=Q.index(u);i=P.index(v)
            for k in range(n):
                a=j*n+k;b=i*n+k
                if 0<=k-d<n:mat[a,b-d]=1
                else:mat[a,3*n+a]=1
                if not (0<=k+d<n):mat[4*n+b,b]=1
        return mat
    sizes=[den//2,(den+1)//2]
    graphs={n:both(n) for n in set(sizes) if n}
    best=None
    for a,b in product(*[vertices(2*u,den) for u in h]):
        # Q order 1,2,3,8. Each covered public Q slot saves 1-2p.
        probs=[a[0],b[0],a[1],b[1]]
        val=0
        for n in sizes:
            if n==0:continue
            q=np.repeat(den-2*np.array(probs),n)
            gain=np.r_[q,np.zeros(3*n,int)][:,None]+np.r_[np.full(3*n,den),np.zeros(4*n,int)]
            net=np.maximum(0,graphs[n]*gain)
            I,J=linear_sum_assignment(net,maximize=True)
            val+=int(n*(7*den-sum(probs))-net[I,J].sum())
        if best is None or val<best[0]:best=val,a,b
    return F(best[0],den**2),str(best[1:])

def record(x,h,W,tag):
    direct,bits=clock(x,h,W)
    value,c,r,cand=calc(x,h,W)
    assert direct==value,(x,h,W,direct,value)
    naive=min(min(c),min(c)+max(r)*(1-2*min(c)),1-max(r))
    return dict(test=tag,width=W,public=' '.join(map(str,x)),error13=h[0],error28=h[1],
        c0=c[0],c13=c[1],c28=c[2],direct=direct,formula=value,cost=float(value)/7,
        chosen=bits,ignore_location=naive,omit_last=min(cand))
rows=[]
for i in range(400):
    W=F(int(rng.integers(1,33)),2)
    x=tuple(map(int,rng.integers(-3,4,8)))
    h=tuple(map(int,rng.integers(0,12,2)))
    rows.append(record(x,h,W,'random'))
series={'zero':(0,)*8,'parallel':(1,)*8,'mixed':(2,2,-3,-2,3,0,-2,-2),'small':(0,1,0,0,0,0,0,0)}
for key,x in series.items():
    for n in (2,3,4,6):
        for h in product(range(n+1),repeat=2):
            rows.append(record(x,h,n,key))
    for h in [(1,0),(0,1),(3,1),(31,3),(1,31),(50,50)]:
        rows.append(record(x,h,53,key))
for u in range(26):
    for h in [(0,u),(u,0)]:
        rows.append(record(series['mixed'],h,25,'location'))
assert any(r['direct']!=r['ignore_location'] for r in rows)
assert any(r['direct']!=r['omit_last'] for r in rows)
save(name+'-data',rows)
old=[]
with Path(__file__).with_name('clockgraph-cases.csv').open() as f:
    for row in csv.DictReader(f):
        n=int(row['n'])
        x=tuple(map(int,row['steps'].split()))
        h=tuple(map(int,row['private'].split()))
        target=calc(x,h,n)[0]
        assert F(int(row['raw']),n*n)==target
        old.append(dict(case=row['case'],n=n,reference_raw=row['raw'],predicted_sum=target,
                        rate=float(target)/7))
save(name+'-regression',old)
# Actual continuous clock test with a nonzero private shift.
samples=[]
n=16
for u in [0,1,3,7,8,10,15,16]:
    d=u/n
    # 25,34,78 answer on both appearances. 15 serves the left edge of setting 1.
    # Switch off 15 for a private shift above half a range.
    count=100000
    S=rng.random(count)*n
    T=(1+rng.random(count))*n
    public=(S<1)&(u<=8)
    at5=(S+1<1)&(u<=8)
    private=T<n+u
    at3=T+u<n+u
    assert not at3.any() and not at5.any()
    load=public.astype(int)+private
    target=calc(series['parallel'],(u,0),n)[0]
    observed=np.mean(abs(load-1))
    assert abs(observed-float(target))<.01
    samples.append(dict(width=n,shift=u,planned=target,n=count,observed=observed,
                       blank=np.mean(load==0),double=np.mean(load==2)))
save(name+'-samples',samples)
# Use exact reference powers from the same seven-setting score. The existing
# exponential decision remains unchanged. No new statistical threshold.
series_rows=[]
for tag,x in [('aligned',(1,)*8),('staggered',(-1,-1,-1,1,-1,1,-1,1)),
              ('loop',(-1,1,-1,1,-1,1,1,-1))]:
    for u in [0,1]:
        val=calc(x,(u,u),250)[0]/7
        series_rows.append(dict(case=tag,step_ps=4,private_ps=u*4,wave=val,
                protected=float(val)-.01,photon_upper=.06000010))
save(name+'-trials',series_rows)
fig,(a,b)=figure(name,'Which path has the timing error matters',(11.3,4.15))
for j,(key,c) in enumerate([('error13',blue),('error28',orange)]):
    data=[r for r in rows if r['test']=='location' and r['error28' if j==0 else 'error13']==0]
    a.plot([r[key]/25 for r in data],[r['cost']*100 for r in data],
           color=c,lw=2.5,label=['Error on 13','Error on 28'][j],ls=['-','--'][j])
a.set(xlim=(0,1),ylim=(-.2,10.5),xlabel='Private mismatch as fraction of range',ylabel='Errors per 100 launches',
      title='Same public delays, different private errors')
a.legend(fontsize=9)
for j,(key,c) in enumerate([('error13',blue),('error28',orange)]):
    z=[r for r in rows if r['test']=='location' and r['error28' if j==0 else 'error13']==0 and r[key]<=7]
    b.plot([r[key] for r in z],[r['cost']*100 for r in z],'.-',ms=8,color=c,lw=2)
b.set(title='The first seven steps, enlarged',xlabel='Private error in steps out of 25',ylabel='Errors per 100 launches',xticks=range(8))
finish(fig,name)
