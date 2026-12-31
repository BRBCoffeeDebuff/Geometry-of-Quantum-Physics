"""Direct winner versus an optically divided matched return. All decisions use pad powers."""
import itertools
import numpy as np
from scipy.optimize import differential_evolution
from scipy.stats import binom
from common import save
from third import DARK, ETA

P, K, ERR, N = .08, 4, .01, 65536


def sorter(p):
    a, b = np.sqrt(p/2), np.sqrt(1-p)
    c, d = (b+1)/2, (b-1)/2
    s = np.array([[a, a, b], [c, d, -a], [d, c, -a]])
    assert np.max(abs(s @ s.T-np.eye(3))) < 1e-12
    return s


def reference_basis(p):
    x, y = np.sqrt(p), np.sqrt(1-p)
    return np.array([[x/np.sqrt(2), x/np.sqrt(2), y],
                     [y/np.sqrt(2), y/np.sqrt(2), -x],
                     [1/np.sqrt(2), -1/np.sqrt(2), 0.]])


def optics(p, k, optimal=True, omitted=False):
    # Inputs are three paths then ancillary ports. The last two outputs are the residuals.
    pre = np.eye(k+2, dtype=complex)
    pre[:3, :3] = sorter(p) if optimal else reference_basis(p)
    if omitted:
        return pre
    fan = np.fft.fft(np.eye(k), norm="ortho")
    split = np.eye(k+2, dtype=complex)
    split[:k, :k] = fan
    out = split @ pre[[0, *range(3, k+2), 1, 2]]
    assert np.max(abs(out @ out.conj().T-np.eye(k+2))) < 1e-11
    return out


def p_limit(k):
    r = (np.sqrt(k)-1)/(np.sqrt(k)+2)
    return 2*r*r/(1+2*r*r)


def challenge(u, p):
    # Magnitudes of the two residual coefficients for each direct difference.
    z = reference_basis(p)[1:]
    w = (z[:, :2]-z[:, 2, None]).T
    t, ph = u
    c, s = np.cos(t), np.sin(t)
    x = w[:, 0, None]
    y = w[:, 1, None]*np.exp(1j*ph)
    return (abs(c*x+s*y)+abs(-s*x+c*y)).max(axis=0)


def geometry(rng):
    limits, optimization, mesh = [], [], []
    for k in (1, 2, 3, 4, 8, 5):
        p = p_limit(k)
        a, b = np.sqrt(p/2), np.sqrt(1-p)
        z = sorter(p).T @ np.array([1, 1/np.sqrt(k), 1/np.sqrt(k)])
        power = abs(optics(p, k)[:, :3] @ z)**2
        assert np.ptp(z) < 1e-10 and np.ptp(power) < 1e-10
        limits.append(dict(k=k, auxiliary=k-1, threshold_p=p, a=a, b=b,
                           direct_spread=np.ptp(z), return_spread=np.ptp(power)))
    for p in (.01, .08, .18, .27, 5/8):
        a, b = np.sqrt(p/2), np.sqrt(1-p)
        sol = differential_evolution(lambda t: float(challenge(t, p)[0]),
                                     [(0, np.pi/2), (0, 2*np.pi)], rng=rng, tol=1e-11,
                                     popsize=18, maxiter=600)
        assert abs(sol.fun-(b+2*a)) < 1e-6
        optimization.append(dict(p=p, predicted=b+2*a, optimized=sol.fun,
                                 mixer=sol.x[0], phase=sol.x[1], ordinary=(1+b+2*a)/np.sqrt(2)))
        for n in (20, 80, 320):
            t, ph = np.meshgrid((np.arange(n)+.37)*np.pi/(2*n), (np.arange(n)+.22)*2*np.pi/n)
            best = challenge((t.ravel(), ph.ravel()), p).min()
            assert best >= b+2*a-1e-10
            mesh.append(dict(p=p, n=n, best=best, excess=best-(b+2*a)))
    save("fan-data", limits)
    save("fan-optimal", optimization)
    save("fan-mesh", mesh)


def adversary(p, k, optimal):
    # Set one blue amplitude equal to orange by aligning both independent residuals.
    basis = optics(p, k, optimal, omitted=True)[:3, :3].real
    w = basis[1:, 0]-basis[1:, 2]
    q = (basis[0, 2]-basis[0, 0])/abs(w).sum()
    z = basis.T @ np.r_[1., q*np.sign(w)]
    z /= np.linalg.norm(z)
    direct = abs(z)**2
    returned = abs(optics(p, k, optimal)[:, :3] @ z)**2
    assert abs(direct[0]-direct[2]) < 1e-11
    return q, direct[0], returned[:k].max()-returned[k:].max()


