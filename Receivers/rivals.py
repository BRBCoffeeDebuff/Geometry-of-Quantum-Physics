"""Weak marked path and two randomized rivals. No winner is an input to the optics."""
import numpy as np
from scipy.integrate import quad
from scipy.stats import binom
from common import save
from mixed import matrix
from third import BITS, ONE, three_bits

H, Q, K, EPS = .04, .01, .35, .001


def threshold(k, h, eps):
    g = np.sqrt(1-h*h)
    return (g*g*k-h*h-(4*eps+h*(1-2*k))/3)/(2*h*g)


def binary(k, q, eps):
    return ((1-2*q)*(2-k)+2*eps)/(4*np.sqrt(q*(1-q)))


def frame(n, rng):
    # Random complex unit ray and the perpendicular row with a fresh uniform phase.
    z = rng.standard_normal((n, 2))+1j*rng.standard_normal((n, 2))
    z /= np.linalg.norm(z, axis=1)[:, None]
    other = np.exp(2j*np.pi*rng.uniform(size=(n, 1)))*z[:, ::-1].conj()*[-1, 1]
    return np.stack([z, other], axis=1)


def settings(h, v, mix=None):
    u = np.zeros((len(v), 3, 3), complex)
    u[:, 0, 0], u[:, 1, 0] = h, np.sqrt(1-h*h)
    u[:, 0, 1:] = u[:, 1, 0, None]*v[:, 0]
    u[:, 1, 1:] = -h*v[:, 0]
    u[:, 2, 1:] = v[:, 1]
    if mix is not None:
        u[:, 1:] = mix @ u[:, 1:]
    assert np.max(abs(u @ u.conj().transpose(0, 2, 1)-np.eye(3))) < 1e-11
    return u


def scores(u, mat):
    g, a = matrix(mat, .87)
    weight, mode = np.linalg.eigh(g)
    assert min(weight) > 0
    # Independent unresolved intensity sum through the full interferometer.
    phys = abs(u @ mode)**2 @ weight
    v = (phys-1/3)/a
    expected = (u @ mat @ u.conj().transpose(0, 2, 1)).diagonal(axis1=1, axis2=2).real
    assert np.max(abs(v-expected)) < 1e-9
    return v


def mat(k, b, c):
    return np.array([[1, np.conj(b), np.conj(c)], [b, -k, 0], [c, 0, k-1]], complex)


def fields(rng):
    rows = []
    cases = [("zero_edge", 0., 0., 0.), ("weak", .35, 1., 0.),
             ("equal", .5, 13., 0.), ("large", .35, 40., 0.),
             ("unequal", .35, 7., 3.), ("small_deficit", .1, 3., 6.),
             ("held_complex", .35, 5+4j, -10+6j)]
    for n in (8192, 131072):
        v = frame(n, rng)
        plain = settings(H, v)
        u = settings(H, v, frame(n, rng))
        binary_u = settings(np.sqrt(Q), v)
        rad = np.sqrt(np.log(2*2*len(cases)*4/.01)/(2*n))
        for name, k, b, c in cases:
            a = mat(k, b, c)
            pu = scores(u, a)
            pb = scores(binary_u, a)
            # Average over the two rivals by diagonalizing the residual block.
            proj = plain @ a @ plain.conj().transpose(0, 2, 1)
            m = np.real(proj[:, 0, 0])
            ev = np.linalg.eigvalsh(proj[:, 1:, 1:])
            gap = ev[:, 1]-ev[:, 0]
            assert min(gap) > 1e-12
            assert np.max(abs(pu[:, 0]-m)) < 1e-9
            target = np.mean(pu[:, 0] >= pu[:, 1:].max(axis=1)-2*EPS)
            mean = np.clip((3*m+4*EPS)/gap, 0, 1).mean()
            actual = np.mean(pu[:, 0] > pu[:, 1:].max(axis=1))
            ideal = np.clip(3*m/gap, 0, 1).mean()
            forced = np.mean(pb[:, 0] > pb[:, 1:].max(axis=1)+2*EPS)
            r = np.hypot(abs(b), abs(c))
            minb = cap(binary(K, Q, EPS)/r) if r else 0.
            if k >= K:
                assert target <= 3*H*forced+(1+3*H)*rad
                assert forced+rad >= minb
            # Conditional on first directions, each rival split is independent.
            assert max(abs(actual-ideal), abs(mean-target)) < rad
            rows.append(dict(case=name, n=n, k=k, link=r, target_raw=actual, rival_integral=ideal,
                             target_allowed=target, integral_allowed=mean,
                             binary_forced=forced, binary_cap_floor=minb if k >= K else "",
                             radius99=rad))
    save("rivals-data", rows)


def cap(x):
    if x >= 1:
        return 0.
    return (np.arccos(x)-x*np.sqrt(1-x*x))/np.pi


