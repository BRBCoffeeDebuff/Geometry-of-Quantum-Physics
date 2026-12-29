"""Worst-level adversaries, independent finite optimization and channel stress tests."""
from math import ceil,log,sqrt,comb,exp
import numpy as np
from scipy.special import zeta
from scipy.optimize import linprog
from scipy.stats import binom
from common import save

SEED = 36291


def sums(d,s):
    if s<=d+1:
        return np.inf,np.inf
    if d==1:
        return zeta(s),zeta(s-1)-zeta(s)
    if d==2:
        return zeta(s-1),zeta(s-2)-zeta(s-1)
    raise ValueError(d)


def design(d,t,B):
    Z,M = sums(d,1/t)
    return min(1/Z,B/M)


def finite(d,t,B,K):
    n = np.arange(K+1,dtype=float)
    g = np.array([comb(int(i)+d-1,d-1) for i in n])
    # Per-energy total mass and an auxiliary lower floor on p_i (1+n_i)^(1/t).
    # Optimize directly on constraints supplied by the number-selective devices.
    w = (n+1)**(-1/t)
    G = np.column_stack([-np.eye(K+1),g*w])
    result = linprog(np.r_[n*0,-1],np.vstack([G,np.r_[n,0]]),np.r_[n*0,B],
                     [np.r_[n*0+1,0]],[1],method="highs",
                     options={"primal_feasibility_tolerance":1e-10,
                              "dual_feasibility_tolerance":1e-10})
    assert result.success
    analytic = max(g@w,(n*g)@w/B)**t
    return analytic,(-result.fun)**(-t)


def isometry(rng,m,n):
    T = rng.standard_normal((m,n))+1j*rng.standard_normal((m,n))
    V,_ = np.linalg.qr(T,mode='reduced')
    assert np.max(abs(V.conj().T@V-np.eye(n)))<1e-12
    return V


def run(V,X):
    # X holds signal-reference amplitudes. Environment dimension is two.
    Y = (V@X).reshape(2,-1)
    return Y.T@Y.conj()


def distance(V,W,X):
    return sum(abs(np.linalg.eigvalsh(run(V,X)-run(W,X))))/2


def stress():
    rng = np.random.default_rng(SEED)
    tests = []
    for t in [.4,.31]:
        for d in [3,6,10]:
            a = design(1,t,.5)
            p = a*(1.+np.arange(d))**(-1/t)
            p[0] += 1-sum(p)
            P = np.diag(np.sqrt(p))
            for trial in range(24):
                V = isometry(rng,2*d,d)
                W = isometry(rng,2*d,d)
                X = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
                X /= np.linalg.norm(X)
                mass = np.sum(abs(X)**2,axis=1)
                delta = distance(V,W,P)
                actual = distance(V,W,X)
                moment = mass@(p**(-t))
                E = mass@np.arange(d)
                bound = moment*delta**t
                assert actual<=bound+1e-10 and bound<=((1+E)/a**t)*delta**t+1e-10
                tests.append(dict(theta=t,dim=d,trial=trial,mean=E,delta=delta,
                                  actual=actual,interpolated=bound,ratio=actual/bound))
    # Generic unrelated devices can make the upper bound larger than one.
    # Follow-up at small separations, with the same energy cap.
    for t in [.4,.31]:
        d = 6
        a = design(1,t,.5)
        p = a*(1.+np.arange(d))**(-1/t)
        p[0] += 1-sum(p)
        P = np.diag(np.sqrt(p))
        for trial in range(24,48):
            V = isometry(rng,2*d,d)
            Y = isometry(rng,2*d,d)
            angle = 10.**(-2-(trial-24)%4)
            W,R = np.linalg.qr(V+angle*Y)
            W = W*(np.diag(R)/abs(np.diag(R)))[None,:]
            X = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
            X /= (1.+np.arange(d))[:,None]
            X /= np.linalg.norm(X)
            mass = np.sum(abs(X)**2,axis=1)
            delta = distance(V,W,P)
            actual = distance(V,W,X)
            E = mass@np.arange(d)
            bound = (mass@(p**(-t)))*delta**t
            assert actual<=bound+1e-10 and bound<=((1+E)/a**t)*delta**t+1e-10
            tests.append(dict(theta=t,dim=d,trial=trial,mean=E,delta=delta,
                              actual=actual,interpolated=bound,ratio=actual/bound))
    return tests


def rel(q,p):
    return q*log(q/p)+(1-q)*log((1-q)/(1-p))


def main():
    blocks,limits = [],[]
    for d in (1,2):
        for B in (.5,2):
            for t in (.25,.4,.5,.31):
                for K in (4,8,16,32,64):
                    c,r = finite(d,t,B,K)
                    assert abs(c-r)<1e-8
                    blocks.append(dict(modes=d,budget=B,theta=t,max_level=K,
                                       formula=c,lp=r,error=abs(c-r)))
                a = design(d,t,B)
                limits.append(dict(modes=d,budget=B,theta=t,floor=a,
                                   constant=a**(-t) if a else "unbounded"))
    save("probe-data",blocks)
    save("probe-limits",limits)
    save("probe-random",stress())
    cases = []
    d,t,B = 1,.4,.5
    a = design(d,t,B)
    for n in range(1,65):
        w = a*(1+n)**(-1/t)
        g = (1/(1+B))*(B/(1+B))**n
        # Ordinary rare-flag channels, then a phase flip with a diagonal mixture.
        x = np.diag(np.sqrt([1-w,w])).ravel()
        v = np.diag([1,1,-1,-1])
        full = np.outer(x,x)
        diag = np.diag(x*x)
        dist = lambda H: np.linalg.norm(H-v@H@v,ord='nuc')/2
        assert abs(dist(full)-2*sqrt(w*(1-w)))<1e-12
        ratio = 1/((1+n)*w**t)
        assert abs(ratio-a**(-t))<1e-10
        cases.append(dict(n=n,power=w,thermal=g,power_ratio=ratio,
                          thermal_ratio=1/((1+n)*g**t),pure_phase=dist(full),
                          erased_phase=dist(diag)))
    save("probe-flags",cases)
    growth = []
    for m in range(2,19):
        n = np.arange(1,2**m+1,dtype=float)
        # d=1, theta=.5. Divergent energy at a floor of one.
        M = np.sum(n/(1+n)**2)
        growth.append(dict(cutoff=len(n),required_mean=a*M,
                           endpoint_constant=max(np.sum((1+n)**(-2))+1,M/B)**.5))
    save("probe-endpoint",growth)
    tests = []
    for label,p in [("power",cases[7]["power"]),("thermal",cases[7]["thermal"])]:
        eps = .00001
        mid = p/2
        assert mid>eps
        N = ceil(log(100)/min(rel(mid,eps),rel(mid,p-eps)))
        k = int(mid*N)+1
        upper = binom.sf(k-1,N,eps)
        lower = binom.cdf(k-1,N,p-eps)
        assert max(upper,lower)<.01
        mean = sum(j*cases[j-1][label] for j in range(1,33))
        tests.append(dict(probe=label,p8=p,mean32=mean,bias=eps,threshold=mid,N=N,
                          min_count=k,false_positive=upper,false_negative=lower))
    save("probe-test",tests)


if __name__=="__main__":
    main()
