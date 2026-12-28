"""Three-mode winner rule, adversarial comparison and independent launch records."""
import itertools

import numpy as np
from scipy.stats import binom

from common import save

ETA, DARK = .96, .000002
EPS = .001
H = (.05, .10, .15, .20, .08)
BITS = list(itertools.product((0, 1), repeat=3))
ONE = BITS.index((1, 0, 0))


def test(h):
    g = np.sqrt(1-h*h)
    return np.array([[h, g, 0], [g, -h, 0], [0, 0, 1]])


def probes():
    a, b, c = np.eye(3)
    for j, k in itertools.product(range(4), range(16)):
        z = (1j**j)*c
        y = (3*b+z)/np.sqrt(10)
        w = np.exp(1j*k*np.pi/16)*(-b+3*z)/np.sqrt(10)
        yield np.array([y, (a+w)/np.sqrt(2), (a-w)/np.sqrt(2)])


BASES = np.array([test(.1), *probes()])
assert np.max(np.abs(BASES @ BASES.conj().transpose(0, 2, 1)-np.eye(3))) < 1e-12


def lead(p):
    return p[..., 0]-p[..., 1:].max(axis=-1)


def random_fields(rng, n):
    v = rng.normal(size=(n, 3))+1j*rng.normal(size=(n, 3))
    return v/np.linalg.norm(v, axis=1)[:, None]


def grid(n):
    # Inverse coordinates |C|^2, conditional B share and two phases. Include poles.
    z, r, a, b = np.meshgrid(*([np.linspace(0, 1, n+1)]*2),
                             *([np.arange(n)*2*np.pi/n]*2), indexing="ij")
    return np.column_stack([np.sqrt((1-z)*(1-r)).ravel(),
                            (np.sqrt((1-z)*r)*np.exp(1j*a)).ravel(),
                            (np.sqrt(z)*np.exp(1j*b)).ravel()])


def challenges(rng):
    records = []
    for method, n in (("mesh", 9), ("mesh", 18), ("iid", 20000), ("iid", 160000)):
        fields = grid(n) if method == "mesh" else random_fields(rng, n)
        best = np.full(len(fields), -1.)
        for u in BASES[1:]:
            best = np.maximum(best, lead(abs(fields @ u.T)**2))
        for h in H:
            possible = lead(abs(fields @ test(h).T)**2) >= -2*EPS
            v = best[possible]
            records.append(dict(method=method, resolution=n, fields=len(fields), h=h,
                                test_possible=len(v), min_best_lead=v.min(),
                                missed_certificate=(v <= 2*EPS).sum(),
                                strict_misses=(v < 0).sum()))
            if h <= .1:
                assert v.min() > 2*EPS
    save("third-challenge", records)
    # Direct two-real-component construction. No choice of quadrature by the solver.
    records = []
    for h in H:
        y = .5-h*np.sqrt(1-h*h)+.0001
        v = np.sqrt([1-y, y, 0.])
        a = lead(abs(test(h) @ v)**2)
        b = lead(abs(BASES[1:] @ v)**2)
        records.append(dict(h=h, B_power=y, test_lead=a, best_probe_lead=b.max(),
                            forced_probes=(b > 0).sum()))
        assert a > 0 and ((b.max() < 0) == (h >= .15))
    save("third-edge", records)


def moments(rng):
    rows = []
    for n in (8192, 262144):
        for method in ("complex_gaussian", "two_cuts"):
            if method == "complex_gaussian":
                # Distribution of the intensities in a fixed basis for a Haar ray.
                power = abs(random_fields(rng, n))**2
            else:
                cuts = np.sort(rng.uniform(size=(n, 2)), axis=1)
                power = np.diff(cuts, axis=1, prepend=0., append=1.)
            y = power.max(axis=1)
            tol = np.sqrt(np.log(2*4/.01)/(2*n))*(2/3)
            rows.append(dict(method=method, trials=n, max_mean=y.mean(), mean_cost=1-y.mean(),
                             analytic_max=11/18, simultaneous99_radius=tol))
            assert abs(y.mean()-11/18) < tol
    save("third-haar", rows)


