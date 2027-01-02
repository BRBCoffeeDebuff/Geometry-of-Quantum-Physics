"""Unequal priors, signed contrast fixed by a positive diagonal probe."""
import numpy as np
from scipy.optimize import linprog
from common import save


def floor(p, c):
    a = max(p, 1-p)
    b = 1-a
    u = max(.5, a*c*c/(b+a*c*c))
    return a*b-c*np.sqrt(a*b*u*(1-u))


def failures(p, c):
    s = np.sqrt((1-p)/p)
    return np.clip(c*np.array([1/s, s]), c*c, 1.)


def run(p, cs):
    # Propagate the unnormalized unresolved pair. Store conclusive weights.
    alive = np.sqrt([1-p,p])
    gone = np.zeros(2)
    prev = np.ones(2)
    last_c, cost, out = 1.,0.,[]
    for c in cs:
        f = failures(p,c)
        ratios = f/prev
        assert min(ratios)>=0 and max(ratios)<1+1.e-13
        ops = np.sqrt(np.vstack([ratios, np.diag(np.maximum(0,1-ratios))]))
        old = alive[1]**2/(alive@alive)
        paths = ops*alive
        weights = (paths**2).sum(axis=1)
        gone += weights[1:]
        alive = paths[0]
        z = alive[1]**2/weights[0] if weights[0] else .5
        cost += weights@((np.array([z,0.,1.])-old)**2)
        err = max(abs(gone.sum()+weights[0]-1), abs(gone[1]+z*weights[0]-p),
                  abs(alive.prod()-c*np.sqrt(p*(1-p))), abs(cost-floor(p,c)),
                  abs(ops[0].prod()-c/last_c))
        assert err < 1.e-9
        out.append(dict(p=p, C=c, minimum=cost, fixed=p*(1-p)*(1-c),
                        remaining=weights[0], share=z, pole0=gone[0], pole1=gone[1], error=err))
        last_c,prev=c,f
    return out


def grid(p,c,n):
    # LP has no knowledge of the number, location or type of optimal reports.
    x = np.linspace(0,1,n+1)
    coeff = np.array([np.ones_like(x),x,np.sqrt(x*(1-x))])
    b = np.array([1,p,c*np.sqrt(p*(1-p))])
    opt = linprog((x-p)**2,A_eq=coeff,b_eq=b,method="highs",
                  options={"dual_feasibility_tolerance":1.e-10,
                           "primal_feasibility_tolerance":1.e-10})
    assert opt.success and max(abs(coeff@opt.x-b))<1.e-9
    return opt.fun


data, checks = [],[]
for p in [.5,.7,.3,.93,.999]:
    cs = np.unique(np.r_[np.linspace(1,0,201), np.sqrt(min(p,1-p)/max(p,1-p))])[::-1]
    data += run(p,cs)
    for c in [.1,.5,.67,.8,.95,.99]:
        value = floor(p,c)
        for n in (1000,4000,16000):
            lp = grid(p,c,n)
            assert lp >= value-1.e-9
            checks.append(dict(p=p,C=c,intervals=n,grid=lp,minimum=value,excess=lp-value))
save("biasedjump-data",data)
save("biasedjump-grid",checks)
print(len(data),max(r["error"] for r in data))
for n in (1000,4000,16000):
    print(n,max(r["excess"] for r in checks if r["intervals"]==n))
print([r for r in data if r["p"]==.7 and abs(r["C"]-.8)<1.e-10])
