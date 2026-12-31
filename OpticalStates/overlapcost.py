"""Compare face averages, ranks and finite minimax LPs, without Monte Carlo."""
from itertools import combinations
from math import comb
from functools import lru_cache
import numpy as np
from scipy.optimize import linprog
from common import save


def partition(n, m, limit):
    if m == 1:
        if n <= limit:
            yield [n]
        return
    for i in range((n+m-1)//m, min(limit,n)+1):
        for rest in partition(n-i,m-1,i):
            yield [i]+rest


def catalogue(m):
    # Include exact masks, a mesh of sorted shapes, near-dark and near-tied rows.
    n = 18
    rows = [np.r_[np.ones(j)/j,np.zeros(m-j)] for j in range(1,m+1)]
    rows.extend(np.array(x)/n for x in partition(n,m,n))
    for d in [1.e-3,1.e-8,1.e-12]:
        for x in [np.r_[1., np.full(m-1,d)], 1+d*np.arange(m),
                  np.r_[1.,1.,np.full(m-2,d)], np.geomspace(1,d,m)]:
            rows.append(x/sum(x))
    return np.stack(rows)


def profile(X,s):
    # Evaluate the actual conditional ratio for every illuminated subset.
    n,m = X.shape
    out = np.zeros(n)
    for a in combinations(range(m),s):
        z = X[:,a]
        u = z.sum(axis=1)
        out += np.divide((z*z).sum(axis=1),u,out=np.zeros(n),where=u>0)
    return out/comb(m-1,s-1)-1/s


def rank(x):
    # Exact finite recursion over active sets. No exponential clocks simulated.
    @lru_cache(None)
    def rec(active):
        if not active:
            return np.zeros(0)
        y = x[list(active)]
        p = y/y.sum()
        rest = np.zeros(len(active)-1)
        for i,t in enumerate(p):
            rest += t*rec(active[:i]+active[i+1:])
        return np.r_[p@y, rest]
    h = rec(tuple(np.flatnonzero(x>0)))
    h = np.pad(h,(0,len(x)-len(h)))
    return np.arange(1,len(x)+1)*(h-np.r_[h[1:],0.])


def harmonic(X):
    out = np.ones(len(X))
    for a,b in combinations(X.T,2):
        out += np.divide(4*a*b,a+b,out=np.zeros_like(a),where=a+b>0)
    return out


def optimize(Q,C,target):
    # Mix independent report shapes with all column permutations equiprobable.
    # Each shape induces its own calibrated symmetric likelihood channel.
    n = Q.shape[1]
    result = linprog(np.r_[np.zeros(n),1.],A_ub=np.c_[Q,-np.ones(len(Q))],
                     b_ub=np.zeros(len(Q)),A_eq=np.array([np.r_[np.ones(n),0.],np.r_[C,0.]]),
                     b_eq=[1.,target],method="highs",
                     options={"primal_feasibility_tolerance":1.e-10,
                              "dual_feasibility_tolerance":1.e-10})
    assert result.success
    return result.fun


rows, tests = [],[]
for m in (3,4,5,6,7,8,12):
    X = catalogue(m)
    A = np.sqrt(X).sum(axis=1)**2
    H = harmonic(X)
    C = (A-1)/(m-1)
    Q = np.stack([profile(X,s) for s in range(2,m+1)])
    B = Q[:,:m]  # Uniform supports as measured directly, no envelope input.
    k = np.arange(1,m+1)
    # Check the closed formula of the preceding note independently.
    closed = np.array([[(m/j*(1-comb(m-s,j)/comb(m,j))-1)/s
                       for j in range(1,m+1)] for s in range(2,m+1)])
    assert abs(B-closed).max()<1.e-10
    assert np.diff(B,axis=1).max()<0 and np.diff(B,n=2,axis=1).min()>-1.e-10
    for i,x in enumerate(X):
        a,h = A[i],H[i]
        err = 0.
        if m<12 or i<m or i>=len(X)-4 or i%37==0:
            w = rank(x)
            err = max(abs(sum(w)-1),-min(w),abs(B@w-Q[:,i]).max(),abs(k@w-h))
        dist = min(np.linalg.norm(np.sqrt(np.sort(x)[::-1])-np.sqrt(y))**2 for y in X[:m])
        lower = np.array([np.interp(a,k,z) for z in B])
        gap = min(Q[:,i]-lower)
        assert err<1.e-9 and gap>-1.e-9 and dist<=4*(a-h)+1.e-9
        tests.append(dict(m=m,row=i,x=" ".join(format(float(v),".14g") for v in x),
                          overlap_size=a,harmonic_size=h,nearest_mask=dist,
                          min_gap=gap,rank_error=err if m<12 or i<m or i>=len(X)-4 or i%37==0 else ""))
    for c in [0,.1,.2,.27,1/3,.38,.5,.72,.9,1]:
        lp = optimize(Q,C,c)
        face = np.array([np.interp(1+c*(m-1),k,z) for z in closed])
        value = max(face)
        old = max(np.interp(1+c*(s-1),np.arange(1,s+1),1/np.arange(1,s+1))-1/s
                  for s in range(2,m+1))
        assert abs(lp-value)<1.e-9
        rows.append(dict(m=m,C=c,old_lower=old,minimax=value,finite_lp=lp,
                         error=abs(lp-value),worst_face=2+np.argmax(face),reveal=(1-1/m)*(1-c)))
save("overlapcost-data",rows)
save("overlapcost-shapes",tests)
print(len(rows),len(tests),max(r["error"] for r in rows),min(r["min_gap"] for r in tests))
checks = [r["rank_error"] for r in tests if r["rank_error"]!=""]
print(len(checks),max(checks))
print([r for r in rows if r["m"]==8 and r["C"]==1/3])
