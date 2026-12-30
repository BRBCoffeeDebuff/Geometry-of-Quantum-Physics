"""53H. A mixed increment on two disjoint pairs, evaluated two ways."""
from collections import Counter
from functools import cache
from itertools import product
from math import comb
from scipy.stats import binom
from common import save
from sixthturn import diagrams,det


def below(lam):
    yield from product(*(range(b,a+1) for a,b in zip(lam,lam[1:])))


@cache
def two_spins(lam):
    if len(lam)>4:
        counts=Counter()
        for mu in below(lam):
            counts.update(two_spins(mu))
        return counts
    k=Counter()
    for mu in below(lam):
        for nu in below(mu):
            # First spin degree and second magnetic frequency.
            k[nu[0]-nu[1],2*sum(mu)-sum(lam)-sum(nu)]+=1
    out=Counter()
    for (a,b),c in k.items():
        if b<0:
            assert k[a,-b]==c
            continue
        d=c-k[a,b+2]
        assert d>=0
        if d:
            out[a,b]=d
    return out


@cache
def h(n,m,count,t):
    # count copies of a 2x2 pair of trace t, with all other eigenvalues one.
    if n<0:
        return 0
    if count==0:
        return comb(n+m-1,n) if m else int(n==0)
    return h(n,m-2,count-1,t)+t*h(n-1,m,count,t)-h(n-2,m,count,t)


def char(lam,c,t):
    m=len(lam)
    return det([[h(lam[i]-i+j,m,c,t) for j in range(m)] for i in range(m)])


@cache
def equal_end(lam,b):
    # Multiplicity of one fixed weight with final m-1 entries all b.
    if len(lam)==1:
        return 1
    return sum(equal_end(mu,b) for mu in below(lam) if sum(mu)==sum(lam)-b)


def inspect(lam):
    m=len(lam)
    n=sum(lam)
    d=char(lam,0,0)
    spins=two_spins(lam)
    assert d==sum(c*(a+1)*(b+1) for (a,b),c in spins.items())
    good=0
    for j in range(n//(m-1)+1):
        good+=(1 if j*m==n else m)*equal_end(lam,j)
    frac=(d-good)/d
    quarter=lambda n:[1,0,-1,0][n%4]
    half=lambda n:(n+1)*(-1)**n
    vals=[]
    for t,f in [(0,quarter),(-2,half)]:
        direct=sum(c*(a+1-f(a))*(b+1-f(b)) for (a,b),c in spins.items())
        other=d-2*char(lam,1,t)+char(lam,2,t)
        assert direct==other
        vals.append(direct/(4*d))
    nz=sum(c*(a+a%2)*(b+b%2) for (a,b),c in spins.items())
    kind="scalar" if n==0 else "mark" if lam[0]==1 and n in (1,m-1) else "other"
    if kind=="other":
        assert (d-good)*(m+1)>=d*(m-1)
        if n%m==0:
            assert (d-good)*(m+1)>=d*m
        assert nz*m*(m-1)>=8*(d-good)
        assert vals[0]+1e-9>=nz/(4*d)
    else:
        assert vals[0]==0
    return dict(m=m,degree=n,diagram=".".join(map(str,lam)),kind=kind,dimension=d,
                multiple=frac,both=nz/d,quarter=vals[0],half=vals[1],bound=2/(m*(m+1)))


def main():
    rows=[inspect(lam+(0,)) for m in (4,5,6,8,7) for n in range(15)
          for lam in diagrams(n,m-1,n)]
    save("disjoint-data",rows)
    out=[]
    for m in range(4,9):
        s=[r for r in rows if r["m"]==m and r["kind"]=="other"]
        x=min(s,key=lambda r:r["quarter"])
        out.append(dict(m=m,checked=len(s),least=x["quarter"],limit=x["bound"],
                        example=x["diagram"],least_multiple=min(r["multiple"] for r in s),
                        least_half=min(r["half"] for r in s),
                        least_neutral=min(r["quarter"] for r in s if r["degree"]%m==0),
                        neutral_bound=2/(m*m-1),equal=sum(
                            abs(r["quarter"]-x["bound"])<1e-12 for r in s)))
    save("disjoint-minima",out)
    save("disjoint-four",[r for r in rows if r["m"]==4 and r["degree"]<=9])
    p=.1*2/(4*5)-.0005
    q=.0005
    k=int(binom.ppf(.025,5000,p))-1
    row=dict(n=5000,k=k,p=p,q=q,size=binom.cdf(k,5000,p),miss=binom.sf(k,5000,q))
    save("disjoint-power",[row])
    print(len(rows),row,out[0])


if __name__=="__main__":
    main()
