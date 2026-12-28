"""Matched return versus one localized energy payment at an optical boundary."""
import itertools
from collections import defaultdict

import numpy as np
from scipy.linalg import null_space
from scipy.optimize import minimize, minimize_scalar
from scipy.stats import binom

from common import save
from third import DARK, ETA

P = (1-1/np.sqrt(3))/2
N = 32768


def target(n, p):
    return np.sqrt([p/n]*n+[1-p])


def margin(n, p):
    return max(0., np.sqrt(1-p)-np.sqrt(p/n))**2/2


def critical(n, p):
    v = target(n, p)
    if v[-1] > v[0]:
        v[0] = v[-1] = (v[0]+v[-1])/2
    return v/np.linalg.norm(v)


def optics(ref):
    # Complete the specified collected mode with arbitrary orthogonal outputs.
    u = np.vstack([ref.conj(), null_space(ref.conj()[None, :]).conj().T])
    assert np.max(abs(u @ u.conj().T-np.eye(len(u)))) < 1e-11
    return u


def optimization():
    rows, curves, scan = [], [], []
    for n in (1, 2, 3, 8):
        optimum = (1-1/np.sqrt(n+1))/2
        for p in (.1, .4, 5/8, P, .27, n/(n+1)):
            v = target(n, p)
            sol = minimize(lambda x: -v @ x, np.ones(n+1)/np.sqrt(n+1),
                           jac=lambda x: -v, bounds=[(0., 1.)]*(n+1),
                           constraints=[dict(type="eq", fun=lambda x: x @ x-1),
                                        dict(type="ineq", fun=lambda x: x[0]-x[1:])],
                           method="SLSQP", options={"ftol": 1e-12, "maxiter": 600})
            assert sol.success and abs((1-sol.fun**2)-margin(n, p)) < 1e-7
            y = abs(optics(v) @ critical(n, p))**2
            assert abs(y[1:].sum()-margin(n, p)) < 1e-10
            rows.append(dict(n=n, p=p, bound=margin(n, p), numeric=1-sol.fun**2,
                             missing=y[1:].sum(), strongest_unmatched=max(y[1:]),
                             return_fraction=y[0]))
        def objective(p):
            return -p*margin(n, p)
        s = minimize_scalar(objective, bounds=(0., n/(n+1)), method="bounded",
                            options={"xatol": 1e-13})
        exact = (np.sqrt(n+1)-1)**2/(8*n)
        assert abs(s.x-optimum) < 1e-7 and abs(s.fun+exact) < 1e-10
        scan.append(dict(n=n, optimum=optimum, maximizing_p=s.x, max_gap=exact, measured=-s.fun))
        for p in np.linspace(0., 1., 301):
            curves.append(dict(n=n, p=p, d=margin(n, p), product=p*margin(n, p)))
    save("returngap-data", rows)
    save("returngap-optimum", scan)
    save("returngap-curve", curves)


def fields(rng):
    rows = []
    for n, p in ((2, P), (2, .27), (1, .1), (3, .4), (8, 5/8)):
        ref = target(n, p)*np.exp(2j*np.pi*rng.uniform(size=n+1))
        u = optics(ref)
        for modes in (1, 3):
            for size in (4096, 32768):
                a = rng.normal(size=(size, n+1, modes))+1j*rng.normal(size=(size, n+1, modes))
                brightness = 10.**rng.uniform(-5, 5, size)
                brightness[0] = 0.
                a *= (np.sqrt(brightness)/np.linalg.norm(a, axis=(1, 2)))[:, None, None]
                direct = np.sum(abs(a)**2, axis=2)
                won = direct[:, :-1].max(axis=1) >= direct[:, -1]
                v = np.minimum(1., direct.sum(axis=1))*won
                returned = np.sum(abs(u @ a)**2, axis=2)
                r = np.minimum(1., returned[:, 1:].sum(axis=1))
                energy = np.max(abs(returned.sum(axis=1)-direct.sum(axis=1))/(1+brightness))
                assert energy < 1e-10 and min(r-v*margin(n, p)) >= -1e-9
                rows.append(dict(n=n, p=p, modes=modes, size=size, energy_error=energy,
                                 wins=int(won.sum()), smallest_slack=min((r-v*margin(n, p))[won & (v > 0.)])))
    save("returngap-waves", rows)
    rows = []
    # Mesh the unit octant without using the analytic maximizing direction.
    for size in (32, 128, 512, 1024):
        t, u = np.meshgrid(*([np.linspace(0, np.pi/2, size+1)]*2))
        v = np.stack([np.sin(t)*np.cos(u), np.sin(t)*np.sin(u), np.cos(t)], axis=-1)
        possible = v[:, :, 0] >= v[:, :, 1:].max(axis=-1)-1e-12
        val = 1-np.max((v[possible] @ target(2, P))**2)
        rows.append(dict(size=size, minimum=val, error=val-margin(2, P)))
    save("returngap-mesh", rows)


