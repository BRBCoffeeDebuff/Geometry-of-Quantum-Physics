"""Finite-margin and thermal tests on a bistable pointer (Note 22)."""
import csv
from pathlib import Path

import numpy as np
from scipy.integrate import quad, solve_ivp, simpson, cumulative_simpson
from scipy.linalg import solve_banded

ROOT = Path(__file__).resolve().parent
B, H = .5, .8
GAINS = (0., .1, .5, .7, .9, 1.)
TIMES = (1, 2, 3, 5, 8)


def drift(y):
    return y*(1-y*y)


def potential(y):
    return (1-y*y)**2/4


def event(s, y):
    return y[0]**2-H**2


event.terminal = True


def exact_time(y):
    return np.log(H / abs(y)) + .5*np.log((1-y*y)/(1-H*H))


def ode():
    worst = 0.
    with (ROOT/"first-hit.csv").open("w") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["initial", "method", "event", "time", "exact", "error"])
        for y in [-.45, -.15, -.01, -1e-6, 0, 1e-6, .01, .15, .45]:
            for method, rate in [("DOP853", 1), ("RK45", 1), ("off", 0)]:
                sol = solve_ivp(lambda t, z: rate*drift(z), (0, 30), [y],
                                method="RK45" if not rate else method, events=event,
                                rtol=2e-11, atol=1e-15, max_step=.125)
                assert sol.success
                if not rate or y == 0:
                    assert not len(sol.t_events[0])
                    w.writerow([y, method, "none", "", "infinite", ""])
                else:
                    found = sol.t_events[0][0]
                    err = abs(found-exact_time(y))
                    worst = max(worst, err)
                    assert np.sign(sol.y_events[0][0, 0]) == np.sign(y)
                    w.writerow([y, method, np.sign(y), found, exact_time(y), err])
    assert worst < 1e-6
    print("worst ODE time error", worst)


def cutoff(s):
    return H / (B * np.sqrt(H**2+(1-H**2)*np.exp(2*s)))


def deadlines():
    worst = 0.
    with (ROOT/"deadlines.csv").open("w") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["p", "s", "mean_s", "plus", "minus", "unresolved",
                     "required_angle", "available_angle", "grid", "unresolved_grid", "error"])
        for p in GAINS:
            # Integrate the stopping time over X separately from threshold tail areas.
            mean = sum(quad(lambda u: exact_time(B*u), 0, a)[0] for a in (p, 1-p) if a)
            assert abs(mean-quad(lambda s: min(p, cutoff(s))+min(1-p, cutoff(s)),
                                 0, 50, points=[1., 2., 3., 4., 5.], limit=200)[0]) < 1e-7
            for n in (2048, 16384, 65536):
                y = B*(p-(np.arange(n)+.5)/n)
                t = 0.
                dt = 1/32
                for s in TIMES:
                    while t < s:
                        k1 = drift(y)
                        k2 = drift(y+dt*k1/2)
                        k3 = drift(y+dt*k2/2)
                        k4 = drift(y+dt*k3)
                        y += dt*(k1+2*k2+2*k3+k4)/6
                        t += dt
                    c = cutoff(s)
                    plus, minus = max(0., p-c), max(0., 1-p-c)
                    unknown = 1-plus-minus
                    room = np.pi/2 - np.arcsin(np.sqrt(plus))-np.arcsin(np.sqrt(minus))
                    need = 2*H/(B*np.exp(s))
                    if min(plus, minus) > 0:
                        assert room >= need-1e-12
                    grid = np.mean(abs(y) < H)
                    err = abs(grid-unknown)
                    worst = max(worst, n*err)
                    assert err <= 2/n
                    w.writerow([p, s, mean, plus, minus, unknown, need,
                                room if min(plus, minus)>0 else "", n, grid, err])
    print("worst grid error in cells", worst)


def integrals(d, p):
    def density(z):
        return np.exp((potential(z)-.25)/d)
    norm = quad(density, -H, H, epsabs=1e-13)[0]
    # Swap the X and y integrals. For given y, the fraction is Pr(B(p-X)>=y).
    a, b = B*(p-1), B*p
    return (quad(density, -H, a)[0]+quad(lambda z: density(z)*(p-z/B), a, b)[0])/norm


def exit_scales(d):
    def first(z):
        return quad(lambda y: np.exp((potential(z)-potential(y))/d), 0, z)[0]/d
    def loss(z):
        return quad(lambda y: np.exp(-potential(y)/d), z, np.inf,
                    epsabs=1e-13, epsrel=1e-11)[0]*np.exp(potential(z)/d)/d
    return quad(first, 0, H)[0], quad(loss, 0, H)[0]


def finite_retention(d, n):
    # Independent composite quadrature with a reflecting boundary at 2.
    z = np.linspace(0, 2, n+1)
    h = 2/n
    tail = cumulative_simpson(np.exp(-potential(z[::-1])/d), dx=h, initial=0.)[::-1]
    m = round(H/h)
    return simpson(tail[:m+1]*np.exp(potential(z[:m+1])/d), dx=h)/d


def backward(d, n):
    """Centered backward generator with absorbing endpoints."""
    grid = np.linspace(-H, H, n+1)
    h = 2*H/n
    up = d/h**2 + drift(grid[1:-1])/(2*h)
    down = d/h**2 - drift(grid[1:-1])/(2*h)
    diag = -(up+down)
    mat = np.stack([np.r_[0., up[:-1]], diag, np.r_[down[1:], 0.]])
    rhs = np.zeros((n-1, 2))
    rhs[-1, 0] = -up[-1]
    rhs[:, 1] = -1
    sol = solve_banded((1, 1), mat, rhs)
    return grid, np.r_[0., sol[:, 0], 1.], sol[n//2-1, 1]


def thermal():
    with (ROOT/"thermal.csv").open("w") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["D", "n", "p", "prob_plus", "bias", "backward", "error",
                    "max_mean_decision", "mean_fd", "mean_first_sign_loss", "retention_to_2"])
        for d in (.01, .025, .05):
            decision, retain = exit_scales(d)
            for n in (320, 1280, 5120, 20480):
                grid, prob, avg = backward(d, n)
                check = finite_retention(d, n)
                worst = 0.
                for p in GAINS:
                    lo, hi = [round((v+H)*n/(2*H)) for v in (B*(p-1), B*p)]
                    assert abs(grid[lo]-B*(p-1))<1e-14 and abs(grid[hi]-B*p)<1e-14
                    approx = simpson(prob[lo:hi+1], x=grid[lo:hi+1])/B
                    true = integrals(d, p)
                    err = abs(approx-true)
                    w.writerow([d, n, p, true, true-p, approx, err, decision, avg, retain, check])
                    worst = max(worst, err)
                    assert abs(true+integrals(d, 1-p)-1) < 1e-11
                    if p != .5:
                        assert abs(true-.5) < abs(p-.5)
            print(d, "worst probability error", worst, "decision", decision, "retention", retain)
            assert worst < 1e-6 and abs(avg-decision) < 1e-6
            assert abs(check/retain-1) < 1e-8


if __name__ == "__main__":
    ode()
    deadlines()
    thermal()
