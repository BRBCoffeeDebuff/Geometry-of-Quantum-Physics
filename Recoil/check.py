"""28A. A finite receiver, independent sector propagation and count optimization."""
from itertools import product
import csv
from math import sqrt, cos, sin, pi, ceil, log
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh_tridiagonal

ROOT = Path(__file__).resolve().parent
TOL = 1.e-9


def save(stem, rows):
    with (ROOT/(stem+".csv")).open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({key:format(x, ".15g") if isinstance(x, (np.floating, float)) else x
                        for key, x in row.items()})


def stats(rho):
    p = np.diag(rho).real
    return .5*sum(abs(np.diff(np.r_[0., p, 0.]))), abs(np.trace(rho, offset=1))


def extremal(length, lam):
    site = (length-1)//2
    m = np.diag(np.full(length-1, lam/2), 1)
    m += m.T
    m[site, site] = 1.
    ev, v = np.linalg.eigh(m)
    return ev[-1], abs(v[:, -1])


def enumerate_rules():
    out = []
    curves = []
    adverse = []
    for length in range(1, 13):
        for lam in (0., .1, .5, 1., 2., 5., 20.):
            found = -np.inf
            # The two unambiguous end outcomes always identify their port.
            for signs in product((-1, 1), repeat=length-1):
                diagonal = -.5*np.diff((1,)+signs+(-1,))
                off = np.full(length-1, lam/2)
                val = eigh_tridiagonal(diagonal, off, eigvals_only=True,
                                        select="i", select_range=(length-1, length-1))[0]
                found = max(found, val)
            expected, v = extremal(length, lam)
            d, vis = stats(np.outer(v, v))
            assert max(abs(found-expected), abs(d+lam*vis-expected)) < TOL
            out.append(dict(length=length, weight=lam, rules=2**(length-1),
                            exhaustive=found, central=expected, error=abs(expected-found),
                            D=d, V=vis, optimizing_probabilities=" ".join(format(x, ".12g") for x in v*v)))
        sine = np.sqrt(2/(length+1))*np.sin(np.arange(1, length+1)*pi/(length+1))
        for lam in np.r_[0., np.geomspace(.01, 1.e4, 180), np.inf]:
            v = extremal(length, lam)[1] if np.isfinite(lam) else sine
            d, vis = stats(np.outer(v, v))
            assert d*d+vis*vis <= 1+TOL and vis <= cos(pi/(length+1))+TOL
            curves.append(dict(length=length, weight=lam, D=d, V=vis, success=(1+d)/2,
                               return_max=(1+vis)/2))
        for case in ("sine", "scrambled", "dephased", "holes", "tilted"):
            v = sine * np.exp(1j*.91*np.arange(length)**2) if case == "scrambled" else sine
            if case == "holes":
                v = v.copy()
                v[1::2] = 0.
                v /= np.linalg.norm(v)
            if case == "tilted":
                v = np.arange(1., length+1)
                v /= np.linalg.norm(v)
            rho = np.outer(v, v.conj())
            if case == "dephased":
                rho = np.diag(v*v)
            d, vis = stats(rho)
            assert d+vis <= extremal(length, 1.)[0]+TOL
            adverse.append(dict(length=length, case=case, D=d, peak=max(abs(v)**2), V=vis,
                                score=d+vis, limit=extremal(length, 1.)[0]))
    save("rules", out)
    save("curve", curves)
    save("probes", adverse)
    print("Rules", len(out), sum(row["rules"] for row in out), max(row["error"] for row in out))


def evolve(h, start, duration, method="DOP853", tol=2.e-12):
    shape = start.shape
    def rhs(s, v):
        return (-1j*duration*h(s) @ v.reshape(shape)).ravel()
    sol = solve_ivp(rhs, (0, 1), start.ravel().astype(complex), method=method,
                    atol=tol*.05, rtol=tol)
    assert sol.success
    return sol.y[:, -1].reshape(shape)


def setup(p, x, scale, imbalance):
    branch = np.array([x/(x+p), (1-x)/(2-x-p)])
    def bare(s):
        mat = np.diag([-.2+1.4*s*s*(3-2*s), *branch])
        mat[0, 1:] = mat[1:, 0] = scale*.4*sin(pi*s)**2*np.array([1., imbalance])/sqrt(2.)
        return mat
    return bare


