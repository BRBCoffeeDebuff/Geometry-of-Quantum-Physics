"""Counting resolved density quanta with a low-frequency threshold."""
from fractions import Fraction
from itertools import permutations
from collections import Counter
from math import factorial,prod,log,exp,sqrt
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from common import save
from orbital import cycle_type
from ripples import partitions


def probabilities(K,N):
    p=np.zeros((N+1,2))
    p[0,0]=1.
    for n in range(1,N+1):
        p[n]=p[n-1]
        if n>=K:
            a,b=p[n-K]
            p[n]+=np.array([-a,a-b])/n
    return p


def first_max(K):
    total=Fraction(0)
    m=K
    while True:
        total+=Fraction(1,m)
        if 2*total>=1:
            return K+m-1,2*total==1
        m+=1


def brute():
    rows=[]
    for n in range(1,9):
        freq=Counter(cycle_type(p) for p in permutations(range(n)))
        for K in range(1,n+2):
            p=probabilities(K,n)[n]
            enum=np.zeros(3)
            parts=np.zeros(3)
            for part in partitions(n):
                key=min(2,sum(k>=K for k in part))
                enum[key]+=freq[part]/factorial(n)
                parts[key]+=1/prod(k**v*factorial(v) for k,v in Counter(part).items())
            assert max(abs(enum-parts))<1e-10 and max(abs(p-parts[:2]))<1e-10
            rows.append(dict(n=n,K=K,enumerated=enum[1],partition=parts[1],recurrence=p[1]))
    save("longring-enum",rows)


def continuous(u):
    # Mark one resolved cycle. In this range the remainder has room for at most one more.
    assert 1<=u<=3
    return quad(lambda x:(1-log(max(1.,u-x)))/x,1,u,
                epsabs=2e-14,epsrel=2e-14,points=[u-1] if u>=2 else [])[0]


def main():
    brute()
    optimum=1+sqrt(exp(1))
    value=log(optimum)-2*quad(lambda t:log(t-1)/t,2,optimum)[0]
    opt=minimize_scalar(lambda u:-continuous(u),bounds=(1,3),method="bounded",options={"xatol":1e-13})
    assert abs(opt.fun+value)<1e-11 and abs(opt.x-optimum)<1e-7
    save("longring-limit",[dict(ratio=optimum,p1=value,by_integral=-opt.fun,ratio_search=opt.x)])
    data=[]
    rows=[]
    rng=np.random.default_rng(3221000)
    for K in (1,2,4,16,37,64,256,1024,4096,16384):
        p=probabilities(K,10*K)
        n,tie=first_max(K)
        assert abs(max(p[:,1])-p[n,1])<1e-10
        if tie:
            assert abs(p[n,1]-p[n+1,1])<1e-12
        p0,p1=p[n]
        rows.append(dict(K=K,grade=n,also_optimal=n+1 if tie else "",ratio=n/K,p0=p0,p1=p1,
                         p2plus=1-p0-p1,full_one=1/n,click=1-p0,offset=p1-value))
        for g in np.unique(np.r_[np.arange(0,6*K+1,max(1,K//256)),n]):
            zero,one=p[g]
            data.append(dict(K=K,n=int(g),u=g/K,p0=zero,p1=one,p2plus=1-zero-one,
                             full_one=1/g if g>0 else 0.,click=1-zero))
        if K==64:
            # Generate actual uniform permutations. No use of the recurrence in the draw.
            t=2048
            lengths=[cycle_type(rng.permutation(n)) for _ in range(t)]
            counts=np.bincount([min(2,sum(h>=K for h in p)) for p in lengths],minlength=3)
            threshold=p1+.06
            save("longring-test",[dict(K=K,n=n,trials=t,none=int(counts[0]),
                 single=int(counts[1]),multiple=int(counts[2]),true_one=sum(len(h)==1 for h in lengths),
                 predicted=p1,se=sqrt(p1*(1-p1)/t),reject_above=threshold,
                 null_bound=exp(-2*t*.04**2),miss=exp(-2*t*max(0.,.97-.02-threshold)**2))])
    save("longring-data",data)
    save("longring-step",rows)


if __name__=="__main__":
    main()
