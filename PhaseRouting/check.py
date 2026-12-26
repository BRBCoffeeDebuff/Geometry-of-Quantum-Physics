"""Note 12. A deterministic integration of a classical Hamiltonian model.

All frequencies and times use one fixed reciprocal pair of units. The fast
solver computes every output continuously. A separate full Hamiltonian solver
integrates the canonical forces, including backreaction on the row phases.
"""
import csv
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

HERE = Path(__file__).resolve().parent
K = 0.40
Y = 1 / (2 - 2**(1/3))


def profile(s):
    return -0.2 + 1.4*s*s*(3 - 2*s), K*np.sin(np.pi*s)**2


def detuning(x, p, power=1):
    return x / (x + p**power)


def evolve(x, p, duration, step=0.25, power=1):
    """Normalized forward populations via unitary, 4th-order split steps.

    The port phases drop out by diagonal conjugacy. All row norms are
    invariant. A port-independent scalar on each row preserves populations.
    Arrays are batched across the input simplex. No sorting or thresholds.
    """
    m = len(p)
    d = detuning(x, p, power).T.copy()
    r = m**-0.5
    center = np.ones(len(x), dtype=complex)
    arms = np.zeros_like(d, dtype=complex)
    count = int(np.ceil(duration / step))
    dt = duration / count
    stages = []
    offset = 0.
    for coef in (Y, 1 - 2*Y, Y):
        tau = coef * dt
        stages.append((offset + coef/2, tau, np.exp(-0.5j * tau * d)))
        offset += coef
    for i in range(count):
        for shift, tau, phase in stages:
            a, b = profile((i + shift)/count)
            center_phase = np.exp(-0.5j * tau * a)
            center *= center_phase
            arms *= phase
            bright = arms.sum(axis=0) * r
            c, f = np.cos(tau*b), -1j*np.sin(tau*b)
            arms += r*((c-1)*bright + f*center)
            center = (c*center + f*bright) * center_phase
            arms *= phase
    q = np.column_stack((abs(center)**2, abs(arms.T)**2))
    assert np.max(abs(q.sum(axis=1) - 1)) < 1e-9
    return q


def points(m, grid):
    """Equal-volume quadrature of the complex-sphere action shares."""
    if m == 2:
        a = (0.5 + np.arange(grid))/grid
        return np.column_stack((a, 1-a))
    assert m == 3
    rows = []
    for i in range(grid):
        for j in range(grid - i):
            rows.append([i+1/3, j+1/3, grid-i-j-2/3])
            if i+j < grid-1:
                rows.append([i+2/3, j+2/3, grid-i-j-4/3])
    assert len(rows) == grid**2
    return np.array(rows)/grid


def gap_floor(p, duration):
    a = 1/(2*duration)
    return 1 - p @ np.maximum(0, 1-a*(1-p))**(len(p)-1)


def metrics(x, p, duration, q, power=1):
    # Compute the analytic target only after solving the forward equations.
    m = len(p)
    ratio = x / p
    order = np.sort(ratio, axis=1)
    gap = order[:, 1] - order[:, 0]
    assert min(gap) > 1e-10
    target = np.argmin(ratio, axis=1)
    routed = q[np.arange(len(x)), 1+target]
    if power == 1:
        assert np.all(routed <= .5 + .5*duration*gap + 2e-7)
    result = dict(ports=m, power=power, T=duration, samples=len(x),
                  correct_action=routed.mean(), frac_at_least_99=(routed >= .99).mean(),
                  frac_at_most_75=(routed <= .75).mean(),
                  continuum_lower_bound=gap_floor(p, duration) if power == 1 else '',
                  leftover=q[:, 0].mean(), phase_avg_column_leak=(1-(q*q).sum(axis=1)).mean())
    for j in range(3):
        result[f'mean_{j+1}'] = q[:, j+1].mean() if j < m else ''
    return result


def table(name, rows):
    with (HERE / name).open('w', newline='') as out:
        w = csv.DictWriter(out, rows[0].keys(), lineterminator='\n')
        w.writeheader()
        for row in rows:
            w.writerow({key: f'{value:.11g}' if isinstance(value, (float, np.floating))
                        else value for key, value in row.items()})


