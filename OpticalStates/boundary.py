"""A periodic, one-way bosonic boundary. Exact partitions and finite distance bounds."""
from math import pi,sqrt,log,ceil,exp
import numpy as np
from scipy.special import zeta
from common import save

K = pi*sqrt(2/3)
CAP = 18000


def partitions(n):
    # Euler's generalized pentagonal recurrence in exact integers.
    terms = []
    for j in range(1,n+1):
        x = j*(3*j-1)//2
        if x>n:
            break
        for q in [x,x+j]:
            terms.append((q,1 if j%2 else -1))
    a = [1]
    for i in range(1,n+1):
        z = 0
        for k,sgn in terms:
            if k>i:
                break
            z += a[i-k] if sgn==1 else -a[i-k]
        a.append(z)
    return a


def enumerate_occupations(n):
    # Add one oscillator at a time, independently of the recurrence.
    u = [1]+[0]*n
    for j in range(1,n+1):
        for t in range(j,n+1):
            u[t] += u[t-j]
    return u


def flip(p):
    v = np.array([sqrt(1-p),sqrt(p)])
    w = v*np.array([1,-1])
    result = sum(np.linalg.svd(np.outer(v,v)-np.outer(w,w),compute_uv=False))/2
    assert abs(result-2*sqrt(p*(1-p)))<1e-12
    return result


def finite_bound(L,cost):
    # E=1. cost[n] = -log smallest weight through n.
    # Optimize H for each low cutoff m on a logarithmic grid.
    N = np.arange(1,len(cost))
    best = (1.,0,0)
    grid = np.unique(np.r_[np.arange(0,21),np.geomspace(21,len(N),180).astype(int)])
    for m in grid:
        H = N[m:]
        if len(H)==0:
            continue
        y = 2/np.sqrt(H+1)+1/(m+1)+2*np.exp(np.minimum(0,-L+.5*(cost[m]+cost[H])))
        k = np.argmin(y)
        best = min(best,(y[k],m,H[k]))
    return best


def first_hidden(L,cost):
    # Finite sufficient criterion using 2 sqrt(p), keeping logarithms.
    hits = np.flatnonzero(cost>=2*(L+log(2)))
    assert len(hits)>0
    n = max(hits[0],2)
    return n,flip(1/n)


def main():
    P = partitions(CAP)
    assert P[:129]==enumerate_occupations(128)
    assert P[12]==77
    lp = np.array([log(p) for p in P])
    N = np.arange(CAP+1)
    rows = []
    for n in [1,2,4,8,12,16,32,64,128,256,512,1024,2048,4096,8192,CAP]:
        hr = K*sqrt(n)-log(4*n*sqrt(3))
        rows.append(dict(n=n,partitions=P[n],log_exact=lp[n],log_asymptotic=hr,
                         ratio=exp(lp[n]-hr),slope=lp[n]/sqrt(n)))
    save("boundary-data",rows)
    cost = {"power":lp+3*np.log1p(N)+log(zeta(3))}
    tail = []
    for b in [1.,.73]:
        for m in [8,16,32,64,128]:
            j = np.arange(1,m+1)
            Z = -np.log1p(-np.exp(-b*j)).sum()
            mean = np.sum(j/np.expm1(b*j))
            mass = np.exp(lp[:m+1]-b*N[:m+1])
            tail.append(dict(b=b,cutoff=m,log_product=Z,log_sum=log(mass.sum()),
                             mean_product=mean,mean_sum=N[:m+1]@mass/mass.sum()))
            if m==128:
                assert abs(Z-log(mass.sum()))<1e-9 and abs(mean-N[:m+1]@mass/mass.sum())<1e-9
                cost["thermal"+str(b)] = b*N+Z
    save("boundary-cutoff",tail)
    records = []
    for kind,c in cost.items():
        for L in [8,12,16,24,32,48,64,80,96,112,128,150]:
            n,signal = first_hidden(L,c)
            probe = flip(exp(-c[n]))
            assert probe<=exp(-L)*(1+1e-10)
            upper,m,h = finite_bound(L,c)
            leading = K/L if kind=="power" else sqrt(2*float(kind[7:])/L)
            assert signal<=upper+1e-9
            records.append(dict(source=kind,log_inverse=L,n=n,probe=probe,signal=signal,
                                upper=upper,low=m,high=h,asymptotic=leading))
    save("boundary-bounds",records)
    adversary = []
    for L in [8,16,32,64,96,128,150]:
        n,value = first_hidden(L,lp)
        adversary.append(dict(log_inverse=L,n=n,universal_lower=value,
                              scaled=value*L,limit=K))
    save("boundary-universal",adversary)
    visibility = []
    for frac in np.linspace(0,1,65):
        a = sqrt(11/12)
        b = np.exp(1j*pi*frac)/sqrt(12)
        visibility.append(dict(phase_pi=frac,plus=abs(a+b)**2/2,minus=abs(a-b)**2/2,
                               phase_erased=.5))
    assert abs(visibility[0]['plus']-visibility[-1]['plus']-flip(1/12))<1e-12
    save("boundary-phase",visibility)
    margin = flip(1/12)/2-.002
    L = ceil(log(100)/(2*margin**2))
    test = []
    for kind,c in cost.items():
        p = exp(-c[12])
        test.append(dict(probe=kind,pattern_weight=p,probe_distance=flip(p),
                         signal_distance=flip(1/12),identity=visibility[0]["plus"],
                         reversed=visibility[-1]["plus"],midpoint=.5,bias=.002,
                         launches=L,tail=exp(-2*L*margin**2)))
    save("boundary-test",test)


if __name__=="__main__":
    main()
