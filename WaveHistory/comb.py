"""27W. Lossless delayed fields that agree on a finite frequency comb."""
from fractions import Fraction as Fr
from math import ceil, comb, log, sqrt
import numpy as np
from join import save


def example(k):
    numerators = np.array([[1, 1], [1, -1], [3, -1], [-1, 1]])
    corr = [int(np.sum(numerators[:4-i] * numerators[i:])) for i in range(4)]
    assert corr == [16, 0, 0, 0]
    assert (numerators.sum(0) == [4, 0]).all()
    assert (np.arange(4) @ numerators == [4, 0]).all()
    h = np.zeros((3*k+1, 2))
    h[::k] = numerators / 4.
    return h


def sample(h, theta, shift=0, order=0, scale=1):
    n = np.arange(len(h))-shift
    return np.exp(1j*np.outer(theta, n)) @ (h*(1j*n[:, None]/scale)**order)


def lag_error(h):
    return max(abs(np.vdot(h[:len(h)-j], h[j:])-(j == 0)) for j in range(len(h)))


def peel(h):
    # Remove the last delay unit by projecting onto the final coefficient.
    sections = []
    while len(h) > 1:
        u = h[-1] / np.linalg.norm(h[-1])
        p = np.outer(u, u.conj())
        sections.append(p)
        h = h[:-1] @ (np.eye(2)-p).T + h[1:] @ p.T
    return h[0], sections[::-1]


def propagate(v, sections, theta):
    # Compute fields and slopes from local forward propagation.
    a = np.tile(v, (len(theta), 1)).astype(complex)
    slope = np.zeros_like(a)
    z = np.exp(1j*theta)[:, None]
    impulse = v.reshape(1, 2)
    for p in sections:
        delayed = a @ p.T
        slope += (z-1)*(slope @ p.T) + 1j*z*delayed
        a += (z-1)*delayed
        tmp = np.zeros((len(impulse)+1, 2), dtype=impulse.dtype)
        tmp[:-1] += impulse @ (np.eye(2)-p).T
        tmp[1:] += impulse @ p.T
        impulse = tmp
    return a, slope, impulse


def poly_a(order):
    # Exact moment system. The q unknowns are positive minus negative weights.
    q = order//2
    b = [(-1)**j*comb(2*order, order+j) for j in range(order+1)]
    dif = [2*x for x in b]
    rows = []
    for s in range(1, q+1):
        r = 2*s-1
        rhs = -sum(j**r*dif[j] for j in range(q+1, order+1))
        rows.append([Fr(j**r) for j in range(1, q+1)]+[Fr(rhs)])
    for j in range(q):
        rows[j] = [t/rows[j][j] for t in rows[j]]
        for i in range(q):
            if i != j:
                rows[i] = [a-rows[i][j]*b1 for a, b1 in zip(rows[i], rows[j])]
    dif[1:q+1] = [row[-1] for row in rows]
    a = [Fr(b[abs(j)])+(1 if j > 0 else -1)*Fr(dif[abs(j)], 2) if j else Fr(b[0])
         for j in range(-q, order+1)]
    for r in range(order):
        assert sum(x*j**r for j, x in enumerate(a, -q)) == 0
    quotient = a[:]
    for _ in range(order):
        for j in range(1, len(quotient)):
            quotient[j] += quotient[j-1]
        assert quotient.pop() == 0
    return np.array(a, float), np.array(quotient, float)


def construct(k, order, reverse):
    q = order//2
    d = k * (order if reverse else q)
    a, b = poly_a(order)
    eps = 1./sum(abs(b))**2
    # Laurent coefficients of 2 epsilon - epsilon^2 |B|^2, in increasing order.
    c = -eps**2*np.convolve(b, b[::-1])
    c[q] += 2*eps
    roots = np.roots(c[::-1])
    inner = roots[abs(roots) < 1]
    assert len(inner) == q
    factor = np.atleast_1d(np.poly(inner))[::-1].real
    factor *= sqrt(c.sum())/abs(factor.sum())
    assert abs(factor[0]) > 0
    complement = np.convolve([(-1)**j*comb(order, j) for j in range(order+1)], factor)
    h = np.zeros(((q+order)*k+1, 2))
    h[::k, 0] = -eps*(a[::-1] if reverse else a)
    h[d, 0] += 1.
    h[::k, 1] = complement
    return d, h


def test_family():
    rows = []
    for k in (4, 1, 3, 7):
        grid = 2*np.pi*np.arange(k)/k
        for order in range(1, 7):
            for reverse in (False, True):
                d, h = construct(k, order, reverse)
                delta = h.copy()
                delta[d, 0] -= 1
                err = max(abs(sample(delta, grid, d, r, k)).max() for r in range(order))
                lag = lag_error(h)
                assert max(err, lag) < 1.e-8
                rows.append(dict(K=k, L=order, mirror=int(reverse), d=d, D=len(h)-1,
                                 zero_power=np.vdot(h[0], h[0]), max_moment_error=err, lag_error=lag))
    save("comb-family", rows)
    print("Family", len(rows), max(row["max_moment_error"] for row in rows),
          max(row["lag_error"] for row in rows))


