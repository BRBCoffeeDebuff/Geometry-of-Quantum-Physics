"""Note 23A. Ball geometry, reachable targets and moments of periodic phase."""
import csv
from fractions import Fraction
from itertools import product
from math import prod
from pathlib import Path

import numpy as np
from scipy.linalg import expm
from scipy.spatial import ConvexHull

ROOT = Path(__file__).resolve().parent
SEED = 230023
TOL = 1e-11
TAU = 2*np.pi
# Each record has a frequency tuple, integer plane weights and fixed weight.
CASES = {
    "complex": ((1,), (1,), 0),
    "copy": ((1, 1), (1, 1), 0),
    "low": ((1, 2), (1, 1), 0),
    "resonance": ((1, 3), (1, 1), 0),
    "coprime": ((7, 5), (1, 1), 0),
    "unequal": ((1, 5), (99, 1), 0),
    "fixed": ((1,), (3,), 1),
    "triple": ((77, 55, 35), (1, 1, 1), 0),
}


def table(name, labels, rows):
    with (ROOT/name).open("w") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(labels.split())
        writer.writerows(rows)


def unit(rng, n, d):
    a = rng.normal(size=(n, d))
    return a/np.linalg.norm(a, axis=1, keepdims=True)


def conjugate(a):
    b = a.copy()
    b[..., 1:] *= -1
    return b


def mul(a, b):
    # Real and complex numbers occupy the corresponding subalgebras of H.
    ar, av = a[..., :1], a[..., 1:]
    br, bv = b[..., :1], b[..., 1:]
    return np.concatenate((ar*br-(av*bv).sum(axis=-1, keepdims=True),
                           ar*bv + br*av + np.cross(av, bv)), axis=-1)


def ball(a):
    x, y = a[:, 0], a[:, 1]
    return np.column_stack(((x*x-y*y).sum(axis=-1), 2*mul(x, conjugate(y))))


def amplitudes():
    rng = np.random.default_rng(SEED)
    rows = []
    n = 4096
    for d in (1, 2, 4):
        def sample(k):
            z = unit(rng, n, k*d).reshape(n, k, d)
            return np.pad(z, ((0, 0), (0, 0), (0, 4-d)))
        a, b, c, gauge = (sample(k) for k in (2, 2, 2, 1))
        def prob(x, y):
            return (mul(conjugate(x), y).sum(axis=1)**2).sum(axis=1)
        def read(u, v):
            return (1+(u*v).sum(axis=1))/2
        x, y, z = map(ball, (a, b, c))
        rephased = mul(a, gauge)
        wrong = (mul(a, b).sum(axis=1)**2).sum(axis=1)
        errors = [np.max(abs(np.linalg.norm(x, axis=1)-1)),
                  np.max(abs(prob(a, b)-read(x, y))),
                  np.max(abs(ball(rephased)-x)), np.max(abs(prob(rephased, b)-prob(a, b))),
                  np.max(abs(read(.37*x+.63*z, y) - (.37*prob(a, b)+.63*prob(c, b))))]
        broken = np.max(abs(wrong-prob(a, b)))
        left = np.max(abs(ball(mul(gauge, a))-x))
        assert max(errors) < 1e-12 and (broken > .1 if d>1 else broken < 1e-12)
        assert left > .1 if d == 4 else left < 1e-12
        rows.append([d, d+1, n, *errors, broken, left])
    table("amplitudes.csv", "field_reals ball_dim samples norm matched right_ray right_probability "
          "mixture broken_conjugation left_ray_change", rows)


def spectrum(case):
    freq, nums, fixed = case
    z = sum(nums)+fixed
    return np.array(freq), np.array(nums)/z, fixed/z


def path(case, angles):
    # Rotate both coordinates of each plane separately.
    k, weights, c = spectrum(case)
    a = np.outer(angles, k)
    z = np.stack((np.cos(a), np.sin(a)), axis=2)*np.sqrt(weights)[None, :, None]
    points = z.reshape(len(a), -1)
    if c:
        points = np.column_stack((points, np.full(len(a), np.sqrt(c))))
    return points


def signed(case, angles):
    p = path(case, angles)
    return p @ path(case, [0])[0]


def exact_moment(case, order):
    # Integrate exactly by taking the constant coefficient of a Laurent polynomial.
    freq, nums, fixed = case
    z = sum(nums)+fixed
    atoms = [(0, 2*fixed)] + [(s*k, a) for k,a in zip(freq, nums) for s in (-1, 1)]
    numerator = sum(prod(x[1] for x in t) for t in product(atoms, repeat=order)
                    if sum(x[0] for x in t)==0)
    return Fraction(numerator, (2*z)**order)


