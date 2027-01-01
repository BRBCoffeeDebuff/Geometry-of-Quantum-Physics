"""Continuous support recursion versus exact lattice feasibility and witness trees."""
from fractions import Fraction as F
from math import sqrt
from functools import lru_cache
from common import np,save,figure,finish,blue,orange,green,gray
name='splitdepth'
rng=np.random.default_rng(73021)
eps=1e-9
cap=96
def merge(raw):
    out=[]
    for a,b in sorted(raw):
        if b<a-eps:
            continue
        if not out or a>out[-1][1]+eps:
            out.append([a,max(a,b)])
        else:
            out[-1][1]=max(out[-1][1],b)
    return out
def intersects(A,B):
    return [(max(a,c),min(b,d)) for a,b in A for c,d in B if max(a,c)<=min(b,d)+eps]
def next_level(prev,error):
    alpha,beta=1-error,1+error
    # Clip all amounts at cap. A child cannot exceed its own parent.
    raw=[]
    def edge(x,sgn):
        return 2*x+.5*beta+sgn*sqrt(2*x*beta+.25*beta*beta)
    for a,b in prev:
        for c,d in prev:
            low=max(alpha,a+c,edge(max(a,c),-1))
            high=min(cap,b+d,edge(min(b,d),1))
            if low<=high+eps:
                raw.append([low,high])
    return merge([(0.,0.)]+intersects(prev,merge(raw)))
def has(I,x):
    return any(a-eps<=x<=b+eps for a,b in I)
