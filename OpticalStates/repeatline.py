"""43F. Compare two-pair exterior amplitudes to normalized fourth moments."""
from math import pi, sqrt, ceil, log, exp
from itertools import combinations
import numpy as np
from common import save


def ramp(t):
    a = np.zeros_like(t)
    a[t >= 1] = 1.
    x = t[(t > 0) & (t < 1)]
    a[(t > 0) & (t < 1)] = 1/(1+np.exp(np.clip(1/x-1/(1-x), -700, 700)))
    return a


def crossing(name, eps, n, d):
    theta = np.arange(n)*2*pi/n
    z = np.exp(-1j*theta)
    f = {"pole": 1+z, "second": 1-z**2, "mix": 1+z+.5j*(1-z**2),
         "real": 1+np.cos(theta)}[name]
    if eps:
        f *= ramp(abs(theta-pi)/eps-1)
    h = np.fft.ifft(f)
    return h[np.add.outer(np.arange(d), np.arange(d))+1]


def direct(H, u):
    # Enumerate all pairs of distinct final particles and incoming holes.
    # Reduce the column-pair sum analytically for long cutoff studies.
    power = np.vdot(H, H).real
    spin = 0.
    if len(H) < 17:
        entries = list(combinations(range(len(H)), 2))
        for i, j in entries:
            for k, l in entries:
                spin += 4*abs(H[i,k]*H[j,l]-H[i,l]*H[j,k])**2
    else:
        gram = H@H.conj().T
        i, j = np.triu_indices(len(H), 1)
        w = gram.diagonal().real
        spin = 4*np.sum(w[i]*w[j]-abs(gram[i,j])**2)
    # Orthogonal sectors: two spin pairs, two bosons, one in each.
    return u**2*spin+2*(1-u)**2*power**2+4*u*(1-u)*power**2


def sample(name, u=1., eps=0., n=1024, d=8):
    H = crossing(name, eps, n, d)
    vals = np.linalg.svd(H, compute_uv=False)**2
    N = vals.sum()
    measured = direct(H, u)
    predicted = 2*N**2-2*u**2*(vals@vals)
    assert abs(measured-predicted) < 1e-8
    return dict(profile=name, weight=u, rho=u*u, cutoff=eps, grid=n, depth=d, first=N,
                purity=vals@vals/N**2, repeat=measured, prediction=predicted,
                ratio=measured/(2*N**2), error=abs(measured-predicted))


def instrument(u):
    # On input basis blank, spin, boson. Output basis spin, boson,
    # one of each, two bosons. The spin repetition is absent.
    s, c = sqrt(u), sqrt(1-u)
    U = np.array([[s,0,0],[c,0,0],[0,c,s],[0,0,sqrt(2)*c]])/sqrt(2)
    assert np.linalg.norm(U, 2) <= 1+1e-12
    first = U[:,0]
    again = U[:,1:] @ first[:2]
    p, q = first@first, again@again
    assert abs(q-(1-u*u)/2) < 1e-12
    return dict(weight=u, rho=u*u, failed_first=1-p, only_first=p-q, both=q)


def main():
    data = [sample(f, u) for f in ("pole", "second", "mix", "real")
            for u in (0., .25, .63, 1.)]
    save("repeatline-data", data)
    limit = [sample("pole", eps=e, n=8192, d=256)
             for e in (.8, .4, .2, .1, .05, .025, .0125)]
    assert limit[-1]["ratio"] < .001 and limit[-1]["ratio"] < limit[1]["ratio"]
    save("repeatline-cut", limit)
    conv = [sample("pole", eps=.2, n=n, d=32) for n in (64, 80, 128, 256, 512, 1024, 2048)]
    conv += [sample("pole", eps=.2, n=4096, d=d) for d in (4, 8, 16, 24, 48, 96, 192, 384)]
    conv += [sample("pole", eps=.0125, n=16384, d=d) for d in (384, 512, 768)]
    save("repeatline-resolution", conv)
    outcomes = [instrument(float(u)) for u in np.linspace(0, 1, 51)]
    save("repeatline-instrument", outcomes)
    bad = [dict(case="distinguishable", rho=1., repeat=1.),
           dict(case="beyond-spin", rho=1.05, repeat=2*(1-1.05))]
    save("repeatline-control", bad)
    tests = []
    for bias in (0., .01, .02, .05, .10):
        gap = .25-bias
        n = ceil(log(100)/(2*gap**2))
        tests.append(dict(bias=bias, midpoint=.25, pulses=n, tail=exp(-2*n*gap**2)))
    save("repeatline-sampling", tests)
    print("max discrepancy", max(r["error"] for r in data+conv+limit), tests[2])


if __name__ == "__main__":
    main()