def occupations(w, n):
    # Enumerate number-resolving detector energies. Add a possible dark count on each pad.
    law = defaultdict(float)
    prob = np.r_[ETA*w, 1-ETA]
    for exits in itertools.product(range(4), repeat=n):
        power = np.prod(prob[list(exits)])
        for background in itertools.product(range(2), repeat=3):
            actual = tuple(exits.count(i)+background[i] for i in range(3))
            law[actual] += power*DARK**sum(background)*(1-DARK)**(3-sum(background))
    assert abs(sum(law.values())-1) < 1e-12
    return law


def photons(rng):
    rows, tests = [], []
    v = target(2, P)
    d = margin(2, P)
    models = [("one", (0., 1., 0.)), ("pair", (0., .99, .01)), ("vacuum_pct", (.01, .99, 0.)),
              ("empty", (1., 0., 0.))]
    all_laws = {}
    for name, weights in models:
        for arm in ("direct", "return"):
            law = defaultdict(float)
            power = abs(v if arm == "direct" else optics(v) @ v)**2
            for k, w in enumerate(weights):
                if w:
                    for key, val in occupations(power, k).items():
                        law[key] += w*val
            all_laws[name, arm] = law
    tail = .01/(2*sum(len(law) for law in all_laws.values()))
    for name, weights in models:
        probs, measured = [], []
        for arm in ("direct", "return"):
            law = all_laws[name, arm]
            p = np.array(list(law.values()))
            sample = rng.multinomial(N, p)
            assert np.all(sample >= binom.ppf(tail, N, p)) and np.all(sample <= binom.isf(tail, N, p))
            score = []
            for k, occ in enumerate(law):
                y = min(1, sum(occ[:2] if arm == "direct" else occ[1:]))
                rows.append(dict(model=name, arm=arm, counts="".join(map(str, occ)),
                                 probability=p[k], launches=sample[k], capped=y))
                score.append(y)
            probs.append(p @ score)
            measured.append(int(sample @ score))
            x = P if arm == "direct" else 0.
            check = 1-(1-DARK)**2*sum(w*(1-ETA*x)**j for j, w in enumerate(weights))
            assert abs(check-probs[-1]) < 1e-10
        value = (d*measured[0]-measured[1])/N
        tests.append(dict(model=name, V=probs[0], R=probs[1], direct=measured[0], unmatched=measured[1],
                          mean=d*probs[0]-probs[1], score=value, reject=int(value > .016)))
    save("returngap-counts", rows)
    save("returngap-test", tests)


def failures(rng):
    d = margin(2, P)
    rows = []
    for name, efficiency in (("calibrated", 1.), ("two_pct_loss", .98), ("dark_port_loss", .25),
                             ("largest_only", 0.), ("choice_leak", 0.)):
        # Mix barely winning blue pulses with the original template. Mimic the blue frequency.
        c = target(2, P)
        w = critical(2, P)
        incoming = np.where((rng.uniform(size=N) < P)[:, None], w, c)
        v = (incoming[:, 0] >= incoming[:, -1]).astype(float)
        reflected = np.where((rng.uniform(size=N) < P)[:, None], w, c)
        if name == "choice_leak":
            reflected[:] = c
        y = abs(reflected @ optics(c).T)**2
        r = np.minimum(1., y[:, 1:].sum(axis=1))
        if name in ("calibrated", "two_pct_loss", "dark_port_loss"):
            v = np.clip(v+rng.uniform(-.001, .001, N), 0., 1.)
            r = np.clip(r*efficiency+rng.uniform(-.001, .001, N), 0., 1.)
        elif name == "largest_only":
            r = (y.argmax(axis=1) != 0).astype(float)
        s = d*v.mean()-r.mean()
        rows.append(dict(model=name, V=v.mean(), R=r.mean(), score=s,
                         noiseless_bias=P*d*(1-efficiency), reject=int(s > .016)))
    save("returngap-control", rows)
    size = np.exp(-2*N*.012**2/(1+d*d))
    assert size < .01
    save("returngap-size", [dict(n=N, d=d, bias=.004, cutoff=.016, mean_alt=.028,
                                 size=size, miss=size)])


if __name__ == "__main__":
    optimization()
    fields(np.random.default_rng(3212000))
    rng = np.random.default_rng(3212001)
    photons(rng)
    failures(rng)
