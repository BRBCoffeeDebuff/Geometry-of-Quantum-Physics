"""Note 21. Compare the tensor calculation to a physical mixing generator."""
import csv
import math
from pathlib import Path

import numpy as np
from scipy.linalg import expm
from scipy.stats import poisson

ROOT = Path(__file__).resolve().parent
SEED = 210019
TOL = 1e-11


def compressed_tensor(n, p, xi):
    # Compression of the n-fold single-excitation operator to symmetric tensors.
    u = np.sqrt([1-p, p])
    single = (1-xi)*np.eye(2) + xi*np.outer(u, u)
    power = np.ones((1, 1))
    for _ in range(n):
        power = np.kron(power, single)
    V = np.zeros((2**n, n+1))
    for row in range(2**n):
        k = row.bit_count()
        V[row, k] = 1 / np.sqrt(math.comb(n, k))
    return V.T @ power @ V


def forward(n, p):
    # Exponentiate b^dagger a - a^dagger b. Columns are input states.
    k = np.arange(n)
    lower = np.diag(np.sqrt((n-k)*(k+1)), -1)
    return expm(np.arcsin(np.sqrt(p))*(lower - lower.T))


def states(n, p, rng):
    k = np.arange(n+1)
    r = np.array([math.comb(n, j)*(1-p)**(n-j)*p**j for j in k])
    only = np.zeros(n+1)
    only[0] += 1-p
    only[-1] += p
    def pure(v):
        return np.outer(v, v.conj())
    yield "ideal", pure(np.sqrt(r))
    yield "reverse_phase", pure(np.sqrt(r)*(-1.)**k)
    yield "scrambled", np.diag(r)
    yield "endpoints", pure(np.sqrt(only))
    yield "endpoints_scrambled", np.diag(only)
    for j in range(16):
        z = rng.normal(size=(n+1, 3)) + 1j*rng.normal(size=(n+1, 3))
        rho = z @ z.conj().T
        yield f"mixed{j}", rho / np.trace(rho)


def certify():
    rng = np.random.default_rng(SEED)
    total = saturations = 0
    max_matrix = max_discrepancy = 0.
    with (ROOT/"dark.csv").open("w") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["n", "p", "efficiency", "state", "mean_arm2", "min_click",
                    "click", "ideal_overlap", "tv_binomial", "matrix_error"])
        for n in (0, 1, 2, 3, 5, 8):
            for p in (.5, .23, .81, 0., 1.):
                U = forward(n, p)
                rows = list(states(n, p, rng))
                target = np.diag(rows[0][1])
                assert np.max(abs(U[:, 0]**2-target)) < TOL
                for xi in (0., .35, .8, 1.):
                    effect = compressed_tensor(n, p, xi)
                    # Independent reverse rotation followed by binomial thinning.
                    no = (1-xi)**np.arange(n+1)
                    err = np.max(abs(effect - (U * no) @ U.T))
                    max_matrix = max(max_matrix, err)
                    assert effect.min() >= -TOL and err < TOL
                    for name, rho in rows:
                        r = np.diag(rho).real
                        v = np.sqrt(r)
                        bound = 1 - v @ effect @ v
                        back = U.T @ rho @ U
                        click = 1 - no @ np.diag(back).real
                        discrepancy = abs(click - (1 - np.trace(rho @ effect).real))
                        max_discrepancy = max(max_discrepancy, discrepancy)
                        tv = .5*abs(target-r).sum()
                        assert discrepancy < TOL and click + TOL >= bound >= -TOL
                        assert click <= 1 + TOL and click + TOL >= xi*tv**2
                        if xi == 1:
                            assert abs(bound - (1 - (np.sqrt(target) @ v)**2)) < TOL
                        if name in ("ideal", "endpoints"):
                            assert abs(click-bound) < TOL
                            saturations += 1
                        if name == "ideal":
                            assert abs(click) < TOL
                        if name == "endpoints" and n == 2 and p == .5:
                            assert abs(click - xi + xi**2/2) < TOL
                        total += 1
                        def clean(q):
                            return 0. if abs(q) < 1e-14 else float(q)
                        w.writerow([n, p, xi, name, clean(r @ np.arange(n+1)),
                                    clean(bound), clean(click), clean(back[0, 0].real),
                                    clean(tv), f"{err:.3g}"])
    print(total, "states/settings,", saturations, "aligned checks, max errors",
          max_matrix, max_discrepancy)


def energy():
    """Exact photon number records, energy in units of the first spacing."""
    with (ROOT/"energy.csv").open("w") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["frequency_THz", "source", "p", "input_n", "remaining", "absorbed",
                         "energy_remaining", "energy_absorbed", "passive_probability",
                         "all_or_none_probability"])
        for freq in (200, 400):
            for p in (.5, .23):
                for name, weights in [("vacuum", [1.]), ("one", [0., 1.]),
                                      ("coherent", poisson.pmf(np.arange(11), .2))]:
                    passive = lump = e1 = e2 = 0.
                    for n, prob in enumerate(weights):
                        if prob == 0:
                            continue
                        split = forward(n, p)[:, 0]**2
                        for k, fraction in enumerate(split):
                            a = prob * fraction
                            b = prob * ((1-p)*(k == 0) + p*(k == n))
                            e1 += k*a
                            e2 += k*b
                            passive += a
                            lump += b
                            writer.writerow([freq, name, p, n, n-k, k, (n-k)*freq/200,
                                             k*freq/200, a, b])
                    assert max(abs(passive-1), abs(lump-1), abs(e1-e2)) < 1e-12
    print("coherent omitted mass", poisson.sf(10, .2))
    ntrials = 200
    lower = .95*(.75-.75**2/2)-.02
    rad = np.sqrt(np.log(100)/(2*ntrials))
    threshold = math.ceil((lower-rad)*ntrials)-1
    print("conservative lower, radius, last rejecting count", lower, rad, threshold)
    assert threshold/ntrials + rad < lower


if __name__ == "__main__":
    certify()
    energy()
