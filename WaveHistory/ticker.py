"""27Y. Exact angular speed vs one-erasure recovery for the 27X array."""
from itertools import combinations, permutations
from math import ceil, log, sqrt
import numpy as np
from scipy.linalg import expm, null_space
from edges import encode, CASES, recover, decoder
from join import save

TOL = 1.e-9
PI = np.pi
AXES = ([0, 2, 3, 1], [0, 3, 1, 2], [0, 1, 2, 3])
SIGNS = np.array([1., -1., 1., -1.])
CHECKS = {**CASES, "missing": (0., 1/3, 1/3, 1/3), "probe": (1/16, 5/16, 5/16, 5/16),
          "near": (1.e-10, .45, .2, .35-1.e-10), "two": (0., 0., .4, .6)}


def fidelity(r):
    return np.sum(np.sqrt(r))**2/len(r)


def error(r):
    return 0. if min(r) == 0 else 16./np.sum(1./np.asarray(r))


def floor(f):
    a = (max(0., sqrt(f)-sqrt(3*max(0., 1.-f))))**2/4
    return 16*a*(1-a)/(1+8*a)


def local(d):
    # A spanning set of Hermitians on a register, including identity.
    mats = []
    for i in range(d):
        for j in range(i, d):
            m = np.zeros((d, d), complex)
            m[i, j] = m[j, i] = 1
            mats.append(m)
            if i != j:
                n = m.copy()
                n[i, j], n[j, i] = 1j, -1j
                mats.append(n)
    return np.stack([np.kron(np.eye(d**j), np.kron(m, np.eye(d**(2-j))))
                     for j in range(3) for m in mats])


def realcol(v):
    return np.concatenate([v.real.ravel(), v.imag.ravel()])


def solve(v, g, basis, unbiased=False):
    # The two redundant constant directions are harmless to the SVD solver.
    lifted = basis @ v
    m = np.stack([realcol(b) for b in lifted], axis=1)
    y = realcol(v @ g)
    if unbiased:
        c = np.stack([realcol(v.conj().T @ b) for b in lifted], axis=1)
        z = realcol(g)
        x0 = np.linalg.lstsq(c, z, rcond=1.e-12)[0]
        if np.linalg.norm(c @ x0-z) > 1.e-8:
            return None
        n = null_space(c, rcond=1.e-12)
        x = x0+n @ np.linalg.lstsq(m @ n, y-m @ x0, rcond=1.e-12)[0]
    else:
        x = np.linalg.lstsq(m, y, rcond=1.e-12)[0]
    return np.einsum("a,aij->ij", x, basis)


def rate(v, h, g):
    d = len(g)
    a = h @ v-v @ g
    a -= v*(np.trace(v.conj().T @ a)/d).real
    comp = v.conj().T @ a
    leak = a-v @ comp
    return (np.linalg.norm(a)**2/d, np.linalg.norm(comp)**2/d,
            np.linalg.norm(leak)**2/d, np.linalg.norm(a, ord=2)**2)


def logical(d):
    ft = np.fft.fft(np.eye(d))/np.sqrt(d)
    slots = ft.conj().T @ np.diag(np.arange(d)-(d-1)/2) @ ft
    move = expm(-2j*PI/d*slots)
    assert np.linalg.norm(abs(move)-np.roll(np.eye(d), 1, axis=0)) < TOL
    if d == 3:
        return {"phase3": np.diag([1., 0., -1.]), "slots": slots}
    g = np.diag(SIGNS)
    return {"phase": g, "slots": slots, "spectrum": np.diag([-1.5, -.5, .5, 1.5]),
            "both": slots+g}


def independent():
    output = []
    for d in (3, 4):
        basis = local(d)
        for name, r in CHECKS.items():
            if len(r) != d:
                continue
            lam = error(r) if d == 4 else 1.
            tol = 1.e-7 if name == "near" else TOL
            for tag in (False, True):
                tensor, phases = encode(r, tag)
                v = tensor.reshape(d, -1).T
                bell = np.eye(d).ravel()/sqrt(d)
                for loss in (1, 2, 3):
                    decoded = recover(tensor, loss, decoder(loss, phases))
                    assert abs((bell @ decoded @ bell).real-fidelity(r)) < TOL
                for kind, g in logical(d).items():
                    diag = np.diag(np.diag(g))
                    weight = np.linalg.norm(diag)**2/d
                    off = np.linalg.norm(g-diag)**2/d
                    pred = off+lam*weight
                    h = solve(v, g, basis)
                    e, bias, leak, upper = rate(v, h, g)
                    assert max(abs(pred-e), abs(bias-off-lam**2*weight),
                               abs(leak-lam*(1-lam)*weight)) < tol
                    if kind == "phase":
                        assert abs(upper-lam) < tol
                    corrected = solve(v, g, basis, True)
                    forced = ""
                    if corrected is None:
                        assert lam > 1-1.e-12 or off > TOL
                    else:
                        assert lam < 1-1.e-12 and off < TOL
                        forced, bias2, leak2, worst2 = rate(v, corrected, g)
                        assert abs(forced-weight*lam/(1-lam)) < tol and bias2 < tol
                    output.append(dict(case=name, phase_tag=int(tag), target=kind, fidelity=fidelity(r),
                                       prediction=pred, optimized=e, discrepancy=abs(pred-e),
                                       projected_error=bias, leakage=leak, norm_squared=upper,
                                       exact_compression_cost=forced))
    save("ticker-solver", output)
    print("Hermitian generator fits", len(output), max(x["discrepancy"] for x in output))


