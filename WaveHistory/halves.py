"""Compare ordered record times with conditional rescaling within part of a pulse."""
import math
import numpy as np
from scipy.stats import binom
from join import save

TOL = 1e-12
ALPHA = .01
BIAS = .001
N = 100_000
RNG = np.random.default_rng(270600)


def digit_sample(n, k, p):
    # Physical ordering is lexicographic. No numerical CDF or comparison in this sample.
    address = np.zeros(n, dtype=int)
    for _ in range(k):
        address = 2*address+(RNG.random(n)>=p)
    return address


def pair_sample(n, k):
    # Trigger only once both independent thresholds have been reached.
    return np.floor(2**k*RNG.random((n, 2)).max(axis=1)).astype(int)


def weights(k, p):
    # Independent enumerative check for each word of length k.
    ones = np.array([j.bit_count() for j in range(2**k)])
    return p**(k-ones)*(1-p)**ones


def cdf(w):
    return np.r_[0., np.cumsum(w)]


def checks(f):
    m = (len(f)-1)//2
    assert m%8 == 0
    p = f[m]
    early = f[:m+1]-p*f[::2]
    late = f[m:]-p-(1-p)*f[::2]
    extra = f[9*m//8]-f[3*m//2]**2
    return (p, abs(early).max(), abs(late).max(), extra)


def radius(n):
    return math.sqrt(math.log(6/ALPHA)/(2*n))+BIAS


def power(n, y, z):
    # Probability of rejection under the specified IID alternative at zero bias.
    # Of A events by 3/4, B events fall by 9/16, so B given A is binomial.
    a = np.arange(n+1)
    high = np.floor(n*((a/n)**2+3*radius(n)))
    low = np.ceil(n*((a/n)**2-3*radius(n)))-1
    return binom.pmf(a, n, y) @ (binom.sf(high, a, z/y)+binom.cdf(low, a, z/y))


def run():
    detail, tests, refinement = [], [], []
    for name, p in [('uniform', .5), ('biased', .4), ('pair', None)]:
        k = 4
        j = np.arange(17)
        w = np.diff((j/16)**2) if p is None else weights(k, p)
        a = pair_sample(N, k) if p is None else digit_sample(N, k, p)
        h = np.bincount(a, minlength=16)
        assert h.sum() == N
        f, obs = cdf(w), cdf(h/N)
        for i in range(16):
            detail.append(dict(model=name, bin=i+1, cut=(i+1)/16, chance=w[i],
                               count=h[i], exact=f[i+1], empirical=obs[i+1]))
        u, e, l, b = checks(f)
        if p is not None:
            assert max(e, l, abs(b-p*(1-p)**2*(1-2*p))) < TOL
        else:
            assert max(e, abs(b)) < TOL and l > .1
        for n in (1000, 10000, N):
            g = cdf(np.bincount(a[:n], minlength=16)/n)
            phat, eh, lh, bh = checks(g)
            tests.append(dict(model=name, n=n, max_error=abs(g-f).max(), p=u, estimate=phat,
                              left=e, left_obs=eh, right=l, right_obs=lh, defect=b, defect_obs=bh,
                              threshold=3*radius(n), reject_left=int(eh>3*radius(n)),
                              reject_right=int(lh>3*radius(n)), reject_extra=int(abs(bh)>3*radius(n))))
        if p == .4:
            size = math.ceil((math.sqrt(math.log(6/ALPHA))+math.sqrt(math.log(2/.05)))**2 /
                             (2*(abs(b)/3-2*BIAS)**2))
            print('Power at zero bias', power(N, f[12], f[9]), 'sufficient for 95% with bias',size)
            save('halves-power', [dict(n=n, threshold=3*radius(n), nominal_power=power(n,f[12],f[9]),
                                     bias=BIAS, sufficient_n=size) for n in (N, size)])
        for k in (4, 6, 8, 10, 12):
            x = np.linspace(0, 1, 2**k+1)
            g = x**2 if p is None else cdf(weights(k, p))
            v, early, late, b = checks(g)
            err = abs(g-x).max()
            r = max(v, 1-v)
            bound = (max(early, late)+abs(v-.5))*(1-r**k)/(1-r)
            assert err <= bound+TOL
            refinement.append(dict(model=name, depth=k, grid_distance=err,
                                   left=early, right=late, defect=b, mesh_bound=bound,
                                   continuum_bound=bound+2.**(-k)))
    save('halves-bins', detail)
    save('halves-tests', tests)
    save('halves-mesh', refinement)
    # The following is a diagnostic, excluded from the three formal decisions.
    cuts = np.r_[0, np.sort(RNG.choice(np.arange(1,256), 13, replace=False)), 256]
    a = digit_sample(N, 8, .61)
    m = np.histogram(a, bins=cuts)[0]
    f = cdf(weights(8,.61))[cuts]
    assert m.sum() == N and abs(f[-1]-1)<TOL
    save('halves-unequal', [dict(first=i+1, last=j, expected=t, count=h, observed=h/N)
                             for i,j,t,h in zip(cuts[:-1],cuts[1:],np.diff(f),m)])
    print('Unequal maximum cumulative discrepancy', abs(cdf(m/N)-f).max())


if __name__ == '__main__':
    run()
