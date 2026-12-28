"""One-copy local detection. Dimensionless modular frequency x, pulse time unit 1."""
import math
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import polygamma
from regions import grid, save

ALPHAS = (.5, .25, .75)
ORDERS = (2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 30, 40, 50, 60)


def const(a):
    return (np.sin(np.pi*a)/np.pi)**2


def kernel(x, a, u):
    """u=log t. Return I1,I2 and the minus overlap before normalization."""
    z = const(a)*x/(-np.expm1(-x))
    y = np.logaddexp(0., u-x)
    return z*np.array([np.exp(-a*x-y), np.exp(-a*x-2*y), np.exp(-x-y)])


def mesh(a, u, start=0., span=60, width=6):
    end = max(start, u, 0.) + span/a
    return np.linspace(start, end, 1 + math.ceil((end-start)/width))


def integrals(a, u, start=0., order=48, span=60):
    edges = mesh(a, u, start, span)
    nodes, weights = grid(order)
    h = np.diff(edges)[:, None]
    x = (edges[:-1, None]+h*nodes).ravel()
    return np.sum(kernel(x, a, u)*(h*weights).ravel(), axis=1)


def reference(a, u):
    # Independent adaptive integration, direct denominators and longer cutoff.
    points = sorted({0., 1., max(0., u-8), max(0., u), max(0., u+8),
                     max(0., u)+100/a})
    def term(x, rate, j):
        return x*math.exp(-rate*x)/(-math.expm1(-x))/(1+math.exp(u-x))**j
    return const(a)*np.array([
        sum(quad(term, lo, hi, args=(rate, j), epsabs=1e-105, epsrel=5e-12)[0]
            for lo, hi in zip(points, points[1:]))
        for rate, j in [(a, 1), (a, 2), (1, 1)]])


def witness(a, d):
    def residual(u):
        i1, i2, _ = integrals(a, u)
        return np.log(i1/i2-1)-u-np.log(d)
    u = brentq(residual, -3., -np.log(d)+6., xtol=3e-13)
    i1, i2, cross = integrals(a, u)
    actual = (i1/i2-1)*np.exp(-u)
    plus = i1*i1/i2
    minus = cross**2/(i2*actual)
    hit = actual+(1-actual)*(plus+actual*minus)
    assert abs(actual/d-1) < 1e-9 and plus+minus <= 1+1e-10
    return u, actual, plus, minus, hit


def commute(mass, scale, d, creation):
    # Vacuum tail of the normalized commuting oscillator.
    mean = mass/scale-int(creation)
    logq = -np.log1p(1/mean)
    L = int(np.floor(np.log(d)/logq))
    return scale*((L+int(creation))*d+mean*np.exp(logq*L))


def high_split(a, d, rho):
    cut = -rho*np.log(d)
    c = const(a)
    b = 1-a
    minus = commute(c*polygamma(1, b), c/b**2, d, True)
    low_mass = c*quad(lambda x: x*np.exp(-a*x)/(-np.expm1(-x)),
                       0., cut, epsabs=1e-13, epsrel=1e-13)[0]
    low_scale = c*((b*cut-1)*np.exp(b*cut)+1)/b**2
    low = commute(low_mass, low_scale, d, False)
    q = np.exp(-cut)
    D = d+q*q/(1-q)
    t = a/((1-a)*D)
    high = (1+t*D)*integrals(a, np.log(t), cut)[0]
    return (np.sqrt(low)+np.sqrt(minus)+np.sqrt(high))**2


def summary(a, j):
    d = 10.**(-j)
    u, actual, plus, minus, hit = witness(a, d)
    raw, rho = min((high_split(a, d, r), r) for r in (.55, .6, .65, .7, .75, .8))
    upper = min(1., raw)
    K = np.sin(np.pi*a)/(np.pi*a**a*(1-a)**(1-a))
    lead = K*d**a*(-np.log(d))
    assert hit <= upper*(1+1e-10) and hit >= plus*(1-1e-10)
    return dict(alpha=a, R_over_tau=1/np.tan(np.pi*a/2), decades=j,
                dark=d, log_t=u, achieved_dark=actual, overlap_plus=plus,
                overlap_minus=minus, witness=hit, upper=upper, uncapped=raw,
                split_ratio=rho, equivalent=lead, witness_ratio=hit/lead,
                upper_ratio=upper/lead)