def physical(bare, length, bosonic=False):
    # Full fixed-energy sector, including unused states. Each state lists
    # (column, source occupation, receiver 1 occupation, receiver 2 occupation).
    basis = [(c, s, j, length-s-j)
             for c in range(3) for s in range(2) for j in range(length-s+1)]
    size = len(basis)
    matrices = np.zeros((3, size, size))
    for pos, (c, source, first, second) in enumerate(basis):
        matrices[c, pos, pos] = 1.
    interactions = np.zeros((2, size, size))
    for origin, (c, source, first, second) in enumerate(basis):
        if c == 0 and source == 1:
            for arm in (1, 2):
                target = basis.index((arm, 0, first+int(arm == 1), second+int(arm == 2)))
                weight = sqrt(1+(first if arm == 1 else second)) if bosonic else 1.
                interactions[arm-1, origin, target] = weight
                interactions[arm-1, target, origin] = weight
    def forward(s):
        m = bare(s)
        return np.einsum("i,ijk->jk", np.diag(m), matrices) + np.einsum("i,ijk->jk", m[0, 1:], interactions)
    def reset(s):
        return -np.kron(bare(1-s), np.eye(2*length+1))
    return forward, reset, np.array(basis)


def reports(v, u):
    # Reference only, including the deliberately changed oscillator case.
    # See bright.py for its actual count and coherent distinguishabilities.
    # The two shifted receiver states in a common final total-number sector.
    a, b = np.r_[0., v], np.r_[v, 0.]
    diff = np.outer(a, a.conj())-np.outer(b, b.conj())
    d = sum(abs(diff.diagonal()))/2
    helstrom = sum(abs(np.linalg.eigvalsh(diff)))/2
    q = abs(u[:, 0])**2
    return d, helstrom, [q[0]**2+np.linalg.norm(q[1]*np.exp(1j*phase)*a+q[2]*b)**2
                         for phase in (0., pi)]


def sweep():
    # p, x, duration, link scale, second link factor, L, oscillator matrix elements
    cases = {"tie": (.7,.7,128,1.,1.,2,False), "short": (.7,.7,8,1.,1.,2,False),
             "medium": (.7,.7,32,1.,1.,2,False), "near": (.7,.695,32,1.,1.,2,False),
             "clear": (.7,.3,32,1.,1.,2,False), "off": (.7,.7,32,0.,1.,2,False),
             "unequal": (.7,.7,32,1.,.8,2,False), "three": (.7,.7,32,1.,1.,3,False),
             "number": (.7,.7,128,1.,1.,1,False), "bosonic": (.7,.7,32,1.,1.,2,True)}
    runs, detail = [], []
    for key, (p, x, duration, scale, asym, length, bosonic) in cases.items():
        bare = setup(p, x, scale, asym)
        u = evolve(bare, np.eye(3), duration, "RK45", 3.e-12)
        q = abs(u[:, 0])**2
        v = np.ones(length)/sqrt(length) if length < 3 else extremal(3, 1.)[1]
        d, helstrom, predictions = reports(v, u)
        h, reset, states = physical(bare, length, bosonic)
        c, source, first, second = states.T
        initial = np.zeros(len(states))
        initial[(c == 0) & (source == 1)] = v
        turn = evolve(h, initial, duration)
        loose = evolve(h, initial, duration, tol=1.e-8)
        if key == "tie":
            refine = []
            for tol in (1.e-6, 1.e-8, 1.e-10, 1.e-12, 5.e-14):
                test = evolve(h, initial, duration, tol=tol)
                revise = evolve(reset, test, duration, tol=tol)
                refine.append(dict(tolerance=tol, norm_error=abs(np.linalg.norm(test)-1),
                                   forward_distance=np.linalg.norm(test-turn),
                                   return_error=abs(sum(abs(revise[c==0])**2)-predictions[0])))
            assert refine[-1]["return_error"] < 1.e-8
            save("convergence", refine)
        terminal = [evolve(reset, turn*np.exp(1j*angle*(c == 1)), duration)
                    for angle in (0., pi)]
        inverse = evolve(lambda s: -h(1-s), turn, duration)
        for vec in (turn, *terminal, inverse):
            assert abs(np.linalg.norm(vec)-1) < 1.e-8
        assert np.linalg.norm(inverse-initial) < 1.e-8
        assert (source+first+second == length).all()
        born = abs(turn)**2
        center = [np.linalg.norm(z[c == 0])**2 for z in terminal]
        actual = np.array([sum(born[c == i]) for i in range(3)])
        charge = np.array([state @ (born-abs(initial)**2) for state in (source, first, second)])
        assert np.max(abs(charge-[-sum(actual[1:]), actual[1], actual[2]])) < 1.e-8
        for z in terminal:
            for level in range(length+1):
                for state in (source, first, second):
                    mask = state == level
                    assert abs(sum(born[mask])-sum(abs(z[mask])**2)) < 1.e-8
        discrepancy = max(abs(q-actual).max(), np.max(abs(np.array(predictions)-center)))
        if not bosonic:
            assert discrepancy < 1.e-8
        else:
            assert discrepancy > .01
        for i, (col, src, n1, n2) in enumerate(states):
            detail.append(dict(case=key, column=col, source=src, first=n1, second=n2,
                               before=initial[i]**2, forward=born[i], reset_zero=abs(terminal[0][i])**2,
                               reset_pi=abs(terminal[1][i])**2, inverse=abs(inverse[i])**2))
        record = dict(case=key, p=p, X=x, T=duration, L=length, scale=scale, ratio=asym,
                      q0=actual[0], q1=actual[1], q2=actual[2], debit=-charge[0],
                      deposit1=charge[1], deposit2=charge[2], C0=center[0], Cpi=center[1],
                      contrast=center[0]-center[1], D_equal_prior=d, coherent_equal_prior=helstrom,
                      shift_model_error=discrepancy, refinement=np.linalg.norm(turn-loose),
                      inverse_error=np.linalg.norm(inverse-initial))
        runs.append(record)
        print(key, np.round(actual, 7), np.round(center, 7), "%.3g" % discrepancy)
    save("sweep", runs)
    save("sector", detail)
    return runs[0]

