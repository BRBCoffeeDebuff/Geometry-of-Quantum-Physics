"""27Z. Fixed endpoint, arbitrary phase paths and random interruption."""
from itertools import combinations, permutations, product
from math import ceil, log, sqrt
import numpy as np
from numpy.polynomial.legendre import leggauss
from edges import CASES, encode
from join import save

PI = np.pi
TOL = 1.e-9
SIGN = np.array([1., -1., 1., -1.])
TARGET = -1j*SIGN
WEIGHTS = {"flat": CASES["flat"], "asymmetric": CASES["asymmetric"],
           "tilt": CASES["tilt"], "missing": (0., 1/3, 1/3, 1/3),
           "faint": (.001, .26, .33, .409), "two_small": (.04, .05, .46, .45),
           "unequal": (.08, .2, .3, .42)}
# Independent physical addresses of the four components in each of four inputs.
ADDR = np.array([[[f ^ x, f ^ y, f ^ s] for f in range(4)]
                 for s, (x, y) in enumerate([(0, 0), (3, 2), (1, 3), (2, 1)])])
IJK = np.indices((4, 4, 4)).reshape(3, -1).T
# Map a physical phase setting to its value on each occupied basis string.
DESIGN = np.eye(4)[ADDR].reshape(16, 12)
ALL = np.eye(4)[IJK].reshape(64, 12)
assert np.linalg.matrix_rank(DESIGN) == 10


def cut(r, n):
    return min((p*(1-p), sub) for sub in combinations(range(4), n)
               for p in [sum(r[i] for i in sub)])


def bounds(r, cap, eps=0.):
    a, b = cut(r, 1)[0], cut(r, 2)[0]
    return 4*a, (PI-eps+.5*np.sin(2*eps))*min(4*a, 2*b)/cap


def enumeration():
    out = []
    # Mod out by common shifts. All vectors of range at most 4.
    n = np.array([row for row in product(range(5), repeat=4) if min(row) == 0])
    dif = abs(n[:, :, None]-n[:, None, :])
    for name, weights in WEIGHTS.items():
        for r in sorted(set(permutations(weights))):
            a, b = cut(r, 1)[0], cut(r, 2)[0]
            costs = .5*np.einsum("kij,i,j->k", dif, r, r)
            best = [costs[n.sum(axis=1)%4 == t].min() for t in range(4)]
            assert np.allclose(best, [0, a, min(2*a, b), a], atol=TOL, rtol=0)
            total = min(2*(best[t]+best[(t+2)%4]) for t in range(4))
            assert abs(total-min(4*a, 2*b)) < TOL
            out.append(dict(case=name, permutation=" ".join(format(x, ".12g") for x in r),
                            vectors=len(n), w1=a, w2=b, residue1=best[1],
                            residue2=best[2], residue3=best[3], minimum_sum=total))
    print("Integer lifts", len(n), "weight permutations", len(out))
    save("winding-integers", out)


def generator(r, kind):
    if kind == "pair":
        mask = -np.ones(4)
        mask[list(cut(r, 2)[1])] = 1
        return PI*np.outer([1., 0., -1., 0.], mask)
    if kind == "joint":
        return -.5*PI*np.outer(SIGN, np.ones(4))
    mask = np.ones(4)
    mask[cut(r, 1)[1][0]] = -3
    return -.5*PI*np.outer(SIGN, mask)


def settings(r, kind):
    if kind == "joint":
        return -.5*PI*SIGN[IJK[:, 0] ^ IJK[:, 1]], np.nan
    desired = generator(r, kind)
    controls = np.linalg.lstsq(DESIGN, desired.ravel(), rcond=1.e-12)[0]
    assert np.max(abs(DESIGN @ controls-desired.ravel())) < TOL
    return ALL @ controls, controls


def history(v, fields, x):
    # Advance all 64 amplitudes, then project onto all four code columns.
    unitary = np.exp(1j*np.outer(x, fields))
    m = np.einsum("is,ti,ik->tsk", v.conj(), unitary, v, optimize=True)
    losses = 1-np.sum(abs(m)**2, axis=1)
    return losses, m


def law(r, kind, x):
    raw = np.exp(1j*np.outer(x, generator(r, kind))).reshape(-1, 4, 4)
    return 1-abs(raw @ np.array(r))**2


# Row phase argument, beginning and end of the moving part, fraction of swing.
RUNS = {"single": ("single", 1/6, 5/6, 1.), "pair": ("pair", 1/6, 5/6, 1.),
        "backwards": ("single", 0., 2/3, -1.), "alias": ("single", .28, .405, 1.),
        "three_turns": ("pair", 0., 1., 3.), "nonmonotone": ("single", 0., 1., 1.),
        "inexact": ("pair", 1/6, 5/6, 11/12), "joint": ("joint", 0., 1., 1.),
        "stationary": ("single", 0., 1., 0.)}


def fraction(t, name):
    _, lo, hi, factor = RUNS[name]
    z = np.clip((t-lo)/(hi-lo), 0., 1.)
    if name == "nonmonotone":
        z += 1.3*np.sin(2*PI*z)/(2*PI)
    return factor*z


