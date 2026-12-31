"""43B. Finite oscillators, number-basis evolution, independent power accounting."""
from math import ceil, factorial, sqrt, pi

import numpy as np
from scipy.sparse import diags, eye, kron
from scipy.stats import norm

from common import save


def coherent(z, d):
    v = np.array([complex(z)**k / sqrt(factorial(k)) for k in range(d)])
    return v / np.linalg.norm(v)


def ring(d, w, gain):
    a = diags(np.sqrt(np.arange(1, d)), 1, shape=(d, d))
    a1, a2 = kron(a, eye(d)), kron(eye(d), a)
    generator = np.add.outer(np.arange(d)*w[0], np.arange(d)*w[1]).ravel()
    field = sum(np.sqrt(n/(4*pi))*g*(b + b.T) for n, g, b in zip(w, gain, (a1, a2)))
    return generator, field


def simulate(label, ensemble, w=(1, 3), gain=(1., 1.), samples=32):
    d = len(ensemble[0])
    gen, field = ring(d, w, gain)
    t = np.arange(samples)*2*pi/samples
    wave = np.zeros(samples)
    energy, alpha = 0., np.zeros(2, complex)
    for v in ensemble:
        assert abs(np.linalg.norm(v)-1) < 1e-12
        y = np.exp(-1j*np.outer(gen, t))*v.ravel()[:, None]
        wave += np.sum(y.conj()*(field@y), 0).real/len(ensemble)
        energy += gen @ abs(v.ravel())**2/len(ensemble)
        # Contract adjacent number amplitudes instead of time propagation.
        for k, x in enumerate((v, v.T)):
            alpha[k] += np.sqrt(np.arange(1, d)) @ np.sum(x[:-1].conj()*x[1:], 1)/len(ensemble)
    integrated = float(2*pi*np.mean(wave**2))
    parseval = float(np.dot(w, abs(alpha*gain)**2))
    if samples > 2*max(w):
        assert abs(integrated-parseval) < 1e-10
    return dict(case=label, levels=d, freq1=w[0], freq2=w[1], gain1=gain[0], gain2=gain[1],
                grid=samples, energy=energy, mean_energy=integrated, modes=parseval,
                error=abs(integrated-parseval), fraction=integrated/energy if energy else np.nan)


def main():
    d = 24
    ket = np.eye(d, dtype=complex)
    vacuum = np.outer(ket[0], ket[0])
    number = np.outer(ket[1], ket[0])
    second = np.outer(ket[0], ket[1])
    wave = np.outer(coherent(1, d), ket[0])
    neg = np.outer(coherent(-1, d), ket[0])
    held = np.outer(coherent(.7+.2j, d), coherent(.4-.87j, d))
    cases = [("vacuum", [vacuum], {}), ("one", [number], {}), ("coherent", [wave], {}),
             ("random-sign", [wave, neg], {}), ("gain-error", [wave], dict(gain=(1.1, 1.1))),
             ("slack", [wave], dict(gain=(sqrt(.8),)*2)),
             ("missing-high", [held], dict(gain=(1., 0.))),
             ("held", [held], dict(w=(2, 7)))]
    data = [simulate(key, states, samples=n, **kw) for key, states, kw in cases
            for n in (16, 32, 64)]
    check = {r["case"]: r["fraction"] for r in data}
    assert abs(check["held"]-1) < 1e-10 and check["one"] == 0 and check["gain-error"] > 1
    assert abs(check["slack"]-.8) < 1e-10 and check["random-sign"] < 1e-12
    save("meanpower-data", data)
    weak = []
    for u in (1e-7, .0001, .001, .01, .05, .1, .2, .4, .6, .8, .95, 1.):
        phi = np.sqrt(1-u)*vacuum + np.sqrt(u)*(.6*number+.8j*second)
        row = simulate("weak", [phi])
        assert abs(row["fraction"]-(1-u)) < 1e-10
        weak.append(dict(u=u, predicted=1-u, **row))
    save("meanpower-weak", weak)
    convergence = [simulate("truncated", [np.outer(coherent(1.7, k), coherent(.8j, k))])
                   for k in (2, 3, 4, 6, 8, 10, 12, 16, 20, 24, 32)]
    assert abs(convergence[-1]["fraction"]-1) < 1e-10
    save("meanpower-cutoff", convergence)
    broken = [simulate("alias", [held], w=(2, 7), samples=n) for n in (5, 9, 14, 15, 16)]
    assert broken[1]["error"] > .1
    for n in (2, 3, 5, 7):
        # Time derivative is equivalent for the integrated square to a phase
        # rotation of each mode followed by a frequency-dependent gain.
        broken.append(simulate("derivative", [np.sqrt(.95)*vacuum+np.sqrt(.05)*second],
                               w=(1, n), gain=(1, n)))
        assert abs(broken[-1]["fraction"]-.95*n*n) < 1e-10
    save("meanpower-break", broken)
    trials = []
    for allowance in (0., .01, .02, .03, .04):
        # Worst-case shift includes independent systematic error at each end.
        z = norm.isf(.01)
        sigma = .5
        n = ceil((sigma*(z+norm.ppf(.9))/(.10-2*allowance))**2)
        threshold = 1 + allowance + z*sigma/sqrt(n)
        power = norm.sf((threshold-(1.1-allowance))*sqrt(n)/sigma)
        trials.append(dict(systematic=allowance, shots=n, threshold=threshold, power=power))
        assert power >= .90
    save("meanpower-sampling", trials)
    print(check, "max error", max(r["error"] for r in data))
    print(trials[2])


if __name__ == "__main__":
    main()