def primary(tie):
    b = tie["q1"]+tie["q2"]
    assert abs(tie["q1"]-tie["q2"]) < TOL
    counts = np.diag([-1., -1., 1.])
    shifts = [np.array([0., 1., 1.])/sqrt(2), np.array([1., 1., 0.])/sqrt(2)]
    hel = np.linalg.eigh(np.outer(shifts[0], shifts[0])-np.outer(shifts[1], shifts[1]))
    coherent = 2*np.outer(hel[1][:, -1], hel[1][:, -1])-np.eye(3)
    rows = []
    responses = []
    for name, measurement in (("occupations", counts), ("coherent", coherent)):
        assert np.linalg.norm(measurement @ measurement-np.eye(3)) < TOL
        cond = [(1+x @ measurement @ x)/2 for x in shifts]
        right = tie["q1"]*cond[0]+tie["q2"]*(1-cond[1])
        wrong = b-right
        d = right-wrong
        predicted = b*(.5 if name == "occupations" else sqrt(3.)/2)
        assert abs(d-predicted) < TOL
        for i, row in enumerate(measurement):
            responses.append(dict(reader=name, k=i, col0=row[0], col1=row[1], col2=row[2]))
        hit = .92*(.98*right+.02*wrong)
        error = .92*(.98*wrong+.02*right)
        rows.append(dict(reader=name, setting="port", ideal_plus=right, ideal_other=wrong, plus=hit,
                         other=error, neutral=.92*tie["q0"], missed=.08, mean=hit-error))
        for col, label in (("C0", "zero"), ("Cpi", "pi")):
            prob = tie[col]
            hit = .92*(.02+.96*prob)
            rows.append(dict(reader=name, setting=label, ideal_plus=prob, ideal_other=1-prob,
                             plus=hit, other=.92-hit, neutral=0., missed=.08, mean=hit))
        w = rows[-3]["mean"]+rows[-2]["mean"]-rows[-1]["mean"]
        assert abs(w-.92*.96*(predicted+.5*b*b)) < TOL
        print(name, w)
    for row in rows:
        assert abs(sum(row[key] for key in ("plus", "other", "neutral", "missed"))-1) < TOL
    ceiling = .92*.96*extremal(2, 1.)[0]
    n = ceil(3*(sqrt(log(100))+sqrt(log(20)))**2/(w-ceiling-.03)**2)
    print("Ceiling", ceiling, "gap", w-ceiling, "n", n, "reject above", ceiling+.015+sqrt(3*log(100)/n))
    save("readout", rows)
    save("operators", responses)


if __name__ == "__main__":
    enumerate_rules()
    primary(sweep())
