"""Hidden marks with the same response at each bin and different couplings."""
import itertools
import numpy as np
from scipy.integrate import quad
from scipy.linalg import matmul_toeplitz
from common import save


def density(x):
    return np.exp(-x*x/2)/np.sqrt(2*np.pi)


def tiny(c):
    # Four reports, one future sign seen through unit Gaussian noise.
    # Condition directly on earlier signs and observed analog sample.
    dark = err = 0.
    u = np.arctanh(c)
    for i in (1, 2):
        for prefix in itertools.product([-1, 1], repeat=i):
            h = sum(prefix)
            L = np.array([np.prod((1+c*b*np.array(prefix))/2) for b in (-1, 1)])/2
            P = L[1]/L.sum()
            def integrate(y):
                nonlocal err
                weights = L*np.array([sum((1+c*b*s)*density(y-s)/2 for s in (-1, 1))
                                      for b in (-1, 1)])
                W = weights.sum()
                if W < 1.e-100:
                    return 0.
                z = weights[1]/W
                direct = (weights[0]*(1-c)+weights[1]*(1+c))/(2*W)
                x = np.tanh(u*h+np.arctanh(c*np.tanh(y)))
                err = max(err, abs(direct-(1+c*x)/2))
                return W*(np.sqrt(z*(1-P))-np.sqrt((1-z)*P))**2
            dark += quad(integrate, -16., 16., epsabs=1.e-13, epsrel=1.e-12)[0]/4
    assert err < 1.e-8
    return dark, err


def kernel(n):
    d = np.arange(6*n)*.5
    def B(x):
        return x*x*(.5*np.log(np.where(x != 0, abs(x), 1))-.75)
    return (2*B(d)-B(d-.5)-B(d+.5))/np.pi


def action(target, base, K):
    # A continuous primitive. Ramps outside, exact trapezoid means inside.
    M, n = target.shape
    g = np.empty((M, 6*n))
    right = np.column_stack((base[:, 1:], base[:, -1]))
    middle = 2*target-(base+right)/2
    assert np.max(abs((base+2*middle+right)/4-target)) < 1.e-12
    g[:, :2*n] = base[:, :1]/n
    g[:, 2*n:4*n:2] = 2*(middle-base)
    g[:, 2*n+1:4*n:2] = 2*(right-middle)
    g[:, 4*n:] = -right[:, -1:]/n
    assert np.max(abs(g.sum(axis=1))) < 1.e-9
    y = matmul_toeplitz(K, g.T).T
    if n == 4:
        d = np.arange(len(K))
        assert np.max(abs(y-g@K[abs(d[:, None]-d)])) < 1.e-9
    return (g*y).sum(axis=1)


def run(n, m, lam, samples, kind, seed):
    rng = np.random.default_rng(seed)
    c = np.sqrt(-np.expm1(-2*lam/n))
    u = np.arctanh(c)
    K = kernel(n)
    measurements = []
    for start in range(0, samples, 64):
        size = min(samples-start, 64)
        B = rng.choice([-1., 1.], size=(size, 1))
        S = np.where(rng.random((size, n)) < (1+c*B)/2, 1., -1.)
        past = u*(np.cumsum(S, axis=1)-S)
        ell = past.copy()
        noise = rng.normal(size=S.shape)
        for j in range(1, m):
            r = (m-j)/j
            G = noise[:, j:] if kind == "coupled" else rng.normal(size=(size, n-j))
            ell[:, :-j] += np.arctanh(c*np.tanh(r*(r*S[:, j:]+G)))
        # Include current sign only in the interpolation scaffold. The
        # recorded bin target must omit it, even though the tape contains it.
        base = .5*np.tanh(ell+u*S)
        ell[:, 0] = 0.
        x = np.tanh(ell)
        delta = np.arctan(np.exp(ell))-np.arctan(np.exp(past))
        dark = np.mean(np.sin(delta)**2, axis=1)
        cost = action(.5*x, base, K)
        e = S-c*x
        residual = np.mean(e*x, axis=1)
        wrong = np.mean((S-2*c*base)*2*base, axis=1)
        hidden = np.mean(e[:, 1:]*x[:, :-1], axis=1)
        measurements.append(np.column_stack([dark, cost, residual, wrong, hidden]))
    arr = np.vstack(measurements)
    bound = (m-1)*u*u*(1+(m-1)*c*c)/4
    row = dict(bins=n, window=m, lam=lam, coupling=kind, seed=seed, trials=samples,
               phase_bound=bound, quadrature="", direct_error="")
    for j, name in enumerate(("dark", "action", "calibration", "wrong", "hidden")):
        row[name] = arr[:, j].mean()
        row[name+"_se"] = arr[:, j].std(ddof=1)/np.sqrt(samples)
    if n == 4:
        d, err = tiny(c)
        row.update(quadrature=d, direct_error=err)
        assert abs(row["dark"]-d) <= 6*row["dark_se"]
    assert row["dark"] <= bound+6*row["dark_se"]+1.e-12
    assert abs(row["calibration"]) <= 6*row["calibration_se"]
    assert arr[:, 1].min() >= -1.e-8
    return row


rows = []
for lam in (.25, 1., 2.):
    rows.append(run(4, 2, lam, 16384, "coupled", 582300+len(rows)))
    for n in (32, 64, 128, 256, 512, 1024):
        for kind in ("coupled", "redraw"):
            if lam != 1 and n not in (64, 256):
                continue
            rows.append(run(n, n//16, lam, 768, kind, 582300+len(rows)))
save("softlook-data", rows)
print(len(rows), max(r["direct_error"] for r in rows if r["bins"] == 4))
for r in rows:
    if r["lam"] == 1 and r["bins"] in (4, 64, 1024):
        print(r["bins"], r["coupling"], *(round(r[k], 6) for k in
              ("dark", "dark_se", "action", "action_se", "wrong", "hidden")))
