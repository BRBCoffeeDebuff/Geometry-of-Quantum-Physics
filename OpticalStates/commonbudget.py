"""52Y. Worst orientation, interlacing counts and absolute-order instability."""
from fractions import Fraction as F
from itertools import product
from functools import cache
from math import comb,pi,cos
import numpy as np
from scipy.stats import binom
from common import save


@cache
def count(row):
    # Counts of all weights and weights with NO negative entry, by branching.
    if len(row)==1:
        return 1,int(row[0]>=0)
    all_count=positive=0
    for x in product(*(range(b,a+1) for a,b in zip(row,row[1:]))):
        t,p=count(x)
        all_count+=t
        if sum(row)>=sum(x):
            positive+=p
    return all_count,positive


def sym(m,k):
    return comb(m+k-1,k) if k>=0 else 0


def counts():
    rows=[]
    for m,n,k in product([2,3,4,5,7],[1,2,5,11],[0,1,2,3,5]):
        top=(n+k,)+(0,)*(m-2)+(-k,)
        T,G=count(top)
        dim=sym(m,n+k)*sym(m,k)-sym(m,n+k-1)*sym(m,k-1)
        good=sym(m,n)*(sym(m,k)-sym(m,k-1))
        assert T==dim and G==good
        if k>0:
            assert F(T-G,T)>=F(m,m+n+1)
        rows.append(dict(m=m,n=n,k=k,dim=T,nonnegative=G,negative=(T-G)/T,
                         first_gap=m/(m+n+1)))
    return rows


def main():
    tests=counts()
    save("commonbudget-data",tests)
    controls=[]
    for m in [2,3,4,7]:
        for f in [-1.,-.01,0.,1e-4,1.]:
            # Exact double and split patterns: a nonuniform splitter and identity.
            d=abs(2+f)+(m-1)*abs(f)
            s=2*abs(1+f)+(m-2)*abs(f)
            p=np.arange(1.,m+1)
            p/=sum(p)
            u=sum(p[i]*p[j]*sum(abs(f+int(i==l)+int(j==l)) for l in range(m))
                  for i in range(m) for j in range(m))
            assert abs(u-(d*(p@p)+s*(1-p@p)))<1e-9
            assert u<=d+1e-9 and s<=d+1e-9
            phase=2*pi/3
            controls.append(dict(m=m,f=f,identity=d,tilted=u,minimum_input_bound=2+(m-2)*abs(f),
                                 untwisted_tv=0,raw_tv=int(f!=0),common_score=cos(m*f*phase)))
    save("commonbudget-shifts",controls)
    # K action on one forward and one conjugate copy with the same initial index.
    # A balanced splitter on those two arms gives opposite signs half the time.
    cases=[]
    for n in [1,2,5,11]:
        for t in [0,.2,.5,.91,1.]:
            cost=sum(p*q*(n+2*int(i!=j)) for i,p in enumerate((t,1-t))
                     for j,q in enumerate((t,1-t)))
            assert abs(cost-n-4*t*(1-t))<1e-9
            cases.append(dict(n=n,stay=t,cost=cost,negative=2*t*(1-t)))
    save("commonbudget-hidden",cases)
    rules=[]
    for e in [0.,.0001,.001,.01]:
        # m=3, n=2. Check common dark probability on first two paths.
        delta=8*e
        p=min(1.,delta+2*pi*e+.0005)
        k=int(binom.isf(.025,3000,p))+1
        rules.append(dict(excess=e,wrong_sector=delta,interval_error=delta+20*e,
                          upper_dark=p,threshold=k,size=binom.sf(k-1,3000,p),
                          power=binom.sf(k-1,3000,.03)))
    save("commonbudget-test",rules)
    print(len(tests),max(r["dim"] for r in tests),rules[2])


if __name__=="__main__":
    main()
