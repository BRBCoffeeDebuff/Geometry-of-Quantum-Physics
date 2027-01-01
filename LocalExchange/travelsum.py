"""Static endpoint formula and tests independent of the time-expanded argument."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog,linear_sum_assignment
from itertools import permutations,product
from functools import lru_cache
from pathlib import Path
import csv
from fractions import Fraction as F
from math import isqrt
name='travelsum'
rng=np.random.default_rng(78023)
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

def cover_check(n,x,on):
    # independent time graph with all ports including optional endpoints
    A,R=sides(on)
    groups={}
    for k,i in enumerate(A+R):
        for e,t in zip(E,x):
            if i not in e:continue
            for j in range(n):
                # A deleted endpoint remains physical, so internal appearances
                # incident to it cannot be singletons. Label them blocked below.
                groups.setdefault((e,j+(t if i in P else 0)),[]).append(k*n+j)
    a=n*len(A);r=n*len(R)
    active=np.ones(a+r,int)
    weight=np.zeros((a,r),int)
    for (e,k),q in groups.items():
        if len(q)==1:
            removed=next((v for v in e if v in on),None)
            if removed is not None and 0<=k<n:continue
            active[q[0]]=0
    for q in groups.values():
        if len(q)==2:
            i,j=q
            weight[i,j-a]=active[i]+active[j]
    row,col=linear_sum_assignment(weight,maximize=True)
    return int(sum(active)-weight[row,col].sum())
def endpoint_lp(x,on,direction):
    H,R=sides(on)
    dx={e:g*direction*(1 if on else -1) for e,g in zip(E,x)}
    # Bounds on starts include missing neighbors. One variable per endpoint.
    low=[max([0]+[-dx[e] for e in E if i in e]) for i in H]
    A=[];b=[]
    for i in H:
        for j in R:
            e=''.join(sorted(i+j))
            if e in E:
                A.append([-int(i==k) for k in H]+[int(j==k) for k in R])
                b.append(dx[e])
    lp=linprog([1]*len(H)+[-1]*len(R),A_ub=A,b_ub=b,
               bounds=[(a,None) for a in low]+[(None,None)]*len(R))
    assert lp.success and np.max(abs(lp.x-np.rint(lp.x)))<1e-8
    return lp.fun

def forms():
    return sorted(set(tuple(i-j for i,j in zip(a,b)) for on in profiles
                  for a,b in product(choices(on),repeat=2)))
linear=forms()
assert len(linear)==201
save(name+'-sums',[dict(private=on or 'none',terms=' '.join(e for e,b in zip(E,c) if b))
                   for on in profiles for c in choices(on)])
past=[]
for label in ('data','trials'):
    with Path(__file__).with_name('countends-'+label+'.csv').open() as f:
        for r in csv.DictReader(f):
            x=tuple(1 if t=='+' else -1 for t in r['signs']) if label=='data' else tuple(map(int,r['shifts'].split()))
            ans=values(x)
            assert ans==tuple(int(r[k]) for k in ['silent','only13','only28'])
            past.append(x)
assert len(past)==384
rows=[]
for i in range(150):
    x=tuple(int(t) for t in rng.integers(-6,7,8))
    if i==0:x=(0,)*8
    if i==1:x=(3,)*8
    if i==2:x=(3,-3,3,-3,-3,3,3,-3)
    if i==3:x=(2,2,-3,-2,3,0,-2,-2)
    ans=values(x)
    assert max(ans)==max(dot(c,x) for c in linear)
    for on,t in zip(profiles,ans):
        left,right=[endpoint_lp(x,on,d) for d in (1,-1)]
        assert abs(left+right-t)<1e-8
        for n in sorted({1,max(t-1,1),max(t,1),t+1,t+9}):
            got=cover_check(n,x,on)
            assert got==max(0,n-t)
            rows.append(dict(case=i,x=' '.join(map(str,x)),private=on or 'none',
                    width=n,loss=got,B=t,left=int(round(left)),right=int(round(right))))
    past.append(x)
save(name+'-data',rows)
controls=[]
for x in past:
    a,b,c=values(x)
    controls.append(dict(steps=' '.join(map(str,x)),B=max(a,b,c),silent=a,only13=b,only28=c,
                         must_choose=B(x,False,True),ignore_deleted=B(x,True,False)))
save(name+'-controls',controls)
def root(k):
    n=10**24
    f=isqrt(k*n*n)
    return F(f,n),F(f+1,n)
cal=[]
for count in (1,2):
    x=[root(2),root(3) if count==2 else (F(-1),F(-1))]+[(F(i),F(i)) for i in (2,-2,1,0,1,-1)]
    z=[a+b for a,b in x]
    best=max(linear,key=lambda c:dot(c,z))
    assert best==(1,-1 if count==1 else 0,1,-1,-1,1,1,-1)
    for margin in [F(0),F(1,1000),F(1,100)]:
        def interval(c):
            lo=sum(min((2*a-margin)*v,(2*b+margin)*v) for (a,b),v in zip(x,c))
            hi=sum(max((2*a-margin)*v,(2*b+margin)*v) for (a,b),v in zip(x,c))
            return lo,hi
        lo,hi=interval(best)
        runner=max(interval(c)[1] for c in linear if c!=best)
        assert runner<lo
        corners=[B([u+v*margin for u,v in zip(z,sign)]) for sign in product([-1,1],repeat=8)]
        assert lo<=min(corners)<=max(corners)<=hi
        assert max(corners)-min(corners)==2*margin*sum(map(abs,best))
        cal.append(dict(radicals=count,per_coordinate_ps=float(margin),coefficients=' '.join(map(str,best)),
                lower_ps=float(lo),upper_ps=float(hi),width_ps=float(hi-lo),
                next_upper_ps=float(runner),lower_exact=str(lo),upper_exact=str(hi)))
save(name+'-calibration',cal)
fig,(a,b)=figure(name,'The whole timing calculation fits into 34 sums',(11,4.25))
x=(2*np.sqrt(2),-2,4,-4,2,0,2,-2)
for i,(on,col) in enumerate(zip(profiles,(blue,green,orange))):
    # Use the same sign of x in all three lists. Negation preserves a range.
    z=[dot(tuple(map(abs,c)),x) for c in choices(on)]
    a.plot([min(z),max(z)],[i,i],color=col,lw=4)
    a.scatter(z,[i]*len(z),color=col,s=55,edgecolor='white',zorder=3)
    a.text((min(z)+max(z))/2,i+.18,f'Range {np.ptp(z):.3f} ps',ha='center',color=col)
a.set(yticks=range(3),yticklabels=['Silent','13 on','28 on'],ylim=(-.33,2.48),xlabel='Sum of delay differences (ps)',title='Choose the widest range')
a.invert_yaxis()
b.set(title='Uncertainty with 1 fs error per delay',xlabel='Width of the enclosure for B (ps)')
b.barh([0,1,2],[4.33648608528,1.37775596231,.016],height=.5,color=[gray,blue,green])
b.set(yticks=[0,1,2],yticklabels=['Cell estimate','Averaging','Delay sums'],xlim=(0,5.2))
b.invert_yaxis()
for j,v in enumerate([4.33648608528,1.37775596231,.016]):
    b.text(v+.09,j,f'{v:.3f}',va='center')
finish(fig,name)
