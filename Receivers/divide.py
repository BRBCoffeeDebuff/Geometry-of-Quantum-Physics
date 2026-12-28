"""Two switch positions, one physical split, three final receiving pads."""
import numpy as np
from scipy.stats import binom
from common import save
from third import BITS, three_bits

P = 5/8
Q = .5
EPS = .008
LEAK = .0004
HITS = (BITS.index((1, 0, 0)), BITS.index((0, 1, 0)))


def switch(sign, p=P, q=Q, phase=0.):
    t = sign*np.exp(1j*phase)
    a, b = np.sqrt(p), np.sqrt(1-p)
    j, k = np.sqrt(q), np.sqrt(1-q)
    first = np.array([[a, b*t, 0], [b, -a*t, 0], [0, 0, 1]])
    second = np.array([[j, 0, k], [k, 0, -j], [0, 1, 0]])
    u = second @ first
    assert abs(u @ u.conj().T-np.eye(3)).max() < 1e-12
    return u


def power(g, sign, p=P, q=Q, phase=0.):
    u = switch(sign, p, q, phase)
    return (u @ g @ u.conj().T).diagonal(axis1=-2, axis2=-1).real


def via_terms(g, sign, p, q, phase):
    t = sign*np.exp(1j*phase)
    a, b = np.sqrt(p), np.sqrt(1-p)
    x = p*g[..., 0, 0].real+(1-p)*g[..., 1, 1].real+2*a*b*(t*g[..., 1, 0]).real
    aux = g[..., 2, 2].real
    cross = 2*np.sqrt(q*(1-q))*(a*g[..., 0, 2]+b*t*g[..., 1, 2]).real
    return np.stack([q*x+(1-q)*aux+cross, (1-q)*x+q*aux-cross,
                     g[..., 0, 0].real+g[..., 1, 1].real-x], axis=-1)


def states(v):
    return v[..., :, None]*v[..., None, :].conj()


def gap(v):
    return v[..., :2].max(axis=-1)-v[..., 2]


def challenges(rng):
    rows = []
    for n in (32, 128, 512):
        x, z = np.meshgrid(np.linspace(0, 1, n+1), np.exp(2j*np.pi*np.arange(n)/n))
        v = np.column_stack([np.sqrt(x).ravel(), (np.sqrt(1-x)*z).ravel(), np.zeros(x.size)])
        g = states(v)
        for p, q in ((P, .5), (2/3, .5), (.68, .5), (P, .62)):
            by_sign = np.stack([gap(power(g, j, p, q)) for j in (1, -1)])
            rows.append(dict(n=n, p=p, split=q, points=len(g), best_weaker=by_sign.min(axis=0).max(),
                             analytic=(1+q)*p-1,
                             best_rate=np.max((by_sign >= -1e-12).mean(axis=0))))
            assert abs(rows[-1]["analytic"]-rows[-1]["best_weaker"]) < 1e-10
    save("divide-mesh", rows)
    rows = []
    for n, rank, phase, leak in ((8192, 1, 0., 0.), (65536, 3, 1.173, LEAK)):
        v = rng.normal(size=(n, 3, rank))+1j*rng.normal(size=(n, 3, rank))
        v[:, :2] /= np.linalg.norm(v[:, :2], axis=(1, 2))[:, None, None]
        v[:, 2] *= np.sqrt(leak*rng.uniform(size=n))[:, None]/np.linalg.norm(v[:, 2], axis=1)[:, None]
        g = v @ v.conj().transpose(0, 2, 1)
        errors, test = [], []
        for sign in (1, -1):
            y = power(g, sign, phase=phase)
            err = abs(via_terms(g, sign, P, Q, phase)-y).max()
            test.append(gap(y))
            errors.append(err)
            assert err < 1e-10
        bound = 1-1.5*P-2*EPS-2*np.sqrt(LEAK)-LEAK
        worst = np.max(np.min(test, axis=0))
        assert worst <= -bound
        rows.append(dict(n=n, rank=rank, phase=phase, leak=leak, max_error=max(errors),
                         largest_weaker_gap=worst, guaranteed_loss=bound,
                         both_possible=np.sum(np.min(test, axis=0) >= 0)))
    save("divide-check", rows)


