"""Numerical checks for note 11. Python 3.12 and NumPy, no external data.

Use smooth nonoverlapping unit-area envelopes. Within each gate, accumulated
envelope area s goes from 0 to 1. Integrate the *force* over s. Compare with
an independent Fourier derivative of both final amplitudes, also with leakage.
"""
from __future__ import annotations

from dataclasses import dataclass
import csv
from pathlib import Path

import numpy as np

PI = np.pi
ETA = 0.4
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
Z = np.diag([1.0, -1.0])
E = np.array([[0, 0], [1, 0]], complex)  # one directed transition
I = np.eye(2, dtype=complex)


def adj(a):
    return a.conj().swapaxes(-1, -2)


@dataclass
class Block:
    U: np.ndarray   # final amplitude map
    G: np.ndarray   # integrated action gain on input u is u^* G u
    L: float        # integral of ||D|| + ||A||
    bound: float    # 2 integral of spectral radius of A

    def then(self, nxt):
        return Block(nxt.U @ self.U, self.G + adj(self.U) @ nxt.G @ self.U,
                     self.L + nxt.L, self.bound + nxt.bound)

    def repeat(self, n):
        assert n >= 1
        if n == 1:
            return self
        half = self.repeat(n // 2)
        both = half.then(half)
        return both.then(self) if n % 2 else both


def pulse(z, D, A):
    """Exact one-pulse propagator and integrated torque for traceless 2x2 H."""
    assert np.allclose(D, adj(D)) and abs(np.trace(D)) < 1e-13
    assert abs(np.trace(A)) < 1e-13
    wave = z[:, None, None] * A
    H, dH = D + wave + adj(wave), 1j * (wave - adj(wave))
    r = np.sqrt(np.sum(abs(H) ** 2, axis=(1, 2)) / 2)[:, None, None]
    axis = H / np.where(r == 0, 1, r)
    U = np.cos(r) * I - 1j * np.sin(r) * axis
    # U(s) = cos(rs) I - i sin(rs) axis. G = -integral U(s)^* dH U(s) ds.
    c2 = (1 + np.sinc(2 * r / PI)) / 2
    cs = (r / 2) * np.sinc(r / PI) ** 2
    G = -(c2 * dH + (1 - c2) * axis @ dH @ axis
          + 1j * cs * (axis @ dH - dH @ axis))
    return Block(U, G, np.linalg.norm(D, 2) + np.linalg.norm(A, 2),
                 2 * np.max(np.abs(np.linalg.eigvals(A))))


def report(name, n, block, expected, grid):
    u = block.U[:, :, 0]  # start at (1,0) for every initial phase
    q = block.G[:, 0, 0].real
    leakage = abs(u[:, 1]) ** 2
    a = u[:, 0]
    steps = np.angle(np.roll(a, -1) * a.conj())
    assert np.max(abs(steps)) < PI / 2 and min(abs(a)) > 0.5
    winding = np.sum(steps) / (2 * PI)
    # Cross-check with a periodic derivative of the entire normalized state.
    k = np.fft.fftfreq(grid, 1.0 / grid)
    du = np.fft.ifft((1j * k)[:, None] * np.fft.fft(u, axis=0), axis=0)
    q_fft = np.sum(u.conj() * du, axis=1).imag
    err = max(abs(q - q_fft))
    norm_error = max(abs(np.sum(abs(u) ** 2, axis=1) - 1))
    assert err < 1e-8 and norm_error < 1e-10
    assert abs(winding - round(winding)) < 1e-10
    return dict(case=name, n=n, grid=grid, area=block.L,
                twice_integral_rho=block.bound, winding_a=round(winding),
                max_leakage=max(leakage), q_min=min(q), q_mean=np.mean(q),
                q_max=max(q), max_abs_q_minus_winding=max(abs(q - winding)),
                max_error_vs_target=max(abs(q - expected)),
                torque_fft_disagreement=err, norm_error=norm_error)


def sweep(grid):
    delta = 2 * PI * np.arange(grid) / grid
    z = np.exp(1j * delta)
    zero = 0 * X

    def fixed(D):
        return pulse(z, D, zero)

    def link(h, reverse=False):
        return pulse(z, zero, h * (E.T if reverse else E))

    baseline = link(PI / 2).then(fixed(PI / 2 * X))
    backwards = fixed(PI / 2 * X).then(link(PI / 2))
    # Two noncommuting simultaneous mixtures. Their intermediate harmonics
    # extend beyond the first. A phase-independent Z rotation refocuses them.
    p = pulse(z, 2.7 * X + 0.35 * Y, 2.4 * E)
    t = pulse(z, -1.8 * Y, (0.7 - 1.2j) * E)
    spectrum = np.fft.fft(p.U[:, 0, 0]) / grid
    assert abs(spectrum[4]) > 1e-4
    echo = p.then(t).then(fixed(PI / 2 * Z)).then(t).then(p)
    rows = []
    for m, block in [(-1, echo.then(backwards)), (0, echo),
                     (1, echo.then(baseline)), (2, baseline.then(echo).then(baseline))]:
        row = report("echo", m, block, m, grid)
        assert row['winding_a'] == m and row['twice_integral_rho'] == 0
        assert row['max_leakage'] < 1e-23 and row['max_error_vs_target'] < 1e-11
        rows.append(row)

    # A diagonal first harmonic gives exact ray return and attains the bound.
    sharp = baseline.then(pulse(z, zero, ETA * Z / 2))
    row = report("diagonal", 1, sharp, 1 + ETA * np.sin(delta), grid)
    assert row['max_leakage'] < 1e-23 and row['max_error_vs_target'] < 1e-11
    assert abs(row['max_abs_q_minus_winding'] - row['twice_integral_rho']) < 1e-11
    rows.append(row)

    # All three sequences use pointwise nilpotent A. Only the alternating
    # sequence reverses the link. Two sequences have the same bounded area.
    for n in [1, 4, 16, 64, 256, 1024]:
        h = ETA / (2 * n)
        to_x = fixed(PI / 4 * Y)
        from_x = fixed(-PI / 4 * Y)
        pair = link(h).then(link(h, reverse=True))
        flip = baseline.then(to_x).then(pair.repeat(n)).then(from_x)
        row = report("alternating", n, flip, 1 + ETA * np.sin(delta), grid)
        assert row['twice_integral_rho'] == 0 and row['winding_a'] == 1
        rows.append(row)
        for name, h in [('fixed_budget', (PI / 2 + ETA) / (4 * n)),
                        ('growing_budget', np.sqrt(ETA / (2 * n)))]:
            # Chronological order is right to left in the matrix product.
            cell = link(-h).then(fixed(-h * X)).then(link(h)).then(fixed(h * X))
            block = baseline.then(cell.repeat(n))
            target = 1 if name == 'fixed_budget' else 1 - ETA * np.cos(delta)
            row = report(name, n, block, target, grid)
            assert row['twice_integral_rho'] == 0 and row['winding_a'] == 1
            if name == 'fixed_budget':
                assert abs(block.L - flip.L) < 1e-12
            rows.append(row)
    for name in ('alternating', 'fixed_budget', 'growing_budget'):
        seq = [r for r in rows if r['case'] == name]
        for key in ('max_leakage', 'max_error_vs_target'):
            assert all(r[key] > s[key] for r, s in zip(seq, seq[1:]))
        assert seq[-1]['max_leakage'] < 1e-4
        assert seq[-1]['max_error_vs_target'] < 0.001
    return rows


if __name__ == '__main__':
    rough, fine = sweep(1024), sweep(4096)
    for low, high in zip(rough, fine, strict=True):
        for key in ['max_leakage', 'q_min', 'q_mean', 'q_max']:
            assert abs(low[key] - high[key]) < 1e-5
    with Path(__file__).with_name('results.csv').open('w', newline='') as out:
        writer = csv.DictWriter(out, fieldnames=fine[0].keys(), lineterminator='\n')
        writer.writeheader()
        for row in fine:
            writer.writerow({k: f'{v:.12g}' if isinstance(v, float) else v
                             for k, v in row.items()})
    print('All checks passed on 1024 and 4096 phases.')
    print('Worst force vs Fourier discrepancy',
          max(r['torque_fft_disagreement'] for r in rough + fine))
    for row in fine:
        if row['n'] in (1, 1024):
            print(row['case'], row['n'], 'leakage', f"{row['max_leakage']:.4g}",
                  'q range', f"{row['q_min']:.8g}", f"{row['q_max']:.8g}")
