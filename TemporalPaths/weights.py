"""Note 20. Geometry, threshold tags and analyzer controls."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
SETTINGS = np.array([[.25, .65, .10], [.25, .10, .65],
                     [.25, .45, .30], [.25, .30, .45]])
LABELS = ["own", "rivals", "rivals_flip10"]
SIZES = [2**14, 2**17, 2**20]
SEED = 200019
SIMPLEX = np.eye(3)
XY = np.array([[.5, np.sqrt(3)/2], [1, 0], [0, 0]])


def clip(poly, normal, offset=0.):
    """Intersect a convex polygon in barycentric coordinates with n.x >= offset."""
    vertices = []
    for a, b in zip(poly, np.roll(poly, -1, axis=0)):
        sa, sb = normal @ a - offset, normal @ b - offset
        if sa >= 0:
            vertices.append(a)
        if (sa < 0) != (sb < 0):
            vertices.append(a + sa/(sa-sb)*(b-a))
    return np.asarray(vertices).reshape(-1, 3)


def area(poly):
    """Shoelace in coordinates X1,X2 divided by area of full simplex, 1/2."""
    x, y = poly[:, :2].T
    return abs(x @ np.roll(y, -1) - y @ np.roll(x, -1))


def winning(p):
    # Intersect directly using pairwise linear inequalities on the shares.
    a, b, c = SIMPLEX / p[:, None]
    return clip(clip(SIMPLEX, b-a), c-a)


def geometric(p):
    win = winning(p)
    local = area(clip(win, -SIMPLEX[0], -.1))
    rival = area(clip(win, SIMPLEX[1]-SIMPLEX[2]))
    return np.array([local, rival, .8*rival + .1*area(win)])


def formula(p):
    a, b, c = p
    assert a > .1
    overlap = a/(1+abs(b-c))
    local = a*(1-(1-.1/a)**2)
    rival = a-overlap/2 if b > c else overlap/2
    return np.array([local, rival, .8*rival + .1*a])


def sample(p, n, rng):
    # Sorted uniform spacings. Each triangle of rearranged cuts has constant density.
    x, y = np.sort(rng.random((n, 2)), axis=1).T
    shares = np.stack((x, y-x, 1-y), axis=1)
    win = np.argmin(shares/p, axis=1) == 0
    tag = shares[:, 1] > shares[:, 2]
    noisy = tag ^ (rng.random(n) < .10)
    return [np.count_nonzero(win & mark) for mark in (x < .1, tag, noisy)]


def test_marks():
    rng = np.random.default_rng(SEED)
    ntests = len(SETTINGS) * len(LABELS) * len(SIZES)
    with (ROOT / "tags.csv").open("w") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["p1", "p2", "p3", "N", "tag", "formula", "area", "events", "fraction",
                    "abs_mc_error", "simultaneous_radius"])
        max_area = max_ratio = 0.
        for p in SETTINGS:
            exact, reference = formula(p), geometric(p)
            max_area = max(max_area, np.max(abs(exact-reference)))
            for n in SIZES:
                radius = np.sqrt(np.log(2*ntests/.01)/(2*n))
                for tag, goal, shape, count in zip(LABELS, exact, reference, sample(p, n, rng)):
                    error = abs(count/n-goal)
                    max_ratio = max(max_ratio, error/radius)
                    w.writerow([*p, n, tag, goal, shape, count, count/n, error, radius])
    print("largest area discrepancy", max_area, "largest fraction of simultaneous band", max_ratio)
    assert max_area < 1e-12 and max_ratio <= 1


def test_measurements():
    ket = np.array([1., 0.])
    rho = np.outer(ket, ket)
    theta = np.pi/3
    binary = np.array([[np.cos(theta), np.sin(theta)], [-np.sin(theta), np.cos(theta)]])
    angles = 2*np.pi*np.arange(3)/3
    trine = np.sqrt(2/3)*np.stack([np.cos(angles), np.sin(angles)], axis=1)
    U = np.array([[1., 0.], [0., 1/np.sqrt(2)], [0., 1/np.sqrt(2)]])
    swap = np.array([[0, 1], [1, 0]])
    P = np.diag([1., 0.])
    r = np.array([[.7, .1j], [-.1j, .3]])
    with (ROOT/"analyzers.csv").open("w") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["case", "port1", "port2", "port3", "fourth_power_port1"])
        for case, M, state, expected in [
            ("binary", binary, rho, [.25, .75]),
            ("physical_split", U @ binary, rho, [.25, .375, .375]),
            ("trine", trine, rho, [2/3, 1/6, 1/6]),
            ("trine_mixed", trine, np.eye(2)/2, [1/3]*3),
        ]:
            assert np.max(abs(M.T @ M - np.eye(2))) < 1e-12
            probs = np.diag(M @ state @ M.T)
            assert np.max(abs(probs - expected)) < 1e-12
            fourth = probs[0]**2/(probs @ probs) if state is rho else ""
            w.writerow([case, *probs, *([""] if len(probs) == 2 else []), fourth])
        for name, op, expected in [("preserve", P, 1.), ("flip", swap @ P, 0.)]:
            out = op @ r @ op.T
            p = np.trace(out).real
            repeat = np.trace(P @ out).real / p
            assert abs(p - .7) < 1e-12 and abs(repeat-expected) < 1e-12
            w.writerow([f"repeat_given_first_{name}", repeat, 1-repeat, "", ""])


def draw():
    fig, axes = plt.subplots(1, 2, figsize=(9, 4))
    for ax, p in zip(axes, SETTINGS[:2]):
        win = winning(p)
        tag = clip(SIMPLEX, SIMPLEX[1]-SIMPLEX[2])
        ax.fill(*(SIMPLEX @ XY).T, color="#eef2f4")
        ax.fill(*(tag @ XY).T, color="#c7dfef")
        ax.fill(*(win @ XY).T, color="#f5cb98")
        ax.fill(*(clip(win, SIMPLEX[1]-SIMPLEX[2]) @ XY).T, color="#ad4626")
        ax.plot([.5, .5], [0, np.sqrt(3)/2], ls="--", lw=1.2, color="#374557")
        ax.plot(*(np.vstack((win, win[0])) @ XY).T, color="#773921", lw=1.1)
        ax.plot(*(p @ XY), marker="o", markersize=5, color="#172739")
        ax.text(.5, .90, "All in 1", ha="center", fontsize=10)
        ax.text(.01, -.06, "All in 3", ha="left", fontsize=10)
        ax.text(.99, -.06, "All in 2", ha="right", fontsize=10)
        ax.text(.70, .37, "Tag on", ha="center", fontsize=10, color="#164760")
        ax.text(.32, .37, "Tag off", ha="center", fontsize=10, color="#394350")
        ax.set_title(f"Other weights {p[1]:.0%} and {p[2]:.0%}", fontweight="bold", pad=10)
        ax.text(.50, -.18, f"Tagged wins  {geometric(p)[1]:.2%}", ha="center",
                color="#953819", fontsize=12, fontweight="bold")
        ax.set_aspect("equal")
        ax.set_ylim(-.21, .98)
        ax.set_axis_off()
    fig.tight_layout()
    fig.savefig(ROOT/"tags.png",dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    test_measurements()
    test_marks()
    draw()
