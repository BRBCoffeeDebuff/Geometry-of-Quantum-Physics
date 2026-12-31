"""Check the ordinal argument with discrete matchings, optical amplitudes and finite ladders."""
from itertools import permutations,combinations
from math import comb,ceil,log,log1p,sqrt,exp
from fractions import Fraction
import numpy as np
from common import save
from weak import packets

R = sqrt(2)
ALT = Fraction(147,100)


def matchings(n):
    weights = [comb(n,k) for k in range(n+1)]
    possible = conserving = 0
    for s in permutations(range(n+1)):
        if any(weights[s[k]]!=w for k,w in enumerate(weights)):
            continue
        possible += 1
        if sum(i==k for i,k in enumerate(s))>1 or any(s[s[k]]!=k for k in range(n+1)):
            continue
        conserving += 1
        assert all(i+k==n for i,k in enumerate(s))
    assert conserving==1
    return dict(n=n,weight_preserving=possible,involutions_with_at_most_one_fixed=conserving)


def interval(N,use_two):
    # Compare all k times the second payment with multiples of the first.
    # Adding frequency 2 also supplies even benchmarks above the cap N.
    limits = {Fraction(h*i,k) for h in ([1,2] if use_two else [1])
              for i in range(1,N+1) for k in range(1,N+1)}
    lo = max([t for t in limits if float(t)<R]+[Fraction(0)])
    hi = min([t for t in limits if float(t)>R]+[None],key=lambda t:float(t) if t else np.inf)
    pair = [(k*f,k*e) for f,e in [(1,Fraction(1)),(R,ALT)]+([(2,Fraction(2))] if use_two else [])
            for k in range(1,N+1)]
    ok = all((a>b)==(c>d) and (a==b)==(c==d) for (a,c),(b,d) in combinations(pair,2))
    assert ok==(lo<ALT and (hi is None or ALT<hi))
    return dict(cap=N,include_double=int(use_two),lower=str(lo),upper=str(hi) if hi else "",
                low=float(lo),high=float(hi) if hi else "",alternative=int(ok))


def field(n,p):
    v = np.array([[sqrt(1-p)],[sqrt(p)]])
    return abs(packets(v,n)[:,0])**2


def mismatch(n,p):
    k = np.arange(n+1)
    v = field(n,p)
    b = np.array([comb(n,int(j))*p**j*(1-p)**(n-j) for j in k])
    assert max(abs(b-v))<1e-9
    rows = []
    for w in [1,R,2]:
        for u in [.07,.4]:
            response = np.exp(-2*u*w*k)
            casc = v@response
            direct = field(n,1-p+p*exp(-2*u*w))[-1]
            assert abs(direct-casc)<1e-9
            rows.append(dict(n=n,p=p,omega=w,u=u,direct=direct,cascade=casc,
                             max_count_error=max(abs(b-v))))
    return rows


def failures():
    # A three-level control that passes for its top and fails when a daughter is retested.
    e = np.array([0,1,1.7,2.7])
    assert max(abs(e[::-1]+e-e[-1]))<1e-9
    assert abs(2*e[1]-e[2])>.29
    rows = []
    for size in (1,2,3,8,16,64):
        # All finite sizes extend into ONE common, weakly ordered family.
        for n in sorted({1,min(2,size),size}):
            for p in (.5,.3,.7):
                unit = 1+.2/size
                k = np.arange(n+1)
                y = unit*k
                mass = field(n,p)
                assert np.all(np.floor(y)==k)
                assert max(abs(y[::-1]+y-n*unit))<1e-9
                err = max(abs(mass@s**np.floor(y)-(1-p+p*s)**n) for s in (.1,.25,.9))
                assert err<1e-9
                rows.append(dict(original=size,incident_level=n,p=p,total=unit*n,
                                 one=unit,mean=mass@y,max_error=err))
    return rows


def main():
    save("order-pairs",[matchings(n) for n in range(1,9)])
    limits = [interval(n,d) for n in [*range(1,9),10,16,64] for d in (False,True)]
    save("order-data",limits)
    save("order-modes",[row for n in [1,2,3,4,5,6,7,8,10,16,64]
                        for p in [.5,.3,.7] for row in mismatch(n,p)])
    save("order-flat",failures())
    rare = []
    for n in (3,8,10,16,64):
        p = n/2**n
        rare.append(dict(n=n,one_left=p,trials_for_99pct=ceil(log(.01)/log1p(-p))))
    save("order-rare",rare)
    gap = (float(ALT)-R)/2
    save("order-test",[dict(common=R/2,alternative=float(ALT)/2,threshold=R/2+gap/2,
                            bias=.002,risk=.01,n=ceil(log(100)/(2*(gap/2-.002)**2)))])


if __name__=="__main__":
    main()
