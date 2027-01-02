"""Calibration tests of a smoothed timing bound, with graph counts as benchmarks."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
from collections import Counter
from fractions import Fraction as F
from scipy.optimize import linear_sum_assignment
name='clockerror'
rng=np.random.default_rng(78022)
# Public incidence. Each negative vertex has exactly two alternatives.
paths=['15','17','24','25','34','37','48','78']
P='457'
Q='1238'
pair={'1':'57','2':'45','3':'47','8':'47'}
def steps(s):
    return {(u,v):x for e,x in zip(paths,s) for u,v in (e,e[::-1]) if u in Q}
def find(parent,t):
    while parent[t]!=t:
        parent[t]=parent[parent[t]]
        t=parent[t]
    return t
def score(n,s,off='',broken=False):
    # off = negative vertices already served by A. No Q cells need be stored.
    if not n:return 0
    shift=steps(s)
    parent=list(range(3*n))
    root=set()
    edges=[]
    for u in Q:
        for v in pair[u]:
            h=shift[u,v]
            if not broken:
                # a P arrival alone when its Q partner would fall outside
                for j in range(max(0,min(n,n-h)),n):
                    root.add(P.index(v)*n+j)
                for j in range(min(n,-h)):
                    root.add(P.index(v)*n+j)
        if u in off:continue
        for j in range(n):
            end=[]
            for v in pair[u]:
                k=j-shift[u,v]
                if 0<=k<n:end.append(P.index(v)*n+k)
            if len(end)==1 and not broken:root.add(end[0])
            if len(end)!=2:continue
            a,b=end
            edges.append(a)
            parent[find(parent,a)]=find(parent,b)
    vert=Counter(find(parent,i) for i in range(3*n))
    num=Counter(find(parent,i) for i in edges)
    roots={find(parent,i) for i in root}
    return sum(max(0,num[i]-v)+int(num[i]==v-1 and i not in roots) for i,v in vert.items())
options=('','13','28','1328')
def states(n,s,broken=False):return tuple(score(n,s,t,broken) for t in options)
def code(s):return ''.join('+' if i>0 else '-' for i in s)

from functools import lru_cache
@lru_cache(None)
def B(s):
    n=sum(map(abs,s))
    return n-min(states(n,s)[:3])
def first():
    total=0
    for s in sorted(product([-1,0,1],repeat=8),key=lambda s:sum(map(abs,s))):
        for j in range(8):
            for step in [-1,1]:
                t=list(s);t[j]+=step;t=tuple(t);total+=1
                if abs(B(s)-B(t))>1:return total,s,t,B(s),B(t)
    return total,None

import csv
from pathlib import Path
import math
from scipy.integrate import quad
def D(s,t):return sum(abs(a-b) for a,b in zip(s,t))
def check(a,b,d):
    return a+b<=d or (a+b-d)**2<=4*a*b
total,witness=first()
assert witness is None
rows=[]
for i in range(3500):
    s=tuple(map(int,rng.integers(-6,7,8)))
    t=list(s);t[i%8]+=1;t=tuple(t)
    assert check(B(s),B(t),1)
    rows.append(dict(x=' '.join(map(str,s)),coordinate=i%8,B=B(s),incremented=B(t),
            delta=B(t)-B(s)))
save(name+'-data',rows)
with Path(__file__).with_name('countends-data.csv').open() as f:
    for r in csv.DictReader(f):
        assert B(tuple(1 if c=='+' else -1 for c in r['signs']))==int(r['K'])
assert B((1,)+(0,)*7)==1
save(name+'-scan',[dict(type='ternary unit perturbation',comparisons=total,unit_failures=0),
            dict(type='random integer shifts',comparisons=len(rows),unit_failures=sum(abs(r['delta'])>1 for r in rows))])
# x has one positive mismatch of duration 1. f15 indicates [0,1).
# The other active names 25,34,78 have fixed yes. Integrate the fractional
# change after a box average, with arithmetically aligned breakpoints.
smooth=[]
for k in (1,3,5,9,19):
    y=k/20
    a=.2;w=1-a
    t=np.linspace(0,w,1601)
    def f(z):return np.maximum(0,np.minimum(1,(1-z)/a))
    q=np.trapezoid(f(t+y),t)
    r=quad(lambda z:f(z+y),0,w,points=[z for z in (1-y,1-y-a) if 0<z<w])[0]
    assert abs(q-r)<1e-7
    exact=max(0,w-B((k,)+(0,)*7)/20)
    upper=w*min(1,(1-y)/a)
    assert exact-1e-12<=q<=upper+1e-12
    smooth.append(dict(shift=y,box=a,width=w,smoothed=q,integral=r,optimal=exact,upper=upper))
save(name+'-smooth',smooth)
t=rng.random(100000)
flag=lambda t:np.floor(t*1000000).astype(int)%2==1
assert np.mean(flag(t)!=flag(t+1e-6))>.99
narrow=(t<.025)
assert abs(np.mean(narrow)-.025)<.01
save(name+'-controls',[dict(case='fast',observed=np.mean(flag(t)!=flag(t+1e-6)),target=1),
               dict(case='altered 2.5 percent interval',observed=np.mean(narrow),target=.025)])
def radical(k):
    if k<0:return (F(k),F(k))
    n=10**20
    j=math.isqrt(k*n*n)
    return F(j,n),F(j+1,n)
def bound(s,scale,unc):
    x=[(2*a,2*b) for a,b in s]
    y=tuple(round(a*scale/2) for a,b in x)
    ref=F(2,scale)*B(y)
    delta=sum(max(abs(a-2*F(z,scale)),abs(b-2*F(z,scale)))+unc for (a,b),z in zip(x,y))
    # Round the cross term 2 sqrt(ref*delta) outward to 1e-15 ps.
    unit=10**15
    cross=F(1+math.isqrt(int(4*ref*delta*unit**2)),unit)
    lo=0 if delta>=ref else ref+delta-cross
    hi=ref+delta+cross
    return [float(z) for z in (ref,delta,lo,hi,hi-lo)]
cal=[]
for j in (1,2):
    s=[radical(2),radical(-1 if j==1 else 3)]+[(F(t),F(t)) for t in (2,-2,1,0,1,-1)]
    for q in ([12,70,408,985] if j==1 else [12,70,1463,1971]):
        for unc in [F(0),F(1,1000)]:
            a,d,lo,hi,width=bound(s,q,unc)
            cal.append(dict(radicals=j,q=q,unc_ps=float(unc),B_approx=a,D=d,lo=lo,hi=hi,width=width))
save(name+'-calibration',cal)
fig,(a,b)=figure(name,'A direct uncertainty bound for the clock comparison',(10.9,4.05))
delta=[r['delta'] for r in rows]
a.bar([-1,0,1],[delta.count(i) for i in (-1,0,1)],color=[orange,blue,green],width=.6)
a.set(title='Change one delay by one unit',xticks=[-1,0,1],xlabel='Change in B in the same units',ylabel='Profiles')
for j,(unc,c) in enumerate([(0,blue),(.001,orange)]):
    r=[v for v in cal if v['radicals']==1 and v['unc_ps']==unc]
    b.plot([x['q'] for x in r],[x['width'] for x in r],'.-',ms=10,color=c,label=['Exact inputs','1 fs allowance per difference'][j])
b.set(xscale='log',yscale='log',xlabel='Resolution parameter q',ylabel='Enclosure width (ps)',title='One irrational delay')
b.legend(fontsize=9)
finish(fig,name)