def three_bits(assign, n):
    # Sum over all photon paths, losses and dark bits independently of the sole-hit formula.
    p = np.zeros(8)
    single = np.r_[ETA*assign, 1-ETA]
    for paths in itertools.product(range(4), repeat=n):
        weight = np.prod(single[list(paths)])
        for dark in BITS:
            record = tuple(int((i in paths) or dark[i]) for i in range(3))
            p[BITS.index(record)] += weight*DARK**sum(dark)*(1-DARK)**(3-sum(dark))
    exact = (1-DARK)**2*((1-ETA+ETA*assign[0])**n-(1-DARK)*(1-ETA)**n)
    assert abs(p.sum()-1) < 1e-12 and abs(p[ONE]-exact) < 1e-12
    return p


def records():
    rng = np.random.default_rng(3207001)
    pure = abs(BASES[:, :, 0])**2
    assert np.max(abs(pure[0]-[.01, .99, 0])) < 1e-12
    assert np.max(abs(pure[1:]-[0., .5, .5])) < 1e-12
    v = np.sqrt([.5993, .4007, 0])
    power = abs(BASES @ v)**2
    mixed = np.real(np.diagonal(BASES @ (np.eye(3)/3) @ BASES.conj().transpose(0, 2, 1),
                                axis1=1, axis2=2))
    assert np.max(abs(mixed-1/3)) < 1e-12
    save("third-data", [dict(route=i, j=(i-1)//16 if i else "", k=(i-1)%16 if i else "",
                             ideal_1=p[0], ideal_2=p[1], ideal_3=p[2],
                             edge_1=q[0], edge_2=q[1], edge_3=q[2], edge_lead=lead(q),
                             mixed_1=m[0], mixed_2=m[1], mixed_3=m[2])
                        for i, (p, q, m) in enumerate(zip(pure, power, mixed))])
    models = [("one_A", pure, (0, 1, 0)), ("vacuum", pure, (1, 0, 0)),
              ("one_pct_pair", pure, (0, .99, .01)), ("one_pct_vac", pure, (.01, .99, 0)),
              ("pure_edge", np.eye(3)[np.argmax(power, axis=1)], (0, 1, 0)),
              ("mixed_program", pure, (0, 1, 0))]
    cells, totals = [], []
    nt, nq = 32768, 524288
    tail = .01/(2*len(models)*65*8)
    for name, assign, weights in models:
        sizes = np.r_[nt, rng.multinomial(nq, np.ones(64)/64)]
        dist = np.array([sum(w*three_bits(v, n) for n, w in enumerate(weights) if w)
                         for v in assign])
        counts = np.array([rng.multinomial(n, p) for n, p in zip(sizes, dist)])
        lo = binom.ppf(tail, sizes[:, None], dist)
        hi = binom.isf(tail, sizes[:, None], dist)
        assert np.all(counts >= lo) and np.all(counts <= hi)
        for j in range(65):
            for k, bits in enumerate(BITS):
                cells.append(dict(model=name, route=j, bits="".join(map(str, bits)),
                                  launches=sizes[j], probability=dist[j, k],
                                  count=counts[j, k], simultaneous_low=int(lo[j, k]),
                                  simultaneous_high=int(hi[j, k])))
        t, q = counts[0, ONE], counts[1:, ONE].sum()
        totals.append(dict(model=name, test_p=dist[0, ONE], probe_p=dist[1:, ONE].mean(),
                           test_sole=t, probe_sole=q, rejects=int(t >= 225 and q <= 12),
                           misses=counts[:, 0].sum(), multiple=counts[:, [3, 5, 6, 7]].sum()))
    save("third-counts", cells)
    save("third-test", totals)
    low = .95*(.0048-.0005)/64
    a = binom.sf(224, nt, .0048)
    b = binom.cdf(12, nq, low)
    miss = binom.cdf(224, nt, .009)+binom.sf(12, nq, .00001)
    assert max(a, b) < .01 and miss < .05
    save("third-size", [dict(probe_floor=low, low_test_size=a, high_test_size=b,
                             size_bound=max(a, b), miss_bound=miss)])


if __name__ == "__main__":
    rng = np.random.default_rng(3207000)
    challenges(rng)
    moments(rng)
    records()