def test_device():
    taps, points, sections = [], [], []
    for k in (4, 1, 3, 7):
        h = example(k)
        v, layers = peel(h)
        freq = np.arange(4*k)/4.
        theta = freq*2*np.pi/k
        a, slope, impulse = propagate(v, layers, theta)
        assert np.linalg.norm(impulse-h) < 1.e-8
        assert abs(np.linalg.norm(v)-1) < 1.e-8
        assert np.max(abs(sample(h, theta)-a)) < 1.e-8
        assert np.max(abs(sample(h, theta, order=1)-slope)) < 1.e-8
        assert np.max(abs(sample(h, theta[::4], k)-[1, 0])) < 1.e-8
        assert np.max(abs(sample(h, theta[::4], k, 1))) < 1.e-8
        assert np.max(abs(a[2::4]-[1, 0])) < 1.e-8
        assert np.max(abs(abs(a[1::4])**2-.5)) < 1.e-8
        for j, p in enumerate(layers, 1):
            sections.append(dict(K=k, layer=j, launch_x=v[0], launch_y=v[1],
                                 Pxx=p[0, 0], Pxy=p[0, 1], Pyy=p[1, 1]))
        for j, row in enumerate(h):
            taps.append(dict(K=k, slot=j, pure_power=int(j == k), x=row[0], y=row[1],
                             power=row@row, impulse_error=np.linalg.norm(impulse[j]-row)))
        bad = h.copy()
        bad[-1] = 0.
        bad /= np.linalg.norm(bad)
        assert lag_error(bad) > .01
        assert np.linalg.norm(sample(bad, [0])[0]-[1, 0]) > .1
        for label, guide in (("lossless", h), ("truncated", bad)):
            field = sample(guide, theta)
            rel = sample(guide, theta, k)
            deriv = sample(guide, theta, k, 1, k)
            for i, f in enumerate(freq):
                x, y = field[i]
                points.append(dict(K=k, device=label, tooth=f, x_real=x.real, x_imag=x.imag,
                                   y_real=y.real, y_imag=y.imag, power_x=abs(x)**2, power_y=abs(y)**2,
                                   field_error=np.linalg.norm(rel[i]-[1, 0]),
                                   slope_error=np.linalg.norm(deriv[i]), lag_error=lag_error(guide)))
    save("comb-taps", taps)
    save("comb-sections", sections)
    save("comb-scan", points)
    print("Cascade", max(row["impulse_error"] for row in taps))

def stress():
    rows = []
    for k in (4, 1, 3, 7):
        theta = 2*np.pi*np.arange(k)/k
        for size in (0., 1.e-6, .0001, .001, .01, .1, .4):
            for mode in ("small_rotations", "one_precursor", "matched_values"):
                if mode == "small_rotations":
                    layers = []
                    for j in range(3*k-1):
                        alpha = (0 if j < k else np.pi/2)+size*np.cos(3*j)
                        u = np.array([np.cos(alpha), np.sin(alpha)*np.exp(.7j*j)])
                        layers.append(np.outer(u, u.conj()))
                    _, _, h = propagate(np.array([1.+0j, 0j]), layers, theta)
                else:
                    h = np.zeros((k+1, 2))
                    if mode == "one_precursor":
                        h[0, 1], h[k, 0] = size, sqrt(1-size**2)
                    else:
                        # Orthogonal taps adding up to e at all comb points.
                        h[0] = [size**2, size*sqrt(1-size**2)]
                        h[k] = [1., 0.]-h[0]
                assert lag_error(h) < 1.e-10
                g = h.copy()
                g[k, 0] -= 1
                def rms(r):
                    return np.linalg.norm(sample(g, theta, k, r, k))/sqrt(k)
                x, y = rms(0), rms(1)
                energy = np.linalg.norm(g)**2
                reconstructed = x*x + 2*y*y + 2*np.vdot(sample(g, theta, k),
                                                        sample(g, theta, k, 2, k)).real/k
                cap = (sqrt(18)*x + sqrt(19*x*x+2*y*y))**2
                assert abs(energy-reconstructed) < 1.e-10 and energy <= cap+1.e-10
                rows.append(dict(K=k, mode=mode, size=size, D=len(h)-1,
                                 field_rms=x, slope_rms=y, early_power=np.linalg.norm(h[:k])**2,
                                 discrepancy=energy, identity_error=abs(energy-reconstructed), cap=cap))
    save("comb-stress", rows)
    print("Noise", len(rows), max(row["identity_error"] for row in rows),
          "cap .001", (sqrt(18)+sqrt(21))**2*1.e-6)


def count():
    rows = []
    k = 4
    for f in (0., .25, .5):
        for label, x, y in (("pure", 1., 0.), ("cascade", *sample(example(k), [2*np.pi*f/k], k)[0])):
            # Intensities in photon equivalents. Reference and test each contribute one.
            mup = (1+abs(x)**2)/2 + .95*x.real
            mum = (1+abs(x)**2)/2 - .95*x.real
            assert abs(mup+mum+abs(y)**2-2) < 1.e-12
            p, m, side = 1-.999*np.exp(-.8*np.array([mup, mum, abs(y)**2]))
            for i in range(2):
                for j in range(2):
                    for l in range(2):
                        prob = (p if i else 1-p)*(m if j else 1-m)*(side if l else 1-side)
                        rows.append(dict(tooth=f, guide=label, plus=i, minus=j, side=l,
                                         probability=prob, score=i-j, mu_plus=mup,
                                         mu_minus=mum, mu_side=abs(y)**2))
    def stats(f, label):
        cell = [r for r in rows if r["tooth"] == f and r["guide"] == label]
        assert abs(sum(r["probability"] for r in cell)-1) < 1.e-12
        return sum(r["score"]*r["probability"] for r in cell)
    assert abs(stats(0, "pure")-stats(0, "cascade")) < 1.e-12
    gap = stats(.5, "pure")-stats(.5, "cascade")
    n = ceil(4*(sqrt(log(100))+sqrt(log(20)))**2/(gap-.04)**2)
    save("comb-counts", rows)
    print("Prospective contrast", gap, "n", n, "reject above", .02+2*sqrt(log(100)/n))


if __name__ == "__main__":
    test_device()
    test_family()
    stress()
    count()