def grid(den,depth,bias):
    # No interval logic. Check all possible child pairs and their exact moment range.
    num=bias.numerator
    s=bias.denominator
    M=den*cap
    allowed=np.ones(M+1,bool)
    for d in range(1,depth+1):
        new=np.zeros(M+1,bool)
        for j in range(M+1):
            i=np.arange(j//2+1,dtype=np.int64)
            v=(j-2*i[allowed[i]&allowed[j-i]])**2*s
            if len(v):
                new[j]=min(v)<=(s+num)*den*j and max(v)>=(s-num)*den*j
        allowed=new
        yield d,allowed

intervals,checks,branches,records,power,noise=[],[],[],[],[],[]
all_levels={}
for bias in (F(0),F(1,50)):
    tol=float(bias)
    A={0:[[0.,cap]]}
    floor=1
    for h in range(1,9):
        A[h]=next_level(A[h-1],tol)
        for a,b in A[h]:
            intervals.append(dict(tol=tol,depth=h,lower=a,upper=b,point=int(b-a<eps)))
        if tol==0.:
            z=min(a for a,b in A[h] if b-a>eps)
            assert abs(z-floor)<eps
            floor=2*floor-max(i for i in range(floor+1) if i*(i+1)<2*floor)
        else:
            # Below the finite resolution limit every component intersects only the allowed bands.
            bands=merge([[k*(1-tol),k*(1+tol)] for k in range(cap+2)])
            for a,b in A[h]:
                if a<h*(1-tol)-eps:
                    assert any(l<=a+eps and min(b,h*(1-tol))<=r+eps for l,r in bands)
    all_levels[tol]=A
    for den in [4,7,10]:
        for depth,mask in grid(den,8,bias):
            exact=np.array([has(A[depth],j/den) for j in range(len(mask))])
            assert not np.any(mask&~exact)
            checks.append(dict(tol=tol,denominator=den,depth=depth,
                grid=len(mask),feasible=int(mask.sum()),continuous=int(exact.sum()),
                only_continuous=int((exact&~mask).sum())))
A=all_levels[0.]
# Construct witnesses with rational splits for a set of admissible roots, explicitly
# retaining both high and low squared differences at each nontrivial amount.
@lru_cache(None)
def feasible(j,h,den):
    if h==0:
        return True
    for i in range(j//2,-1,-1):
        if (j-2*i)**2<=den*j<=j*j and feasible(i,h-1,den) and feasible(j-i,h-1,den):
            if feasible(j,h-1,den):
                return True
    return False
seen=set()
def build(j,h,den):
    if h==0 or (j,h,den) in seen:
        return
    seen.add((j,h,den))
    i=next(i for i in range(j//2,-1,-1) if (j-2*i)**2<=den*j and
           feasible(i,h-1,den) and feasible(j-i,h-1,den))
    high=j*j
    low=(j-2*i)**2
    p=F(den*j-low,high-low) if high!=low else F(1)
    assert 0<=p<=1 and p*high+(1-p)*low==den*j
    branches.append(dict(depth=h,x=str(F(j,den)),smaller=str(F(i,den)),
                         larger=str(F(j-i,den)),p_extreme=str(p)))
    for z in {0,j,i,j-i}:
        if h>1:
            build(z,h-1,den)
for h in range(1,9):
    for k in (0,1,3,7,10,15,22,38,74):
        build(k,h,1)
    floor=int(min(a for a,b in A[h] if b>a+eps))
    build(10*floor+1,h,10)
assert has(A[6],13.5) and not has(A[6],13.9) and has(A[6],14.1)
for x in (1.5,2.5,5.2,8.4,13.5,13.9,14.1,20.5,24.5,25.5):
    for h in (2,4,6,8):
        noise.append(dict(x=x,depth=h,exact=int(has(A[h],x)),two_percent=int(has(all_levels[.02][h],x))))
def radius(n):
    return .005+2*np.sqrt(np.log(1000)/(2*n))
for n in [500,12000]:
    for label in ('fraction','ordinary','mean_only'):
        if label=='ordinary':
            # Two independent single inputs through a complete two-level optical tree.
            leaves=np.zeros((n,4))
            for _ in range(2):
                leaves[np.arange(n),rng.integers(4,size=n)]+=1
            want=0.
            deviation=0.
        elif label=='fraction':
            # On 3/8 of trials send .5 and 1, otherwise 1.5 and zero.
            leaves=np.zeros((n,4))
            idx=np.arange(n)
            split=rng.random(n)<3/8
            start=2*rng.integers(2,size=n)
            leaves[idx,start+rng.integers(2,size=n)]=np.where(split,.5,1.5)
            leaves[idx,2-start+rng.integers(2,size=n)]=split
            # Conditional on a daughter of 1.5 tune it to the same law, with a .5/1 split.
            change=(~split)&(rng.random(n)<3/8)
            leaves[idx[change],start[change]]=.5
            leaves[idx[change],start[change]+1]=1.
            want=.09375
            deviation=.25*np.sqrt(3/8*5/8)
        else:
            # One detector lights, at either .5 or 1.5. Each imbalance
            # has the right unconditioned mean square but the conditional law fails.
            y=np.where(rng.random(n)<.75,.5,1.5)
            leaves=np.zeros((n,4))
            leaves[np.arange(n),rng.integers(4,size=n)]=y
            want=.1875
            deviation=.25*np.sqrt(.75*.25)
        totals=leaves.reshape(n,2,2).sum(2)
        both=(leaves[:,::2]-leaves[:,1::2])**2
        root=(totals[:,0]-totals[:,1])**2-totals.sum(1)
        v=((totals-both)*(totals<1)).sum(1)
        assert abs(v.mean()-want)<5*deviation/np.sqrt(n)+.0001
        records.append(dict(case=label,n=n,root_residual=root.mean(),level_two_residual=(both-totals).sum(1).mean(),
                            low_score=v.mean(),expected=want,threshold=radius(n),reject=int(v.mean()>radius(n))))
for n in (500,1000,2000,5000,10000,12000,20000):
    power.append(dict(n=n,threshold=radius(n),min_alternative=3/32,
                 power=.999 if 2*radius(n)<3/32 else 0.))
for tag,tab in zip(('data','checks','branches','trials','power','noise'),
                   (intervals,checks,branches,records,power,noise)):
    save(name+'-'+tag,tab)
fig,(ax,bx)=figure(name,'A finite tree of balanced measurements constrains the total',(11.1,4.3))
def draw(axis,level,limits,maxd,color):
    for h in range(1,maxd+1):
        for a,b in level[h]:
            if a>limits[1]+1 or b<limits[0]-1:
                continue
            if abs(b-a)<eps:
                axis.scatter(a,h,s=14,color=color,zorder=3)
            else:
                axis.plot([a,b],[h,h],lw=6,color=color,solid_capstyle='round')
    axis.set(xlim=limits,ylim=(maxd+.55,.45),xlabel='Total action in candidate units',yticks=range(1,maxd+1))
draw(ax,A,(-.6,25),7,blue)
ax.set(title='Exact noise law',ylabel='Number of splitting levels')
draw(bx,all_levels[.02],(-.3,9),6,green)
bx.set(title='Two percent relative allowance')
finish(fig,name)
