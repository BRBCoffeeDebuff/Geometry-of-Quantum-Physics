"""29F. Fixed-size binomial gates for direct and separate measurements."""
from math import sqrt
import numpy as np
from scipy.stats import binom
from common import save

CAP = .128047
D = .01
RHO = .17
EFF = .90
BIAS = .00005
RIDGES = (0.,.001,.003,.01,.03,.1,.3,1.)


def plan(ridge=0.):
    x = np.arange(4)*.5
    G = np.exp(-.5*(x[:,None]-x[None,:])**2)
    c = np.linalg.solve(G[:3,:3]+ridge*np.eye(3),G[:3,3])
    a = np.r_[-c,1.]
    q = float(a@G@a)
    return a,q


def next_limit(q,rho):
    return min(1.,((sqrt(q)+2*D)/rho-D)**2)


def pair(ridge):
    a,q = plan(ridge)
    weights = 2*np.array([a[j:]@a[:-j] for j in (1,2,3)])
    scale = sum(abs(weights))
    base = a@a
    slack = sqrt(CAP)-D*(2*sum(abs(a))-1-abs(a[0]))
    nominal = .5+(q-base)/(2*scale)
    limit = .5+(slack**2-base)/(2*scale) if slack>0 else -1.
    return float(nominal),float(limit),weights


def gate(label, bad, good, alpha, power, bias=0.):
    # Return an explicit sufficient size. A discrete quantile can make
    # feasibility nonmonotone, so this is not a minimum-size claim.
    upper = good>bad
    name = "at_least" if upper else "at_most"
    result = dict(test=label,bias=bias,unsafe=bad,design=good,sense=name,
                  launches="",cutoff="",size="",power="",status="overlap")
    if abs(good-bad)<1.e-12:
        return result
    assert 0<bad<1 and 0<=good<=1
    def trial(n):
        if upper:
            k = int(binom.isf(alpha,n,bad))+1
            p = binom.sf(k-1,n,bad)
            u = binom.sf(k-1,n,good)
        else:
            k = int(binom.ppf(alpha,n,bad))-1
            p = binom.cdf(k,n,bad)
            u = binom.cdf(k,n,good)
        if p<=alpha and u>=power:
            return k,float(p),float(u)
    lo,hi = 0,1
    while trial(hi) is None:
        lo,hi = hi,2*hi
        if hi>2**45:
            raise ArithmeticError("rates too close for design")
    while hi-lo>1:
        n = (lo+hi)//2
        if trial(n) is None:
            lo = n
        else:
            hi = n
    cutoff,p,u = trial(hi)
    result.update(launches=hi,cutoff=cutoff,size=p,power=u,status="usable")
    return result


def calibration(label,p,limit,bias,alpha,lower=False):
    t = 1 if lower else -1
    # For a lower limit, the smallest good rate must beat the largest
    # unsafe rate. For an upper limit, reverse both inequalities.
    bad = EFF*limit+t*bias
    good = EFF*p-t*bias
    if t*(good-bad)<=0:
        return dict(test=label,bias=bias,unsafe=bad,design=good,
                    sense="at_least" if lower else "at_most",
                    launches="",cutoff="",size="",power="",status="overlap")
    return gate(label,bad,good,alpha,.995,bias)


def main():
    a,q = plan()
    L = sum(abs(a))
    qlim = (RHO*(sqrt(CAP)+D)-2*D)**2
    assert abs(next_limit(qlim,RHO)-CAP)<1.e-14
    train = gate("each_order",EFF*D**2,.000001,.001,.995)
    hold = gate("fourth",CAP+.005,.30-.005,.005,.98)
    shared = train["launches"]*3+hold["launches"]
    rows,totals = [train,hold],[]
    for bias in (0.,BIAS,.0001,.00015,.0002,.0003,.0004,.0005):
        direct = [calibration("combined",q/L**2,qlim,bias,.001),
                  calibration("last_only",1/L**2,RHO**2,bias,.001,True)]
        pairs = [calibration("ridge_"+str(r),*pair(r)[:2],bias,.002) for r in RIDGES]
        rows.extend(direct+pairs)
        use = [p for p in pairs if p["status"]=="usable"]
        best = min(use,key=lambda p:p["launches"]) if use else None
        x = shared+sum(d["launches"] for d in direct) if all(d["status"]=="usable" for d in direct) else ""
        y = shared+best["launches"] if best else ""
        totals.append(dict(bias=bias,common=shared,direct=x,best_pair=y,
                           pair_setting=best["test"] if best else "",ratio=y/x if x and y else ""))
    for row in rows:
        if row["bias"]==BIAS or row["test"] in ("each_order","fourth"):
            print(row)
    print(totals[1])
    save("null-cost",rows)
    save("null-summary",totals)


if __name__=="__main__":
    main()