def stress(rng):
    witnesses = []
    for k in (1, 2, 3, 4, 8, 5):
        for p in (P, .01, .18):
            for opt in (True, False):
                ratio, power, lead = adversary(p, k, opt)
                witnesses.append(dict(k=k, p=p, optimized=int(opt), ratio=ratio,
                                      blue_equal_orange=power, matched_lead=lead))
                if opt:
                    assert (lead < 0) == (p < p_limit(k))
    save("fan-adversary", witnesses)
    rows = []
    for k, p, rank in ((2, .01, 1), (4, P, 1), (4, P, 3), (5, P, 2)):
        u = optics(p, k)[:, :3]
        for n in (8192, 65536):
            z = rng.normal(size=(n, 3, rank))+1j*rng.normal(size=(n, 3, rank))
            z /= np.linalg.norm(z, axis=(1, 2))[:, None, None]
            v = np.linalg.norm(z, axis=2)
            d = np.linalg.norm(u @ z, axis=2)
            g = z @ z.conj().transpose(0, 2, 1)
            other = (u @ g @ u.conj().T).diagonal(axis1=1, axis2=2).real
            error = np.max(abs(other-d**2))
            assert error < 1e-10
            blue = v[:, :2].max(axis=1)-v[:, 2]
            matched = d[:, :k].max(axis=1)-d[:, k:].max(axis=1)
            worst = np.maximum(-blue, -matched)
            assert worst.min() > (2*ERR if k == K else 0)
            rows.append(dict(k=k, p=p, rank=rank, n=n, max_error=error, smallest_loss=worst.min(),
                             joint=int(np.sum(worst <= 0)), joint_at_error=int(np.sum(worst <= 2*ERR))))
    save("fan-waves", rows)


def leak_control():
    # Each waveform is normalized as a whole. No impulse is inserted after the selection.
    rows = []
    for j in range(K):
        d = np.fft.ifft(np.eye(K)[j], norm="ortho")
        aux = .1*d[1:]/np.linalg.norm(d[1:])
        z = np.r_[sorter(P).T @ [1., .572, .568], aux]
        x = z/np.linalg.norm(z)
        y = optics(P, K) @ x
        direct = abs(x)**2
        inverse = abs(y)**2
        assert direct.argmax() == 0 and inverse.argmax() == j
        rows.append(dict(chosen=j, fraction=abs(x[3:] @ x[3:].conj())/sum(abs(x[:3])**2),
                         first=direct[0], second=direct[1], orange=direct[2],
                         matched=inverse[j], best_residual=max(inverse[K:])))
    save("fan-leak", rows)


def allocation(prob, n):
    # Detector saturation acts after separate photon paths and dark contributions.
    m = len(prob)
    law = np.zeros(2**m)
    single = np.r_[ETA*prob, 1-ETA]
    dark = np.array([DARK**k.bit_count()*(1-DARK)**(m-k.bit_count()) for k in range(2**m)])
    for paths in itertools.product(range(m+1), repeat=n):
        flag = sum(1 << j for j in set(paths) if j < m)
        np.add.at(law, np.arange(2**m) | flag, dark*np.prod(single[list(paths)]))
    assert abs(law.sum()-1) < 1e-11
    return law


def test():
    rng = np.random.default_rng(3213001)
    m = K+2
    v = np.r_[sorter(P)[0], np.zeros(K-1)]
    y = optics(P, K) @ v
    assert abs(abs(y[:K])**2-1/K).max() < 1e-12
    one = (abs(v)**2, abs(y)**2)
    models = [(name, one, weights) for name, weights in
              (("one", (0, 1, 0)), ("pair", (0, .99, .01)), ("empty_pct", (.01, .99, 0)),
               ("vacuum", (1, 0, 0)))]
    models += [("matched_only", (np.eye(m)[2], np.eye(m)[0]), (0, 1, 0)),
               ("both_by_leak", (np.eye(m)[0], np.eye(m)[1]), (0, 1, 0)),
               ("advance_choice", (np.eye(m)[0], np.eye(m)[0]), (0, 1, 0))]
    rows, tests = [], []
    tail = .01/(2*len(models)*2*2**m)
    for name, probs, weights in models:
        sizes = rng.multinomial(N, [.5, .5])
        rates, hits = [], []
        for label, t, pad, prob in zip(("direct", "inverse"), sizes, (2, K), probs):
            law = sum(w*allocation(prob, n) for n, w in enumerate(weights) if w)
            data = rng.multinomial(t, law)
            assert np.all(data >= binom.ppf(tail, t, law)) and np.all(data <= binom.isf(tail, t, law))
            flags = [1 << j for j in range(pad)]
            rates.append(sum(law[flags]))
            hits.append(sum(data[flags]))
            for j, count in enumerate(data):
                rows.append(dict(model=name, choice=label, bits=format(j, "06b")[::-1], trials=t,
                                 probability=law[j], count=count))
        tests.append(dict(model=name, prior_direct=rates[0], prior_inverse=rates[1],
                          mean=np.mean(rates), direct=hits[0], inverse=hits[1],
                          rate=sum(hits)/N, rejects=int(sum(hits)/N > .511)))
    save("fan-counts", rows)
    save("fan-test", tests)
    cut = int(.511*N)
    size, miss = binom.sf(cut, N, .505), binom.cdf(cut, N, .517)
    assert size < .01 and miss < .05
    save("fan-size", [dict(n=N, reject_from=cut+1, size=size, miss=miss)])


if __name__ == "__main__":
    rng = np.random.default_rng(3213000)
    geometry(rng)
    stress(rng)
    leak_control()
    test()