def quadrature():
    rows = []
    for u in (0., .05, .25, .5, .7, .9, .99, .9999):
        mass = quad(lambda t: 2/np.pi*np.sqrt(1-t*t), u, 1, epsabs=1e-13)[0]
        joint = quad(lambda t: t-u, u, 1, epsabs=1e-13)[0]
        assert abs(mass-cap(u)) < 1e-10 and mass+1e-12 >= joint
        rows.append(dict(cut=u, cap_integral=mass, cap_formula=cap(u),
                         joint_bound=joint, ratio=joint/mass))
    save("rivals-cap", rows)
    # Diagonal rank-deficit example. Resolve the tiny active interval directly.
    rows = []
    for h in (.01, .04, .08, .16, .25):
        g2 = 1-h*h
        def primitive(m):
            gap = np.sqrt((2+m)**2-8*h*h)
            return 3/g2*(gap-2*np.log(2+m+gap))
        def by_eigenvalues(x):
            v = np.array([[[np.sqrt(1-x), np.sqrt(x)], [-np.sqrt(x), np.sqrt(1-x)]]])
            u = settings(h, v)[0]
            a = u @ np.diag([1, 0, -1]) @ u.conj().T
            gap = np.diff(np.linalg.eigvalsh(a[1:, 1:]))[0]
            return np.clip(3*a[0, 0].real/gap, 0., 1.)
        exact = primitive(h*h)-primitive(0.)
        avg = quad(by_eigenvalues, 0., h*h/g2, epsabs=1e-14)[0]
        assert abs(avg-exact) < 1e-12 and avg > 0
        rows.append(dict(h=h, direct=avg, primitive=exact, scaled=avg/h**4, binary_win=0))
    save("rivals-edge", rows)


def limits():
    assert threshold(K, H, EPS) > binary(K, Q, EPS)
    rows = []
    for k in (.5, .4, .35, .3, .2, .1, .05, .02, .01):
        h = k*k/4
        # Invert the exact two-arm energy contrast at the ideal threshold.
        cut = threshold(k, h, 0)
        v = (2-k)/(2*cut)
        q = v*v/(2*np.sqrt(1+v*v)*(np.sqrt(1+v*v)+1))
        assert abs(binary(k, q, 0)/cut-1) < 1e-10
        rows.append(dict(deficit=k, h=h, target=h*h, binary=q, predicted_max=3*h*q,
                         exceptional_fraction=h*h-3*h*q))
        assert rows[-1]["exceptional_fraction"] > 0
    save("rivals-scale", rows)


def statistics():
    rng = np.random.default_rng(3209001)
    nt, nb = 4194304, 1048576
    floor = (.00135-.000020)*.95/(3*H)
    a, b = binom.sf(5976, nt, .00135), binom.cdf(10695, nb, floor)
    miss = binom.cdf(5976, nt, .00150)+binom.sf(10695, nb, .0098)
    assert max(a, b) < .01 and miss < .05
    save("rivals-size", [dict(target_cut=threshold(K, H, EPS), binary_cut=binary(K, Q, EPS),
                              floor=floor, small_target=a, large_target=b, miss=miss)])
    cases = [("one", (0, 1, 0)), ("vacuum", (1, 0, 0)), ("pair", (0, .99, .01)),
             ("empty", (.01, .99, 0))]
    # Average a random Haar rival pair analytically by two-point Gauss quadrature.
    # For up to two photons each three-bit probability is quadratic in the split.
    rows, tests = [], []
    tail = .01/(2*len(cases)*16)
    for name, weights in cases:
        ns, ps = [], []
        for label, n in (("target", nt), ("binary", nb)):
            law = np.zeros(8)
            for x in (.5-1/np.sqrt(12), .5+1/np.sqrt(12)):
                p = np.array([H**2, (1-H**2)*x, (1-H**2)*(1-x)]) if label == "target" else np.array([Q, 1-Q, 0.])
                law += sum(w*three_bits(p, j) for j, w in enumerate(weights) if w)/2
            data = rng.multinomial(n, law)
            assert np.all(data >= binom.ppf(tail, n, law)) and np.all(data <= binom.isf(tail, n, law))
            ns.append(data[ONE])
            ps.append(law[ONE])
            for j, bits in enumerate(BITS):
                rows.append(dict(case=name, group=label, bits="".join(map(str, bits)),
                                 trials=n, probability=law[j], count=data[j]))
        tests.append(dict(case=name, target=ps[0], binary=ps[1], target_hits=ns[0], binary_hits=ns[1],
                          reject=int(ns[0] >= 5977 and ns[1] <= 10695)))
    save("rivals-counts", rows)
    save("rivals-test", tests)


if __name__ == "__main__":
    fields(np.random.default_rng(3209000))
    quadrature()
    limits()
    statistics()
