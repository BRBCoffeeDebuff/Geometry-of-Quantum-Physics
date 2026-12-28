"""Brightest port with unresolved modes. Propagate optical matrices without winner data."""
import numpy as np
from scipy.stats import binom
from common import save
from third import BASES, ETA, DARK, ONE, BITS, three_bits

P, Q = .04, .086
E = .001
C = 2*np.arctan(3*np.sqrt(P))/np.pi
SC = C/.95
I = np.eye(3)
ROOT = np.sqrt(P*(1-P))
NEED = (1-3*P-4*E)/(3*ROOT)
FORCE = (1-2*Q+2*E)/(2*np.sqrt(Q*(1-Q)))
assert NEED > FORCE > 0


def signal(d, e=0):
    return np.array([[1, np.conj(d), np.conj(e)], [d, 0, 0], [e, 0, 0]], complex)


def matrix(h, fraction):
    d = h-np.trace(h)*I/3
    a = -fraction/(3*np.linalg.eigvalsh(d)[0])
    return I/3+a*d, a


def rotate(n, group):
    t = np.arange(n)*2*np.pi/n
    b = np.array([np.zeros(n), np.cos(t), np.sin(t)]).T
    c = np.array([np.zeros(n), -np.sin(t), np.cos(t)]).T
    p = P if group == 3 else Q
    y = np.sqrt(p)*I[0]+np.sqrt(1-p)*b
    w = np.sqrt(1-p)*I[0]-np.sqrt(p)*b
    if group == 3:
        return np.stack([y, (w+c)/np.sqrt(2), (w-c)/np.sqrt(2)], axis=1)
    return np.stack([y, w, c], axis=1)


def readings(u, g):
    v = (u @ g @ u.conj().transpose(0, 2, 1)).diagonal(axis1=1, axis2=2).real
    weights, modes = np.linalg.eigh(g)
    assert weights.min() >= -1e-12 and abs(weights.sum()-1) < 1e-12
    components = abs(u @ modes)**2 @ np.maximum(0., weights)
    err = np.max(abs(v-components))
    assert err < 1e-10 and np.max(abs(v.sum(axis=1)-1)) < 1e-10
    return v, err


def four():
    for d, w in ((5+.1j, .01), (1+.1j, .49)):
        for sign in (1, -1):
            yield signal(sign*d), w


def historical():
    data, audit = [], []
    target = abs(BASES[:, :, 0])**2
    for fraction in (1., .5, 1e-5):
        response = np.zeros_like(target)
        for i, (h, w) in enumerate(four()):
            g, a = matrix(h, fraction)
            v, err = readings(BASES, g)
            order = np.sort(v, axis=1)
            lead = order[:, -1]-order[:, -2]
            assert lead.min() > 1e-11
            response += w*I[v.argmax(axis=1)]
            audit.append(dict(fraction=fraction, field=i, weight=w, a=a,
                              least_eigenvalue=np.linalg.eigvalsh(g)[0],
                              min_lead=lead.min(), decomposition_error=err))
        assert np.max(abs(response-target)) < 1e-12
        for i, (u, v) in enumerate(zip(response, target)):
            data.append(dict(fraction=fraction, setting=i, actual1=u[0], actual2=u[1],
                             actual3=u[2], target1=v[0], target2=v[1], target3=v[2]))
    save("mixed-data", data)
    save("mixed-states", audit)


def arc(r, group, eps=0):
    if r == 0:
        return 0.
    if group == 2:
        x = (1-2*Q+2*eps)/(2*np.sqrt(Q*(1-Q)))
        return np.arccos(min(1., x/r))/np.pi
    x = (1-3*P-4*eps)/(3*ROOT)
    delta = np.arctan(1/(3*np.sqrt(P)))
    return max(0., (np.arccos(min(1., np.cos(delta)*x/r))-delta)/np.pi)


def challenged(rng):
    rows = []
    u = np.eye(3, dtype=complex)
    u[1:, 1:] = np.linalg.qr(rng.normal(size=(2, 2))+1j*rng.normal(size=(2, 2)))[0]
    for n in (256, 4096):
        mats = {i: rotate(n, i) for i in (2, 3)}
        for radius in [0, .1, 1., 1.46, 1.485, NEED, 1.5, 1.6, 2., 3., 4., 8., 16., 100.]:
            angle, v1, v2 = rng.normal(size=3)
            h = signal(radius/2*np.cos(angle)+1j*v1, radius/2*np.sin(angle)+1j*v2)
            g, a = matrix(h, .72)
            for group, basis in mats.items():
                p, error = readings(basis, g)
                hold, _ = readings(basis @ u.conj().T, u @ g @ u.conj().T)
                assert np.max(abs(hold-p)) < 1e-11
                gap = (p[:, 0]-p[:, 1:].max(axis=1))/a
                raw = (gap > 0).mean()
                adversary = (gap >= -2*E).mean() if group == 3 else (gap > 2*E).mean()
                ideal, adverse = arc(radius, group), arc(radius, group, E)
                assert max(abs(ideal-raw), abs(adverse-adversary)) <= 2/n
                assert arc(radius, 3, E) <= C*arc(radius, 2, E)+1e-12
                rows.append(dict(n=n, radius=radius, arm=group, arc=ideal, fraction=raw,
                                 error_arc=adverse, error_fraction=adversary,
                                 component_error=error, complex_holdout=np.max(abs(hold-p))))
    save("mixed-arcs", rows)
    save("mixed-curve", [dict(radius=r, narrow=arc(r, 3, E), wide=arc(r, 2, E),
                              ceiling=C*arc(r, 2, E)) for r in np.geomspace(1., 100., 180)])