def widths():
    rows = []
    for q in (.5, .55, .6, .62):
        for p in sorted(set([.5, .55, .6, .625, .65, 2/3, 1/(1+q), .70])):
            raw = (1+q)*p-1
            rows.append(dict(p=p, split=q, both_gap=raw,
                             sharp_ceiling=.5 if raw < -1e-12 else 1.,
                             critical_aux=max(0., np.sqrt(1-p)-np.sqrt(q*p))**2/(1-q),
                             photon=p))
    save("divide-data", rows)
    rows = []
    for r in np.linspace(0, .01, 101):
        g = states(np.array([1., 0., np.sqrt(r)]))
        actual = min(gap(power(g, sign)) for sign in (1, -1))
        formula = (np.sqrt(P)+np.sqrt(r))**2/2-(1-P)
        assert abs(actual-formula) < 1e-12
        rows.append(dict(aux=r, worst_both=actual, formula=formula,
                         certified_error=1-1.5*P-2*EPS-2*np.sqrt(r)-r))
    save("divide-light", rows)


def field_predictions():
    # For split ties choose a fair sign of the daughter. Otherwise use the strict maximum.
    def route(g, j, p=P, q=.5):
        y = power(g, j, p, q)
        tied = y >= y.max()-1e-12
        return tied/tied.sum()
    g = states(np.array([1., 0., 0.]))
    flip = [states(np.array([np.sqrt(P), i*np.sqrt(1-P), 0.])) for i in (1, -1)]
    leak = [states(np.array([1., 0., i*np.sqrt(.006)]))/1.006 for i in (1, -1)]
    rows, answers = [], {}
    for name in ("incident_A", "sharp", "aux_control", "early_choice", "uneven", "boundary"):
        answers[name] = []
        for j in (1, -1):
            if name == "incident_A":
                y = route(g, j)
            elif name == "sharp":
                y = sum(route(s, j) for s in flip)/2
            elif name == "aux_control":
                y = P*sum(route(s, j) for s in leak)/2+(1-P)*route(g, j)
            elif name == "early_choice":
                # Localization before division. A prepared mixture picks the intermediate arm
                # on P of the launches and the lone arm otherwise, then another fair decision.
                y = np.zeros(3)
                for state, mass in ((g, P), (np.diag([0., 1., 0.]), 1-P)):
                    ports = power(state, j)
                    if ports[:2].sum() > ports[2]:
                        y[:2] += mass/2
                    else:
                        y[2] += mass
            elif name == "uneven":
                y = route(g, j, q=.62)
            else:
                assert abs(gap(power(g, j, p=2/3))) < 1e-12
                y = np.array([.5, .5, 0.])
            answers[name].append(y)
            rows.append(dict(model=name, sign=j, first=y[0], second=y[1], lone=y[2], combined=y[:2].sum()))
    assert np.allclose(answers["sharp"], [.25, .25, .5])
    assert np.allclose(answers["aux_control"], [P/2, P/2, 1-P])
    save("divide-control", rows)
    return answers


def trials():
    rng = np.random.default_rng(3210001)
    laws = {}
    for name, weights in (("one", (0, 1, 0)), ("vacuum", (1, 0, 0)),
                          ("pair", (0, .99, .01)), ("empty", (.01, .99, 0))):
        laws[name] = []
        for j in (1, -1):
            prob = abs(switch(j)[:, 0])**2
            assert abs(prob-[P/2, P/2, 1-P]).max() < 1e-12
            laws[name].append(sum(w*three_bits(prob, n) for n, w in enumerate(weights) if w))
    for case, y in field_predictions().items():
        laws[case] = [three_bits(v, 1) for v in y]
    n = 4096
    tail = .01/(2*len(laws)*2*8)
    rows, models = [], []
    for name, dists in laws.items():
        a = rng.binomial(n, .5)
        total, expected = 0, 0.
        for sign, m, law in zip((1, -1), (a, n-a), dists):
            data = rng.multinomial(m, law)
            assert np.all(data >= binom.ppf(tail, m, law)) and np.all(data <= binom.isf(tail, m, law))
            total += sum(data[i] for i in HITS)
            expected += sum(law[i] for i in HITS)/2
            for k, bits in enumerate(BITS):
                rows.append(dict(model=name, sign=sign, bits="".join(map(str, bits)),
                                 trials=m, probability=law[k], count=data[k]))
        models.append(dict(model=name, mean=expected, successes=total, frequency=total/n,
                           reject=int(total/n > .55)))
    save("divide-counts", rows)
    save("divide-test", models)
    cut = int(np.floor(.55*n))
    size, miss = binom.sf(cut, n, .51), binom.cdf(cut, n, .58)
    assert size < .01 and miss < .05
    save("divide-size", [dict(n=n, reject_from=cut+1, size=size, miss=miss,
                              ideal_leak_boundary=(np.sqrt(2*(1-P))-np.sqrt(P))**2)])


if __name__ == "__main__":
    challenges(np.random.default_rng(3210000))
    widths()
    trials()