def verify_integrals(rows):
    errors = []
    for row in rows:
        a, j, u = row["alpha"], row["decades"], row["log_t"]
        ref = reference(a, u)
        for order, span in [(8, 60), (16, 60), (48, 12), (48, 24), (48, 60)]:
            err = abs(integrals(a, u, order=order, span=span)/ref-1)
            errors.append(dict(alpha=a, decades=j, order=order, span=span,
                               rel_I1=err[0], rel_I2=err[1], rel_cross=err[2]))
            if (order, span) == (48, 60):
                assert np.max(err) < 1e-7
    # Independent closed-form enclosure from local_check.py at z=80.
    i, j, _ = reference(.5, np.log(6400.))
    assert .05722182 < i*i/j < .05722183 and .0000991532 < (i/j-1)/6400 < .0000991533
    save("local-accuracy", errors)
    print("Largest final relative quadrature error",
          max(max(e["rel_I1"], e["rel_I2"], e["rel_cross"]) for e in errors[4::5]))


def verify_modes():
    checks = []
    for a in ALPHAS:
        r = 1/np.tan(np.pi*a/2)
        total = const(a)*(polygamma(1, a)+polygamma(1, 1-a))
        assert abs(total-1) < 1e-12
        # Physical pulse transformed directly on an evenly spaced s grid.
        for length, count in [(15, 4096), (40, 80), (40, 240), (40, 4096)]:
            s = length*(2*(np.arange(count)+.5)/count-1)
            t = r*np.tanh(s/2)
            F = r/np.cosh(s/2)**2/(1+1j*t)**2
            for x in (.05, 1., 4., 12., 22.):
                k = x/(2*np.pi)
                fo = (length/np.pi)*np.mean(F*np.exp(1j*k*s))
                back = (length/np.pi)*np.mean(F*np.exp(-1j*k*s))
                n = 1/np.expm1(x)
                pos = abs(fo)**2/(x*(1+n))
                neg = abs(back)**2/(x*n)
                f = const(a)*x/(-np.expm1(-x))
                err = max(abs(pos-f*np.exp(-a*x)), abs(neg-f*np.exp(-(1-a)*x)))
                if (length, count) == (40, 4096):
                    assert err < 1e-8
                checks.append(dict(alpha=a, x=x, half_length=length, count=count,
                                   positive=pos, negative=neg, err=err))
    save("local-modes", checks)
    print("Largest final mode error", max(z["err"] for z in checks
                                          if z["half_length"] == 40 and z["count"] == 4096))


def verify_count(rows):
    # Explicit vectors in a pair of oscillator number bases. Vacuum and
    # one-particle states constructed with the inverse Bogoliubov map.
    checks = []
    for row in rows:
        if row["decades"] not in (2, 4, 12, 60):
            continue
        d = row["achieved_dark"]
        plus, minus = row["overlap_plus"], row["overlap_minus"]
        for size in (2, 4, 12):
            down = np.diag(np.sqrt(np.arange(1., size)), 1)
            vac = np.diag(np.sqrt(1-d)*np.sqrt(d)**np.arange(size))
            cp = (down.T@vac-np.sqrt(d)*vac@down.T)/np.sqrt(1-d)
            cm = (vac@down-np.sqrt(d)*down@vac)/np.sqrt(1-d)
            dark = np.sum(vac[1:]**2)
            active = np.sqrt(plus)*cp+np.sqrt(minus)*cm
            p = np.sum(active[1:]**2)+(1-plus-minus)*dark
            rel = abs(p/row["witness"]-1)
            if size == 12:
                assert max(rel, abs(dark/d-1)) < 1e-8
            checks.append(dict(alpha=row["alpha"], decades=row["decades"], size=size,
                               vacuum=dark, hit=p, rel_error=rel))
    save("local-count", checks)
    print("Largest final count relative error", max(z["rel_error"] for z in checks
                                                     if z["size"] == 12))


if __name__ == "__main__":
    trials = [summary(a, j) for a in ALPHAS for j in ORDERS]
    save("local-data", trials)
    verify_integrals(trials)
    verify_modes()
    verify_count(trials)
    for t in trials:
        if t["decades"] in (4, 12, 60):
            print(t["alpha"], t["decades"], t["witness"], t["upper"],
                  t["witness_ratio"], t["upper_ratio"])
    n = math.ceil(math.log(.025)/math.log1p(-(.0001-.00001)))
    print("Vacuum gates", n, "limit with systematic", -math.expm1(math.log(.025)/n)+.00001)
