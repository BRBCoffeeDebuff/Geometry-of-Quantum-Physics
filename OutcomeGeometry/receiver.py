"""Two reciprocal experiments, one detector alphabet. No samples or curve fitting."""
from itertools import product
from math import ceil, exp, sqrt, log, factorial, comb
import numpy as np
from scipy.special import roots_laguerre
from scipy.stats import poisson
from ramp import drive
from common import save

rows = dict(zero=[1,0,0,0], one=[0,1,0,0], two=[0,0,1,0], three=[0,0,0,1],
            hidden=[0,.5,.5,0], signed=[0,2/3,-1/3,2/3])
W = np.array(list(rows.values()))
names = list(rows)
tol = 1e-9


def F(s):
    return W @ (s**np.arange(4))


def split(weights,mask):
    # Enumerate physical allocations, then test which occupied cells are allowed.
    m = len(weights)
    v = []
    for n in range(4):
        total = 0.
        for label in product(range(m),repeat=n):
            fired = set(label)
            if mask(fired):
                total += np.prod([weights[i] for i in label])
        v.append(total)
    return W @ v


def random_wave(s,k,cap):
    u,w = roots_laguerre(k)
    # Spectrally evolve the same finite optical generator at many amplitudes.
    a = np.diag(np.sqrt(np.arange(1,cap)),k=-1)
    d,V = np.linalg.eigh(1j*(a-a.T))
    psi = V[:4] @ (np.exp(-1j*np.outer(d,np.sqrt(s*u/(1-s))))*V[0].conj()[:,None])
    return W @ (np.abs(psi)**2 @ w)/(1-s)


def main():
    v = []
    for t in [0,.25,1,2,.73]:
        for cap in (8,16,32,64):
            p = drive(sqrt(t),cap)
            q = p.copy()
            q[1] = q[2] = (p[1]+p[2])/2
            err = np.max(abs(p[:4]-poisson.pmf(np.arange(4),t)))
            v.append(dict(t=t,cutoff=cap,p1=p[1],p2=p[2],each_hidden=q[1],
                          signed=W[-1]@p[:4],agreement_loss=p@p-q@q,max_error=err))
            if cap>=32:
                assert err<tol and abs(v[-1]['agreement_loss']-.5*(p[1]-p[2])**2)<tol
    save("receiver-wave",v)
    data,refine = [],[]
    for s in [.5,.25,.75,.37]:
        target = F(s)
        splitp = split([s/3,2*s/3,1-s],lambda fired: 2 not in fired)
        assert np.max(abs(splitp-target))<tol
        for k,cap in [(i,160) for i in (8,16,32,64,128)]+[(128,i) for i in (12,24,48,96)]:
            p = random_wave(s,k,cap)
            err = np.max(abs(p-target))
            refine.append(dict(s=s,order=k,cutoff=cap,worst_error=err))
            if k==128 and cap==160:
                assert err<tol
                for j,name in enumerate(names):
                    data.append(dict(s=s,label=name,thermal_rate=(1-s)*p[j],
                                     scaled_rate=p[j],allocation=splitp[j],formula=target[j]))
    save("receiver-data",data)
    save("receiver-refine",refine)
    bad = []
    for h in [1/32,1/16,1/8,1/6,1/4,1/2]:
        direct = split([h,h,1-2*h],lambda fired:fired=={0,1})
        delta = F(2*h)-2*F(h)+F(0)
        assert max(abs(direct-delta))<tol and min(direct[:-1])>=0
        bad.append(dict(h=h,two=direct[2],hidden=direct[4],signed=direct[-1],
                        inversion=delta[-1]))
    assert bad[1]['signed']<0
    save("receiver-signed",bad)
    collisions = []
    for m in (2,4,8,16,32):
        resolved = split([1/m]*m,lambda fired:len(fired)==2)
        assert abs(resolved[2]-(1-1/m))<tol
        collisions.append(dict(cells=m,two_reports_given_one=resolved[1],
                               two_reports_given_two=resolved[2],two_given_hidden=resolved[4]))
    save("receiver-cells",collisions)
    bounds = []
    for n in range(5):
        t = sqrt(n*(n+1))
        peak = poisson.pmf(n,t)
        other = poisson.pmf(n+1,t)
        gap = peak-other
        # Squared mismatch of a grouped response from the target q^n.
        q = .5
        d = q**n*(1-q)
        for eps in [.0001,.001,.002]:
            bounds.append(dict(n=n,t=t,peak=peak,runner_up=other,gap=gap,error=eps,
                               wave_mass_min=max(0,1-eps/gap),
                               two_groups_min=max(0,1-(1+2*q**n)*eps/d**2)))
    save("receiver-bounds",bounds)
    designs = []
    for test,scale in [('quiet',1),('random_wave',.5)]:
        a,b = scale*F(.5)[[1,4]]
        margin = (a-b)/2-.002
        n = ceil(log(100)/(2*margin**2))
        designs.append(dict(test=test,ideal=a,hidden=b,midpoint=(a+b)/2,bias=.002,
                            n=n,tail_max=exp(-2*n*margin**2)))
    save("receiver-test",designs)


if __name__=="__main__":
    main()
