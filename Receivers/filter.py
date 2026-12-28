"""Unconditional number probabilities for mode-wise collection of a fixed grade."""
from collections import Counter
from math import factorial,prod
import numpy as np
from scipy.optimize import minimize
from common import save
from ripples import partitions


def law(t):
    n=len(t)
    a=np.zeros(n+1)
    b=np.zeros(n+1)
    a[0]=1.
    r=1-t
    for j in range(1,n+1):
        aa=a[:j][::-1]
        a[j]=r[:j]@aa/j
        b[j]=(r[:j]@b[:j][::-1]+t[:j]@aa)/j
    return a[n],b[n],(a-b)[n-1::-1]/np.arange(1,n+1)


def enumerate_counts(t):
    total=np.zeros(len(t)+1)
    for part in partitions(len(t)):
        weight=1/prod(k**v*factorial(v) for k,v in Counter(part).items())
        p=np.array([weight])
        for k in part:
            p=np.convolve(p,[1-t[k-1],t[k-1]])
        total[:len(p)]+=p
    return total


def upper_band(n):
    # Exact one-variable maximization after rearrangement, comparing all edge indices.
    k=np.arange(1,n+1)
    sharp=-1.
    best=-1.
    for j in range(n//3+1,n+1):
        t=(k>j).astype(float)
        _,p,g=law(t)
        t[j-1]=1
        top=law(t)[1]
        if top>sharp:
            sharp=top
        slope=g[j-1]
        eta=np.clip(slope*j*j/2,0,1) if 2*j<=n else float(slope>0)
        t[j-1]=eta
        score=law(t)[1]
        if score>best+1e-13:
            best=score
            edge=j
            transmit=eta
    return dict(n=n,sharp_upper_band=sharp,edge=edge,transmit=transmit,upper_band=best)


def numerical(rng,n):
    row=upper_band(n)
    k=np.arange(1,n+1)
    t=(k>row["edge"]).astype(float)
    t[row["edge"]-1]=row["transmit"]
    sharp=max(law((k>=j).astype(float))[1] for j in k)
    def obj(v):
        _,p,g=law(v)
        return -p,-g
    found=[]
    for init in [t,np.ones(n),np.zeros(n),*rng.random((12,n))]:
        res=minimize(obj,init,method="L-BFGS-B",jac=True,bounds=[(0.,1.)]*n,
                     options={"ftol":1e-14,"gtol":1e-10,"maxiter":1000})
        assert res.success or np.max(abs(res.x-np.clip(res.x-res.jac,0,1)))<1e-7
        found.append(-res.fun)
    return dict(**row,sharp=sharp,full=law(np.ones(n))[1],gray=law(np.full(n,.5))[1],
          best_found=max(found),worst_local=min(found),partial_gain=row["upper_band"]-sharp,
          over_band=max(found)-row["upper_band"])


def main():
    rng=np.random.default_rng(3222000)
    scan=[]
    for eta in np.linspace(0,1,101):
        t=np.array([eta,1.])
        p0,p1,g=law(t)
        scan.append(dict(eta=eta,p0=p0,p1=p1,p2=1-p0-p1,binary=1-p0))
        assert abs(p1-.5-eta*(1-eta))<1e-12
    save("filter-data",scan)
    # Simulated individual mode losses, with an equal prior on the two grade-2 partitions.
    n=1024
    rows=[]
    for eta in (1.,.5):
        high=rng.random(n)<.5
        u=np.where(high,1,rng.binomial(2,eta,n))
        counts=np.bincount(u,minlength=3)
        rows.append(dict(eta=eta,trials=n,zero=int(counts[0]),one=int(counts[1]),
                    two=int(counts[2]),fraction=counts[1]/n,
                    null_risk=np.exp(-n*.095**2),miss=np.exp(-n*.105**2)))
    save("filter-test",rows)
    checks=[]
    for n in range(2,17):
        t=rng.uniform(.1,.9,n)
        p0,p1,g=law(t)
        p=enumerate_counts(t)
        dg=[]
        for delta in np.eye(n)*1e-5:
            dg.append((law(t+delta)[1]-law(t-delta)[1])/2e-5)
        err=max(abs(g-dg))
        assert max(abs(p[0]-p0),abs(p[1]-p1),abs(p.sum()-1),err)<1e-8
        assert law(np.zeros(n))[0]==1.
        checks.append(dict(n=n,zero=p0,one=p1,partition_error=max(abs(p[0]-p0),abs(p[1]-p1)),
                           gradient_error=err))
    save("filter-check",checks)
    save("filter-opt",[numerical(rng,n) for n in [*range(2,17),24,32,37,48,64,96,128]])


if __name__=="__main__":
    main()