def simplex(n=32):
    # Numerical minimization over the three nonconstant real characters of f.
    m = np.array([[1., 1., 1.], [-1., 1., -1.], [1., -1., -1.], [-1., -1., 1.]])
    rows = []
    for i in range(n+1):
        for j in range(n+1-i):
            for k in range(n+1-i-j):
                r = np.array([i, j, k, n-i-j-k])/n
                f = fidelity(r)
                a = np.sqrt(r)[:, None]*m
                x = np.linalg.lstsq(a, np.sqrt(r), rcond=1.e-13)[0]
                fit = np.linalg.norm(a @ x-np.sqrt(r))**2
                assert abs(fit-error(r)) < TOL and fit >= floor(f)-TOL
                rows.append(dict(i=i, j=j, k=k, ell=n-i-j-k, n=n, fidelity=f, fit=fit,
                                 predicted=error(r), envelope=floor(f)))
    save("ticker-grid", rows)
    print("Simplex", len(rows), min(row["fit"]-row["envelope"] for row in rows))
    for x in np.linspace(0., .25, 65):
        for r in set(permutations([x]+[(1-x)/3]*3)):
            assert abs(error(r)-floor(fidelity(r))) < TOL

def fields():
    labels = np.indices((4, 4, 4)).reshape(3, -1)
    local_terms = np.array([-SIGNS[np.asarray(ax)[z]] for ax, z in zip(AXES, labels)])
    independent = local_terms.sum(0)
    broken = independent-2*local_terms[0]
    joint = SIGNS[labels[0] ^ labels[1]]
    return independent, broken, joint


def echo(v, field, theta):
    # Full matrix propagation and reference projection.
    evo = expm(-1j*theta*np.diag(field)) @ v
    target = v @ expm(-1j*theta*np.diag(SIGNS))
    return abs(np.vdot(target, evo)/4)**2, np.linalg.norm(v.conj().T @ evo)**2/4


def times():
    prod, wrong, joint = fields()
    scans, steps = [], []
    for name in ("flat", "probe", "missing", "tilt"):
        r = CHECKS[name]
        a = r[0]
        for tag in (False, True):
            v = encode(r, tag)[0].reshape(4, -1).T
            modes = {"product": prod, "joint": joint, "wrong": wrong,
                     "best": ((1-4*a)/(1+8*a))*prod}
            if a != .25:
                modes["calibrated"] = prod/(1-4*a)
            for mode, diag in modes.items():
                for t in np.linspace(0., .5, 65):
                    theta = t*PI
                    observed, retained = echo(v, diag, theta)
                    terms = abs(v)**2*np.exp(-1j*theta*(diag[:, None]-SIGNS[None, :]))
                    assert abs(abs(terms.sum()/4)**2-observed) < TOL
                    if mode == "product":
                        assert abs(observed-(1-a+a*np.cos(4*theta))**2) < TOL
                        assert abs(retained-(1-4*a*(1-a)*np.sin(2*theta)**2)) < TOL
                    if mode == "joint":
                        assert abs(observed-1) < TOL
                    if mode == "wrong" and t == .5:
                        # A sign reversal adds a common minus sign at the last check.
                        assert abs(observed-1) < TOL
                    if name == "flat" and mode == "wrong" and t == .25:
                        assert abs(observed-.25) > .1
                    scans.append(dict(case=name, tag=int(tag), field=mode, angle_pi=t,
                                      echo=observed, in_code=retained, spectrum_width=np.ptp(diag)))
                if not tag:
                    exact = rate(v, np.diag(diag), np.diag(SIGNS))[0]
                    for k in (2, 4, 6, 8, 10, 12):
                        theta = 2.**(-k)
                        approx = (1-echo(v, diag, theta)[0])/theta**2
                        steps.append(dict(case=name, field=mode, step=theta, finite=approx, limit=exact,
                                          abs_error=abs(approx-exact)))
                    assert abs(approx-exact) < 2.e-5
    save("ticker-scan", scans)
    save("ticker-step", steps)
    print("Scans", len(scans), "max final-step error",
          max(row["abs_error"] for row in steps if row["step"] == 2**-12))
    rows = []
    for row in scans:
        if (row["case"] == "flat" and row["tag"] == 0 and row["angle_pi"] == .25
                and row["field"] in ("joint", "product")):
            hit = .92*(.02+.96*row["echo"])
            rows.append(dict(field=row["field"], ideal=row["echo"], returned=hit,
                             other=.92-hit, missing=.08))
    gap = rows[1]["returned"]-rows[0]["returned"]
    n = ceil((sqrt(log(100))+sqrt(log(20)))**2/(gap-.04)**2)
    save("ticker-readout", rows)
    print("Contrast", gap, "n", n, "cutoff", .02+sqrt(log(100)/n))


if __name__ == "__main__":
    independent()
    simplex()
    times()