def alternatives():
    return {
        "four": list(four()),
        "large": [(signal(20+.2j), 1.)],
        "unequal": [(np.array([[1., .2, 0], [.2, .98, 0], [0, 0, -1.98]]), 1.)],
        "dark_safe": [(np.diag([1., -.01, -.99]), 1.)],
    }


def controls(rng):
    # An unequal transverse block stores different amounts in B and C.
    rows = []
    for name, fields in alternatives().items():
        rates = {}
        for group in (2, 3):
            pose = rotate(4096, group)
            rates[group] = 0.
            for h, w in fields:
                g, a = matrix(h, .8)
                v, _ = readings(pose, g)
                rates[group] += w*(v[:, 0] > v[:, 1:].max(axis=1)).mean()
        rows.append(dict(model=name, group3=rates[3], group2=rates[2],
                         gap=rates[3]-C*rates[2]))
    assert rows[-1]["gap"] > .01
    save("mixed-controls", rows)
    checks = []
    for i in range(16):
        z = rng.normal(size=3)+1j*rng.normal(size=3)
        z /= np.linalg.norm(z)
        for a in (1., .3, 1e-5):
            g = (1-a)*I/3+a*np.outer(z, z.conj())
            v, _ = readings(BASES, g)
            pure = abs(BASES @ z)**2
            err = np.max(abs(v-((1-a)/3+a*pure)))
            assert err < 1e-12 and np.all(v.argmax(axis=1) == pure.argmax(axis=1))
            checks.append(dict(field=i, fraction=a, max_error=err, changed=0))
    save("mixed-noise", checks)
    return rows


def trial(rows):
    rng = np.random.default_rng(3208001)
    n = 524288
    conditions = [("one_A", (0., 1., 0.)), ("vacuum", (1., 0., 0.)),
                  ("pair_1pct", (0., .99, .01)), ("vac_1pct", (.01, .99, 0.))]
    models = []
    for name, weights in conditions:
        models.append((name, [sum(w*three_bits(a, i) for i, w in enumerate(weights) if w)
                              for a in (np.array([P, .48, .48]), np.array([Q, 1-Q, 0.]))]))
    for row in rows:
        # Resolve other ports by direct rotation. No symmetry assumed for unmarked outputs.
        weights = alternatives()[row["model"]]
        dist = []
        for group in (3, 2):
            out = np.zeros(3)
            for h, w in weights:
                v, _ = readings(rotate(4096, group), matrix(h, .8)[0])
                out += w*np.bincount(v.argmax(axis=1), minlength=3)/4096
            assert abs(out[0]-row["group"+str(group)]) < 1e-12
            dist.append(three_bits(out, 1))
        models.append((row["model"], dist))
        if row["model"] == "four":
            models.append(("forced_misses", [dist[0], three_bits(I[0], 0)]))
    samples, stats = [], []
    tail = .01/(2*len(models)*16)
    for name, laws in models:
        counts = []
        for group, law in zip((3, 2), laws):
            data = rng.multinomial(n, law)
            assert np.all(data >= binom.ppf(tail, n, law)) and np.all(data <= binom.isf(tail, n, law))
            counts.append(data[ONE])
            for k, bits in enumerate(BITS):
                samples.append(dict(model=name, group=group, bits="".join(map(str, bits)),
                                    n=n, expectation=law[k], count=data[k]))
        score = (counts[0]-SC*counts[1])/n
        stats.append(dict(model=name, mean_score=laws[0][ONE]-SC*laws[1][ONE],
                          sole3=counts[0], sole2=counts[1], score=score, reject=int(score > .0045)))
    save("mixed-records", samples)
    save("mixed-test", stats)
    bound = lambda d: np.exp(-2*n*d*d/(1+SC**2))
    save("mixed-size", [dict(c=C, coeff=SC, threshold3=NEED, threshold2=FORCE,
                             grid=(1+C)/4096, null_bound=bound(.0035), miss_bound=bound(.003))])


if __name__ == "__main__":
    rng = np.random.default_rng(3208000)
    historical()
    challenged(rng)
    trial(controls(rng))