def experiment():
    summary, traces, settings_table, refinements = [], [], [], []
    for label, r in WEIGHTS.items():
        v = encode(r, True)[0].reshape(4, -1).T
        for name, (kind, lo, hi, factor) in RUNS.items():
            h, controls = settings(r, kind)
            if name in ("single", "pair"):
                for i, val in enumerate(controls):
                    settings_table.append(dict(case=label, path=name, register="ABC"[i//4],
                                               symbol=i%4, phase_pi=val/PI))
            lagrange = 2.3 if name == "nonmonotone" else 1.
            # Time units chosen so tau=1. Joint and stationary have no relative motion.
            speed = np.ptp(h[np.ravel_multi_index(ADDR.transpose(2, 0, 1), (4, 4, 4))],
                           axis=1).max()*abs(factor)*lagrange/(hi-lo)
            eps = PI/12 if name == "inexact" else 0.
            nodes, weights = leggauss(64)
            times = np.r_[0., lo+(hi-lo)*(nodes+1)/2, 1.]
            wt = np.r_[lo, (hi-lo)*weights/2, 1-hi]
            x = fraction(times, name)
            leak, out = history(v, h, x)
            discrep = abs(leak-law(r, kind, x)).max()
            assert discrep < TOL
            mean = wt @ leak.mean(axis=1)
            end = abs(np.vdot(TARGET, np.diag(out[-1]))/4)**2
            if name == "stationary":
                assert end < TOL
            elif name == "inexact":
                actual = generator(r, kind)
                assert abs(np.max(abs((1-factor)*actual))-eps) < TOL
            else:
                assert abs(end-1) < TOL
            sample = np.linspace(0., 1., 241)
            curved, _ = history(v, h, fraction(sample, name))
            coarse_peak = curved.max()
            # The scheduled grid can miss a crossing. Check a known additional
            # time in each explicit control without changing the recorded grid.
            audit_t = lo+(hi-lo)*.5/abs(factor) if factor else lo
            event, _ = history(v, h, fraction(np.array([audit_t]), name))
            peak = max(coarse_peak, event.max())
            # Score all four labels. Also report a reference that follows the control.
            moving = np.exp(1j*h*fraction(np.array([.47]), name)[0])[:, None]*v
            tracking_loss = 1.-np.linalg.norm(moving.conj().T @ moving)**2/4
            assert abs(tracking_loss) < TOL
            for j, t in enumerate(sample):
                if label in ("flat", "faint", "asymmetric") and name != "stationary":
                    traces.append(dict(case=label, path=name, time=t,
                                       input0=curved[j, 0], input1=curved[j, 1],
                                       input2=curved[j, 2], input3=curved[j, 3],
                                       average=curved[j].mean()))
            if name == "alias":
                assert abs(curved[::60]).max() < TOL
            if name in ("joint", "stationary"):
                assert abs(mean) < TOL
                lower, minpeak = "", ""
            else:
                minpeak, lower = bounds(r, speed, eps)
                assert mean >= lower-TOL and peak >= minpeak-TOL, (label, name, peak, minpeak, mean, lower)
                if name == "single":
                    assert abs(peak-minpeak) < TOL
                if name in ("pair", "single"):
                    expected = cut(r, 2)[0] if kind == "pair" else 2*cut(r, 1)[0]
                    assert abs(mean-expected*(hi-lo)) < TOL
            summary.append(dict(case=label, path=name, speed_duration_pi=speed/PI,
                                end_score=end, sampled_peak=coarse_peak, augmented_peak=peak, min_peak=minpeak, pooled=mean,
                                pooled_floor=lower, moving_projection=tracking_loss, discrepancy=discrep))
            for n in (8, 32, 128, 512, 2048):
                t = (np.arange(n)+.5)/n
                val = law(r, kind, fraction(t, name)).mean()
                refinements.append(dict(case=label, path=name, intervals=n,
                                        midpoint=val, integral=mean, error=abs(val-mean)))
            assert abs(val-mean) < 1.e-5
    for label in WEIGHTS:
        feasible = [x for x in summary if x["case"] == label and x["path"] in ("pair", "single")]
        assert abs(min(x["pooled"] for x in feasible)-feasible[0]["pooled_floor"]) < TOL
    print("Paths", len(summary), max(row["discrepancy"] for row in summary),
          max(x["error"] for x in refinements if x["intervals"] == 2048))
    save("winding-stops", summary)
    save("winding-settings", settings_table)
    save("winding-scan", traces)
    save("winding-grid", refinements)


def instrument():
    lower = bounds(WEIGHTS["flat"], 3*PI, PI/12)[1]
    gap = lower*.92*.96
    n = ceil((sqrt(log(100))+sqrt(log(20)))**2/(gap-.04)**2)
    rows = []
    for name, p in (("joint", 0.), ("single", .25), ("pair", 1/6), ("local_floor", lower)):
        leak = .92*(.02+.96*p)
        rows.append(dict(model=name, ideal=p, leak=leak, retained=.92-leak, failed=.08))
    save("winding-readout", rows)
    print("Lower", lower, "gap", gap, "n", n, "reject below", gap-.02-sqrt(log(100)/n))


if __name__ == "__main__":
    enumeration()
    experiment()
    instrument()