def calibrate():
    rng = np.random.default_rng(SEED+1)
    records = []
    for label, case in CASES.items():
        k, weights, c = spectrum(case)
        exact = [exact_moment(case, power) for power in (1, 2, 4)]
        dim = 2*len(k) + (c>0)
        gram = np.zeros((dim, dim))
        for i, freq in enumerate(k):
            gram[2*i, 2*i+1], gram[2*i+1, 2*i] = -freq, freq
        Q, _ = np.linalg.qr(rng.normal(size=(dim, dim)))
        G = Q @ gram @ Q.T
        start = Q @ path(case, [0])[0]
        angles = rng.uniform(0, TAU, 64)
        direct = path(case, angles)
        propagated = np.array([expm(t*G) @ start for t in angles])
        error = np.max(abs(propagated-direct@Q.T))
        assert error < TOL, (label, error)
        if label == "complex":
            north = Q[:, 1]
            assert north @ expm(-G*np.pi/2) @ start < -.999999
            assert north @ expm(G*np.pi/2) @ start > .999999
        for count in (int(k.max()), 4*int(k.max())+1, 1024):
            f = signed(case, TAU*np.arange(count)/count)
            measured = np.array([np.mean(f**power) for power in (1, 2, 4)])
            delta = np.max(abs(measured-np.array(exact, dtype=float)))
            if count > 4*k.max():
                assert delta < TOL
            else:
                assert delta > 1e-3
            records.append([label, dim, count, *map(str, exact), *measured, delta, error])
        if c == 0:
            m = len(k)
            limit = Fraction(3*(2*m-1), 8*m**3)
            assert exact[2] >= limit
            if label in ("complex", "coprime", "triple"):
                assert exact[2] == limit
    table("returns.csv", "clock transverse grid exact_mean exact_second exact_fourth "
          "grid_mean grid_second grid_fourth max_moment_error max_expm_error", records)


def focus(targets, moduli):
    # Choose the strongest target plane exactly, and the nearest grid in every other plane.
    m = len(moduli)
    length = prod(moduli)
    k = np.array([length//b for b in moduli])
    z = targets.reshape(-1, m, 2)
    theta = np.arctan2(z[:, :, 1], z[:, :, 0])
    j = np.linalg.norm(z, axis=2).argmax(axis=1)
    base = theta[np.arange(len(j)), j]/k[j]
    residues = np.rint((theta-np.outer(base, k))*np.array(moduli)/TAU).astype(int)
    # Brute finite search for a simultaneous grid point, independent of the existence proof.
    offsets = np.full(len(j), -1)
    for i in range(length):
        offsets[np.all((residues-i) % moduli == 0, axis=1)] = i
    assert min(offsets) >= 0
    return base + TAU*offsets/length


def support():
    rng = np.random.default_rng(SEED+2)
    records = []
    for label, moduli in (("complex", [5]), ("coprime", [5, 7]), ("triple", [5, 7, 11])):
        case = CASES[label]
        m = len(moduli)
        targets = np.vstack([np.eye(2*m), -np.eye(2*m), unit(rng, 2048, 2*m),
                             unit(rng, 256, 2*m)*1e-8 + np.eye(2*m)[0]])
        targets /= np.linalg.norm(targets, axis=1, keepdims=True)
        phase = focus(targets, moduli)
        achieved = np.sum(path(case, phase)*targets, axis=1)
        limit = 1/np.sqrt(m)
        assert abs(achieved.min()-limit) < TOL
        records.append([label, len(targets), limit, achieved.min(), achieved.mean()])
    table("target-check.csv", "clock targets guarantee minimum_constructed mean_constructed", records)

    bounds = []
    for label in ("complex", "low", "resonance", "coprime", "unequal"):
        case = CASES[label]
        for n in (48, 96, 192, 384):
            pts = path(case, TAU*np.arange(n)/n)
            hull = ConvexHull(pts)
            # Minimize the support of the sampled orbit via its oriented facets.
            normal, offsets = hull.equations[:, :-1], hull.equations[:, -1]
            lower = (-offsets/np.linalg.norm(normal, axis=1)).min()
            allowance = .5*(max(case[0])*np.pi/n)**2
            upper = min(lower+allowance, np.sqrt(spectrum(case)[1].min()))
            assert lower < upper+TOL
            if label in ("complex", "coprime"):
                assert abs(upper-1/np.sqrt(len(case[0]))) < TOL
            if label in ("low", "resonance") and n>=192:
                assert upper < 1/np.sqrt(2)
            bounds.append([label, n, lower, upper, allowance])
    table("coverage.csv", "clock grid lower_signed upper_signed interpolation_allowance", bounds)
    # An unused direction for two synchronized planes, and a negative fixed component.
    q = TAU*np.arange(4096)/4096
    assert np.max(abs(path(CASES["copy"],q) @ np.array([1.,0.,-1.,0.]))) < TOL
    assert np.max(abs(path(CASES["fixed"],q)[:, -1]-.5)) < TOL


def shots():
    rng = np.random.default_rng(SEED+3)
    n = 2**17
    band = np.sqrt(2*np.log(2*24/.01)/n)
    out = []
    for key in ("complex", "coprime", "triple", "low", "resonance"):
        case = CASES[key]
        dim = 2*len(case[0])
        for style in ("clock", "uniform"):
            f = (signed(case, TAU*rng.random(n)) if style=="clock" else unit(rng,n,dim)[:, 0])
            # Four independent records with the same controls in one block.
            raw = np.where(rng.random((n,4)) < (1+f[:,None])/2, 1, -1)
            for k in (2,4):
                expected = float(exact_moment(case, k)) if style=="clock" else (
                    1/dim if k==2 else 3/(dim*(dim+2)))
                result = raw[:, :k].prod(axis=1).mean()
                out.append([key, style, n, k, expected, result, abs(result-expected), band])
                assert abs(result-expected) < band
    assert len(out) <= 24
    table("blocks.csv", "clock preparation blocks order prediction estimate error band", out)


if __name__ == "__main__":
    amplitudes()
    calibrate()
    support()
    shots()
    print("All field, rotation, support, moment and block checks passed.")
