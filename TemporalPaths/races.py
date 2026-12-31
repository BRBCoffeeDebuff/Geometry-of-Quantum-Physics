"""Test the marked-arrival characterization against finite deterministic types and LPs."""
import csv
import itertools as it
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csc_matrix

HERE = Path(__file__).resolve().parent
CELLS = [(0, 2), (0, 3), (1, 2), (1, 3)]  # A0,A1,B0,B1 are indexed 0,1,2,3
TARGET = np.array([0, 1, 1, 0])
TIMES = {2: [0, 0], 3: [0, 0, np.inf], 5: [0, 0, 1, 1, np.inf]}
SEED = 190018


def generate(times, first):
    """Independent finite simulator. Assign any mark to each local setting."""
    tables = set()
    for proposal in it.product(range(len(times)), repeat=4):
        for rank in it.permutations(range(4)):
            keys = [(times[m] if first else 0, r) for m, r in zip(proposal, rank)]
            tables.add(tuple(proposal[i if keys[i] < keys[j] else j] for i, j in CELLS))
    return sorted(tables)


def margins(p, times):
    """Signed surplus. Nonnegative means feasible in the candidate theorem."""
    overlap = np.minimum(p[0] + p[3], p[1] + p[2])
    return np.array([overlap[times <= t].sum() - p[:, times <= t].sum(1).max()
                     for t in np.unique(times)])


def fit(columns, p):
    """Can mixing deterministic responses produce every observed cell?"""
    result = linprog(np.zeros(columns.shape[1]), A_eq=columns, b_eq=p.ravel(),
                     method="highs", options={"primal_feasibility_tolerance": 1e-9,
                                              "dual_feasibility_tolerance": 1e-9})
    if result.status == 2:
        return False, 0.
    if not result.success:
        raise RuntimeError(result.message)
    residual = max(abs(columns @ result.x - p.ravel()).max(),
                   abs(result.x.sum() - 1), -result.x.min())
    assert residual < 1e-8
    return True, residual


def fringe(v, eta=1., late_v=0., miss=False):
    p = np.zeros((4, 5))
    a = (-1.) ** TARGET
    p[:, :2] = eta * (1 + np.outer(a, [v, -v])) / 2
    if miss:
        p[:, 4] = 1 - eta
    else:
        p[:, 2:4] = (1 - eta) * (1 + np.outer(a, [late_v, -late_v])) / 2
    return p


CASES = {"parity": fringe(1), "limit": fringe(.5), "below": fringe(.4999),
         "above": fringe(.5001), "hidden_miss": fringe(1, .5, miss=True),
         "early_only": fringe(1, .25), "phase_step": fringe(1, .5, -1),
         "lossy_limit": fringe(.5, .125, miss=True),
         "no_fringe": fringe(0, .5), "empty": fringe(0, 0, miss=True)}


def instances(k, tables):
    if k == 3:
        pairs = [np.bincount(i, minlength=k)/2
                 for i in it.combinations_with_replacement(range(k), 2)]
        for i, p in enumerate(it.product(pairs, repeat=4)):
            yield "half_grid", i, np.array(p)
    if k == 5:
        rng = np.random.default_rng(SEED)
        for i in range(192):
            yield "arbitrary", i, rng.dirichlet(np.full(k, [.15, 1, 8][i % 3]), 4)
        for i in range(96):
            n = 1 + i % 12
            rows = rng.choice(len(tables), n, replace=False)
            w = rng.dirichlet(np.ones(n))
            yield "synthesized", i, np.tensordot(w, np.eye(k)[tables[rows]], axes=1)
        for key, p in CASES.items():
            yield "control", key, p


def run():
    with (HERE / "feasibility.csv").open("w") as a, (HERE / "controls.csv").open("w") as b:
        counts = csv.writer(a, lineterminator="\n")
        examples = csv.writer(b, lineterminator="\n")
        counts.writerow(["records", "order", "test", "trials", "feasible", "disagreements",
                         "max_lp_residual"])
        examples.writerow(["case", "cell", "early_plus", "early_minus", "late_plus",
                           "late_minus", "miss", "early_margin", "finite_margin",
                           "total_margin", "hidden_lp", "first_lp"])
        lp_examples = {}
        for k, ts in TIMES.items():
            times = np.array(ts)
            for first, name in enumerate(["hidden", "first"]):
                tables = np.array(generate(times, first))
                valid = set(map(tuple, tables))
                columns = csc_matrix(np.eye(k)[tables].reshape(len(tables), -1).T)
                if k == 2:
                    assert len(valid) == 14
                    assert (tables == TARGET).sum(1).max() == 3
                if first:
                    for t in np.unique(times)[:-1]:
                        active = times[tables] <= t
                        for flip in (False, True):
                            decoded = (tables % 2) ^ (flip & (times[tables] == 1))
                            correct = ((decoded == TARGET) & active).sum(1)
                            assert np.all(4 * correct <= 3 * active.sum(1))
                idx = 0 if first else -1
                for table in it.product(range(k), repeat=4):
                    predicted = margins(np.eye(k)[list(table)], times)[idx:].min() >= 0
                    assert predicted == (table in valid), (name, table)
                counts.writerow([k, name, "deterministic", k**4, len(valid), 0, ""])
                for task, group in it.groupby(instances(k, tables), key=lambda t: t[0]):
                    yes = n = 0
                    worst = 0.
                    for _, key, p in group:
                        assert np.allclose(p.sum(1), 1, atol=1e-13, rtol=0) and p.min() >= 0
                        delta = margins(p, times)
                        predicted = delta[idx:].min() >= -1e-12
                        ok, err = fit(columns, p)
                        assert ok == predicted, (task, key, name, delta, p)
                        if task == "synthesized":
                            assert ok
                        if task == "control":
                            lp_examples[key, name] = ok
                        n += 1
                        yes += int(ok)
                        worst = max(worst, err)
                    counts.writerow([k, name, task, n, yes, 0, f"{worst:.3e}"])
        for key, p in CASES.items():
            for i, row in enumerate(p):
                examples.writerow([key, f"{i:02b}", *row,
                                   *(f"{d:.9g}" for d in margins(p, np.array(TIMES[5]))),
                                   int(lp_examples[key, "hidden"]), int(lp_examples[key, "first"])])
        assert lp_examples["hidden_miss", "hidden"] and not lp_examples["hidden_miss", "first"]
        assert lp_examples["early_only", "hidden"] and not lp_examples["early_only", "first"]
        assert not lp_examples["phase_step", "hidden"]
    print((HERE / "feasibility.csv").read_text(), end="")


if __name__ == "__main__":
    run()