def canonical(x, p, duration, delta, N=1., undo=False):
    """Integrate all complex amplitudes and signed reservoir action changes.

    The propagation uses the rescaled time s for each leg. Variables relative
    to the free common rotation have constant delta. No reduction to the
    population equations is made here. undo=True runs the literal inverse.
    """
    m = len(p)
    size = m*(m+1)
    c0 = np.zeros((m, m+1), complex)
    c0[:, 0] = np.sqrt(N*x) * np.exp(1j*np.arange(m)*.73)
    y = np.r_[c0.ravel(), np.zeros(m+1, complex)]
    shift = np.exp(1j*delta)

    def leg(y, back):
        def rates(s, y):
            c = y[:size].reshape(m, m+1)
            nk = np.sum(abs(c)**2, axis=1)
            n = nk.sum()
            X = nk/n
            a, b = profile(1-s if back else s)
            active = not back or undo
            v = b / np.sqrt(m) * (shift if active else np.ones(m))
            h = np.diag(np.r_[a, detuning(X, p)]).astype(complex)
            h[1:, 0] = v
            h[0, 1:] = v.conj()
            # Extra Hamiltonian derivative through X_j=n_j/N.
            diag_force = (np.sum(abs(c[:, 1:])**2, axis=0) / n) * p/(X+p)**2
            row_phase = diag_force - X @ diag_force
            dc = -1j*(c @ h.T + row_phase[:, None]*c)
            torque = np.zeros(m+1)
            if active:
                # -dH/d(delta_i) from the two conjugate terms
                torque[1:] = 2*(c[:, 1:].conj()*v*c[:, :1]).imag.sum(axis=0)
                torque[0] = -torque[1:].sum()
            return (-1 if back else 1)*duration*np.r_[dc.ravel(), torque]

        sol = solve_ivp(rates, (0., 1.), y, method='DOP853', rtol=2e-13,
                        atol=2e-15, t_eval=[1.])
        assert sol.success
        return sol.y[:, -1]

    mid = leg(y, False)
    end = leg(mid, True)
    cm = mid[:size].reshape(m, m+1)
    cf = end[:size].reshape(m, m+1)
    pop = np.sum(abs(cm)**2, axis=0)/N
    torque = mid[size+1:].real/N
    err = max(abs(torque - pop[1:]))
    assert abs(end[size:].sum()) < 1e-9*N and err < 1e-8
    assert np.max(abs(np.sum(abs(cf)**2, axis=1)/N - x)) < 1e-8
    if undo:
        assert max(abs(end-y)) < 1e-7, (duration, x, max(abs(end-y)))
    else:
        assert max(abs(mid[size:] - end[size:])) < 1e-10
        column_return = abs(pop[0] + shift @ pop[1:])**2
        assert abs(column_return - np.sum(abs(cf[:, 0])**2)/N) < 2e-8
    return pop, end[size+1:].real, abs(np.vdot(c0,cf)/N)**2, err


def canonical_checks():
    checks = []
    for label, p, x, times in [
        ('separated', [.70, .30], [.21, .79], [32, 128, 512]),
        ('close', [.70, .30], [.697, .303], [32, 128, 512]),
        ('tie', [.70, .30], [.70, .30], [128]),
        ('three', [.6, .3, .1], [.56, .35, .09], [64, 256])
    ]:
        p, x = np.array(p), np.array(x)
        phases = np.array([.35, 2.61, -1.4])[:len(p)]
        for T in times:
            fast = evolve(x[None, :], p, T)[0]
            for N, sign, undo in [(1., 1, False), (4., 1, False),
                                  (1., -1, False), (1., 1, True)]:
                pop, gain, fidelity, err = canonical(x, p, T, sign*phases, N, undo)
                if N == 1 and sign == 1 and not undo:
                    first = gain.copy()
                if not undo:
                    assert np.max(abs(gain/N-first)) < 1e-8
                discrepancy = np.max(abs(fast - pop))
                assert discrepancy < 3e-5, (label, T, discrepancy)
                if label == 'tie':
                    assert abs(pop[1]-pop[2]) < 1e-9
                checks.append(dict(case=label, T=T, N=N, phase_sign=sign,
                                   inverse=int(undo),
                                   I1=gain[0], I2=gain[1], I3=gain[2] if len(gain)>2 else '',
                                   full_ray_fidelity=fidelity, force_error=err,
                                   solver_disagreement=discrepancy))
    table('canonical.csv', checks)
    print('Full dynamics, maximum torque error and solver disagreement',
          max(r['force_error'] for r in checks), max(r['solver_disagreement'] for r in checks))


def ensembles():
    rows = []
    max_step_error = 0
    for p, grid in [(np.array([.7,.3]), 6400), (np.array([.6,.3,.1]), 128)]:
        for resolution in (grid//2, grid):
            x = points(len(p), resolution)
            for T in (32,128,512,2048):
                q = evolve(x,p,T)
                row = metrics(x,p,T,q)
                rows.append(row)
                print(len(p), len(x), T, 'target fraction %.5f, 99%% rate %.5f' %
                      (row['correct_action'], row['frac_at_least_99']))
                if resolution == grid:
                    subset = np.linspace(0,len(x)-1,49,dtype=int)
                    refined = evolve(x[subset], p, T, step=.125)
                    max_step_error = max(max_step_error, np.max(abs(q[subset]-refined)))
        last = rows[-1]
        assert last['frac_at_least_99'] > .94
        assert last['correct_action'] > .99
        assert np.max(abs(q[:, 1:].mean(axis=0) - p)) < 5e-4
        if len(p) == 2:
            q = evolve(x,p,2048,power=2)
            rows.append(metrics(x,p,2048,q,power=2))
            expected = p[0]**2 / (p@p)
            assert abs(q[:,1].mean() - expected) < .005
    print('Largest change at half step on grid subsets', max_step_error)
    assert max_step_error < 3e-5
    table('sweeps.csv',rows)


def near_tie():
    records = []
    p = np.array([.7,.3])
    for T in (32,128,512,2048):
        a = p[0] + np.array([-.5, -.1, 0., .1, .5])*p.prod()/T
        x = np.column_stack([a,1-a])
        q = evolve(x,p,T)
        assert max(abs(q[2,1]-q[2,2]), np.max(q[:,1:])-.75) < 1e-9
        for xx, qq in zip(x,q):
            records.append(dict(T=T, X1=xx[0], X2=xx[1], I1_over_N=qq[1],
                                I2_over_N=qq[2], leftover=qq[0]))
    table('ties.csv',records)


if __name__ == '__main__':
    ensembles()
    near_tie()
    canonical_checks()
