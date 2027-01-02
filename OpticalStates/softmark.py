"""53A. Robust mark selection, three-arm stress test and a coherent detector fault."""
from functools import cache
from itertools import product
from math import pi,sqrt
import numpy as np
from scipy.stats import binom
from common import save


@cache
def weights(row,target):
    if len(row)==1:
        return 1,int(row==target)
    d=z=0
    for sub in product(*(range(b,a+1) for a,b in zip(row,row[1:]))):
        D,Z=weights(sub,target[:-1])
        d+=D
        if sum(row)-sum(sub)==target[-1]:
            z+=Z
    return d,z


def branch():
    out=[]
    for m in [3,4,5,7]:
        for gaps in product(range(4 if m!=7 else 3),repeat=m-1):
            if not any(gaps):
                continue
            top=np.r_[np.cumsum(gaps[::-1])[::-1],0]
            t=sum(top)%m
            if t not in (0,1):
                continue
            row=tuple(map(int,top-sum(top)//m))
            d,z=weights(row,(t,)+(0,)*(m-1))
            if t==1:
                if row[0]==1 and row[-1]==0:
                    continue
                assert (m+1)*m*z<=2*d
            elif m==3 and gaps!=(1,1):
                assert 9*z<=d
            else:
                assert (m+1)*z<=d
            out.append(dict(m=m,top=" ".join(map(str,row)),t=int(t),dimension=d,
                            multiplicity=z,orbit_fraction=(m if t else 1)*z/d))
    return out


def bounds(m,e,eps):
    d=64/41 if m==3 else 2*m/(m+1)
    k=min(.5,d*(1-1/m)-1)
    a=d*sqrt(e/m)
    delta=min(1.,((a+sqrt(a*a+k*(eps+d*e)))/k)**2)
    alpha=sqrt(e)+sqrt(delta)
    r=sqrt(min(1.,delta+(m-1)/(m-2)*alpha**2))
    if r>=1:
        return delta,1.
    u=sqrt(2*m)*alpha/sqrt(1-r*r)
    return delta,min(1.,r+u+u*u)


def opposite(m,p):
    # Work on C^m tensor its conjugate. A scalar component and a traceless diagonal.
    I=np.eye(m)
    x=np.arange(m)
    F=np.exp(2j*pi*np.outer(x,x)/m)/sqrt(m)
    J=I/sqrt(m)
    a=I[:,[0]]@I[[0],:]
    v=sqrt(p)*J+sqrt((1-p)*m/(m-1))*(a-J/sqrt(m))
    assert abs(np.linalg.norm(v)-1)<1.e-9
    e=1-abs(v[0,0])**2
    y=F@v@F.conj().T
    B=2*np.linalg.norm(y-np.diag(np.diag(y)))**2
    assert abs(B-2*(1-p))<1.e-9
    assert abs(1-e-(sqrt(p/m)+sqrt((1-p)*(1-1/m)))**2)<1.e-9
    # PVM labels diagonal, off-diagonals are a miss.
    return dict(m=m,scalar=p,cal_error=e,cost=float(B),
                miss=float(np.linalg.norm(y-np.diag(np.diag(y)))**2),
                haar=2*m*(1-p)/(m+1))


def swap(m):
    # Rank-one reflection, not a new path law.
    a=np.r_[np.ones(m//2),np.zeros(m//2)]/sqrt(m//2)
    b=np.r_[np.zeros(m//2),np.ones(m//2)]/sqrt(m//2)
    w=(a-b)/sqrt(2)
    H=np.eye(m)-2*np.outer(w,w)
    e=max(1-abs(np.diag(H))**2)
    assert np.linalg.norm(H@a-b)<1e-9
    tv=np.sum(abs(abs(H@a)**2-abs(a)**2))/2
    assert abs(e-4*(m-1)/m**2)<1e-9
    return dict(m=m,cal=float(e),tv=float(tv),budget=1.)


def main():
    cases=branch()
    save("softmark-weights",cases)
    table=[opposite(m,p) for m in [3,4,7,12] for p in [0.,1/m,.45,.5,.51,.7,1.]]
    save("softmark-zero",table)
    rows=[]
    for m in [3,4,7,16,128]:
        for e in np.logspace(-12,-2,51):
            d,q=bounds(m,e,e)
            rows.append(dict(m=m,error=float(e),outside=d,output=q))
    save("softmark-data",rows)
    faults=[swap(m) for m in [4,8,16,32,64,128,256,512,1024]]
    save("softmark-faults",faults)
    # One 128-path diagnostic, 20 launches. A miss counts against mismatch detection.
    rng=np.random.default_rng(5301)
    data=[]
    for p in [.01,.99]:
        x=rng.binomial(20,p,size=10000)
        data.append(dict(p=p,threshold=10,theory=binom.sf(9,20,p),fraction=float(np.mean(x>=10)),
                         mean=float(x.mean())))
    save("softmark-test",data)
    print(len(cases),max(r["dimension"] for r in cases),faults[5],data)
    for m in (3,4,7,128):
        print(m,bounds(m,1e-8,1e-8))


if __name__=="__main__":
    main()
