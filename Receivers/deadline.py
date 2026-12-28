"""Adaptive early commitment and a random phase query on the same optical boundary."""
from itertools import product
import numpy as np
from scipy.optimize import linprog
from scipy.stats import binom
from common import save
from divide import P, switch
from third import BITS, ONE, three_bits

HITS = [ONE, BITS.index((0, 1, 0))]


def extremal():
    vertices = []
    for potential in ((0, 0), (0, 1), (1, 0)):
        for early in product((0, 1), repeat=2):
            for r in product((0, 1), repeat=6):
                direct, plus, minus = r[:2], r[2:4], r[4:]
                if any((plus[i] != minus[i] if early[i] else direct[i] > potential[i])
                       for i in range(2)):
                    continue
                vertices.append(dict(candidates="".join(map(str, potential)),
                                     early="".join(map(str, early)), answers="".join(map(str, r)),
                                     sign_independent=int(early[0] == early[1]),
                                     B=sum(direct)/2, D=(sum(plus)-sum(minus))/2))
    save("deadline-vertices", vertices)
    rows = []
    for mode in (0, 1):
        data = np.array([(v["B"], v["D"]) for v in vertices if v["sign_independent"] >= mode])
        upper = np.max(data[:, 0]+data[:, 1])
        assert abs(upper-1.5) < 1e-10
        assert (np.max(2*data[:, 0]+data[:, 1]) > 2) == (mode == 0)
        for b in np.linspace(0, 1, 41):
            sol = linprog(-data[:, 1], A_eq=np.array([np.ones(len(data)), data[:, 0]]),
                          b_eq=[1., b], bounds=(0, None), method="highs")
            pred = min(1., (2-2*b) if mode else (1.5-b))
            assert sol.success and abs(-sol.fun-pred) < 1e-7
            rows.append(dict(sign_independent=mode, B=b, D_max=-sol.fun, analytic=pred,
                             active=int(np.sum(sol.x > 1e-10))))
    save("deadline-data", rows)


def undo():
    return np.array([[1, 1, 0], [0, 0, np.sqrt(2)], [1, -1, 0]])/np.sqrt(2)


def mixer(phase):
    e = np.exp(1j*phase)
    return np.array([[e, 1, 0], [e, -1, 0], [0, 0, np.sqrt(2)]])/np.sqrt(2)


def with_memory(amp, overlap, phase, erase):
    # Pointer controlled on the two blue daughters. Environmental overlap is <orange|blue>.
    r = np.sqrt(max(0., 1-abs(overlap)**2))
    shift = np.array([[overlap, -r], [r, np.conj(overlap)]])
    gate = np.kron(np.diag([1, 1, 0]), shift)+np.kron(np.diag([0, 0, 1]), np.eye(2))
    assert np.max(abs(gate.conj().T @ gate-np.eye(6))) < 1e-11
    state = gate @ np.kron(amp, [1., 0.])
    density = np.outer(state, state.conj())
    if erase:
        density = gate.conj().T @ density @ gate
    # Partial trace. Inaccessible memory remains outside the recombination.
    reduced = np.trace(density.reshape(3, 2, 3, 2), axis1=1, axis2=3)
    u = mixer(phase) @ undo()
    out = (u @ reduced @ u.conj().T).diagonal().real
    assert abs(out.sum()-1) < 1e-11 and out.min() >= -1e-12
    return np.maximum(0., out)


def channels():
    rng = np.random.default_rng(3211000)
    rows = []
    for sign, m, erase in product((-1, 1), (0., .35, .9, 1., .57+.42j), (False, True)):
        amp = switch(sign)[:, 0]
        for angle in (0., np.pi, np.pi/2, rng.uniform(-np.pi, np.pi)):
            predicted = .5+np.sqrt(P*(1-P))*np.real(np.exp(1j*angle)*(1. if erase else m))
            v = with_memory(amp, m, angle, erase)
            assert abs(v[0]-predicted) < 1e-10
            if erase or m == 1:
                raw = abs(mixer(angle) @ undo() @ amp)**2
                assert np.max(abs(v-raw)) < 1e-10
            rows.append(dict(sign=sign, overlap_re=float(np.real(m)), overlap_im=float(np.imag(m)),
                             erase=int(erase), phase=angle, bright=v[0], other=v[1],
                             auxiliary=v[2], formula=predicted))
    save("deadline-memory", rows)


def optics(name, sign, choice):
    amp = switch(sign)[:, 0]
    if choice == 0:
        return abs(amp)**2
    phase = 0. if choice == 1 else np.pi
    if name in ("copy", "erase", "partial"):
        return with_memory(amp, .9 if name == "partial" else 0., phase, name == "erase")
    return abs(mixer(phase) @ undo() @ amp)**2


def response(name, sign, choice):
    if name in ("target_losses", "ordinary_late"):
        # An aligned hidden ray gives a divided direct candidate on just the plus setting.
        potential = int(sign == 1)
        if name == "target_losses" and not potential:
            return np.array([.5, .5, 0.])  # early, same phase responses
        if choice == 0:
            return np.array([.5, .5, 0.]) if potential else np.array([0., 0., 1.])
        return np.eye(3)[choice-1]  # deliberately grant perfect phase classification
    # Two excluded models: a label carried alongside a coherent wave, or advance switch knowledge.
    if name == "label":
        if choice == 0:
            return np.array([P/2, P/2, 1-P])
        return optics("one", sign, choice)
    if name == "leak":
        return np.array([.5, .5, 0.]) if choice == 0 else np.eye(3)[choice-1]
    return optics(name, sign, choice)


def experiment():
    rng = np.random.default_rng(3211001)
    n = 262144
    names = ("one", "pair", "vacuum_pct", "empty", "copy", "partial", "erase",
             "ordinary_late", "target_losses", "label", "leak")
    stats, patterns = [], []
    tail = .01/(2*len(names)*6*8)
    for name in names:
        weights = {"pair": (0., .99, .01), "vacuum_pct": (.01, .99, 0.),
                   "empty": (1., 0., 0.)}.get(name, (0., 1., 0.))
        sizes = rng.multinomial(n, np.ones(6)/6).reshape(2, 3)
        pos = 0
        mean = np.zeros(3)
        for s, sign in enumerate((-1, 1)):
            for j in range(3):
                prob = response(name, sign, j)
                law = sum(w*three_bits(prob, k) for k, w in enumerate(weights) if w)
                m = sizes[s, j]
                counts = rng.multinomial(m, law)
                assert np.all(counts >= binom.ppf(tail, m, law)) and np.all(counts <= binom.isf(tail, m, law))
                mean[j] += (law[HITS].sum() if j == 0 else law[ONE])/2
                pos += (counts[HITS].sum() if j == 0 else counts[ONE] if j == 1 else m-counts[ONE])
                for k, bits in enumerate(BITS):
                    patterns.append(dict(model=name, sign=sign, late=j, bits="".join(map(str, bits)),
                                         trials=m, probability=law[k], count=counts[k]))
        b, d = mean[0], mean[1]-mean[2]
        stats.append(dict(model=name, B=b, D=d, total=b+d, mean_score=(1+b+d)/3,
                          successes=pos, frequency=pos/n, reject=int(pos/n > .8385)))
    save("deadline-counts", patterns)
    save("deadline-test", stats)
    cut = int(.8385*n)
    size, miss = binom.sf(cut, n, .835), binom.cdf(cut, n, .841)
    assert size < .01 and miss < .05
    save("deadline-size", [dict(n=n, reject_from=cut+1, size=size, miss=miss)])


if __name__ == "__main__":
    extremal()
    channels()
    experiment()
