"""Deterministic, classical action-transfer tests. Python 3 + NumPy only.
Rebuild the tables in this directory by running python3 ActionTransfer/check.py.
The integration uses Hamilton's equations, never a rounded transfer formula.
"""
from dataclasses import dataclass
import csv
from math import comb, pi
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
PHASES = 256


@dataclass(frozen=True)
class Loop:
    name: str
    m: int = 1                # phase winding
    warp: float = 0.          # phase of the first mixing axis
    common: float = 0.        # extra scalar phase, fixed polarization trajectory
    power: int = 2            # shape exponent for sin^(2p)
    area: float = 1.          # first pulse area in units of pi
    b_fraction: float = 0.    # fraction of initial mediator action in b
    echo: bool = False        # add the exact inverse in the opposite order


LOOPS = (
    Loop("one"),
    Loop("narrow", power=4),
    Loop("reverse", m=-1),
    Loop("twice", m=2),
    Loop("warp", warp=.4),
    Loop("scalar", common=.4),
    Loop("zero", m=0, warp=.4),
    Loop("short", area=.9),
    Loop("mixed", b_fraction=.25),
    Loop("undo", echo=True),
)


def write_table(name, columns, rows):
    with (ROOT / name).open("w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(columns)
        for row in rows:
            writer.writerow([f"{x:.13g}" if isinstance(x, (float, np.floating))
                             else x for x in row])


def integrate(cases, delta, N, ia0, ib0, steps, trajectory=False, offset=None, reg=0.):
    """RK4 applied to the autonomous angle-controlled Hamiltonian in the note.

    The two phases have unit rates, so delta is fixed, and dt=dx. Only
    nonzero windows need integration. An echo is a separate second pass.
    """
    delta, N, ia0, ib0 = np.broadcast_arrays(delta, N, ia0, ib0)
    def col(key):
        return np.array([getattr(cfg, key) for cfg in cases])[:, None]
    m, eps, common = col("m"), col("warp"), col("common")
    shape, area, frac = col("power"), col("area"), col("b_fraction")
    norm = np.array([2*4**p/comb(2*p, p) for p in shape[:, 0]])[:, None]
    a0, b0 = np.sqrt(N*(1-frac)), np.sqrt(N*frac)
    state = (a0+0j, b0+0j, ia0+0*a0, ib0+0*a0)
    errors = np.zeros(2)
    history = []
    min_action = min(ia0.min(), ib0.min())
    h = pi/(2*steps)
    passes = [(True, 1), (False, 1)]
    if col("echo").any():
        passes += [(False, -1), (True, -1)]
    for leg, (first, sign) in enumerate(passes):
        phi = m*delta + eps*np.sin(delta) if first else 0.
        slope = m + eps*np.cos(delta) if first else 0.
        z = np.exp(-1j*phi)
        dz = -1j*slope*z
        if first and offset is not None:
            # Complex mixing element h_01 is proportional to conj(r+exp(i delta)).
            raw = offset + np.exp(-1j*delta)
            raw_d = -1j*np.exp(-1j*delta)
            length = np.sqrt(abs(raw)**2 + reg**2)
            if np.min(length) < 1e-12:
                raise ValueError("Undefined normalized axis at r=1, delta=pi")
            z = raw/length
            dz = (raw_d-z*(z.conj()*raw_d).real)/length
        # The scalar term commutes with both polarization rotations.
        v = -common*np.sin(delta)/pi if first else 0.
        dv = -common*np.cos(delta)/pi if first else 0.
        scale = norm*sign*(area if first else 1.)
        if sign == -1:
            scale = scale*col("echo")

        def field(u, st, monitor=False):
            nonlocal min_action
            a, b, A, B = st
            s, c = np.sin(2*u), np.cos(2*u)
            g = scale*s**(2*shape)
            gx = 4*shape*scale*s**(2*shape-1)*c
            cross = a.conj()*z*b
            length = abs(a)**2 + abs(b)**2
            potential = cross.real + v*length
            da = -1j*g*(.5*z*b + v*a)
            db = -1j*g*(.5*np.conj(z)*a + v*b)
            dB = -g*((a.conj()*dz*b).real + dv*length)
            dA = -gx*potential-dB
            if monitor:
                min_action = min(min_action, A.min(), B.min())
                errors[0] = max(errors[0], np.max(abs(length-N)))
                errors[1] = max(errors[1], np.max(abs(A+B+g*potential-ia0-ib0)))
                if trajectory:
                    time = pi/4 + leg*pi + u
                    # Histories for all phase offsets, including coherence.
                    history.append((time, B-ib0, abs(b)**2, a.conj()*b))
            return da, db, dA, dB

        def add(st, k, t):
            return tuple(q+t*d for q, d in zip(st, k))

        for i in range(steps):
            u = i*h
            k1 = field(u, state, True)
            k2 = field(u+h/2, add(state, k1, h/2))
            k3 = field(u+h/2, add(state, k2, h/2))
            k4 = field(u+h, add(state, k3, h))
            state = tuple(q+h*(d1+2*d2+2*d3+d4)/6
                          for q, d1, d2, d3, d4 in zip(state, k1, k2, k3, k4))
        field(pi/2, state, True)
    assert min_action > 0
    return (*state, errors, history)


def winding(unit):
    # Integral of the continuous phase lift by wrapped neighbor differences.
    increments = np.angle(np.roll(unit, -1)*unit.conj())
    assert np.max(abs(increments)) < pi/3
    return increments.sum()/(2*pi)


def analytic(cfg, delta):
    if cfg.echo:
        return np.zeros_like(delta)
    conversion = np.sin(pi*cfg.area/2)**2
    return ((1-2*cfg.b_fraction)*conversion*(cfg.m+cfg.warp*np.cos(delta))
            + cfg.common*np.cos(delta))


def tests():
    delta = 2*pi*np.arange(PHASES)/PHASES
    exact = np.array([analytic(cfg, delta) for cfg in LOOPS])
    convergence = []
    for steps in (32, 64, 128, 256, 512):
        a, b, A, B, errs, _ = integrate(LOOPS, delta, 1., 30., 23., steps)
        q = B-23.
        maxerr = np.max(abs(q-exact))
        convergence.append((steps, maxerr, *errs))
    assert convergence[-1][1] < 1e-9 and convergence[-1][1] < convergence[0][1]/10000
    assert max(errs) < 1e-8
    assert np.max(abs(A+B-53.)) < 1e-8
    write_table("convergence.csv", ["steps_per_pulse", "max_abs_exchange_error",
                                    "max_abs_norm_drift", "max_abs_energy_drift"], convergence)
    print("256 relative phases per case, mediator action N = 1")
    print("case       min dI_B       mean dI_B      max dI_B       return winding")
    rows = []
    for j, cfg in enumerate(LOOPS):
        a0, b0 = np.sqrt(1-cfg.b_fraction), np.sqrt(cfg.b_fraction)
        leakage = abs(a0*b[j]-b0*a[j])**2
        same_ray = np.max(leakage) < 1e-14
        assert same_ray == (cfg.name not in ("mixed", "short"))
        if same_ray:
            overlap = a0*a[j]+b0*b[j]
            # Reconstruct the local phase slope from the complex output only.
            modes = np.fft.fftfreq(len(overlap), d=1/len(overlap))
            der = np.fft.ifft(1j*modes*np.fft.fft(overlap))
            assert np.max(abs((der/overlap).imag-q[j])) < 1e-9
            w = winding(overlap)
            assert abs(w-q[j].mean()) < 1e-9
            expected = (np.ones_like(overlap) if cfg.echo else
                        -np.exp(1j*(cfg.m*delta+(cfg.warp+cfg.common)*np.sin(delta))))
            assert np.max(abs(overlap-expected)) < 1e-9
        else:
            w = None
        print(f"{cfg.name:<10} {q[j].min(): .10f}  {q[j].mean(): .10f}  "
              f"{q[j].max(): .10f}  {w if same_ray else 'no ray reset'}")
        rows.extend((cfg.name, d, f, da, db, pred, loss, z.real, z.imag)
                    for d, f, da, db, pred, loss, z in
                    zip(range(PHASES), delta, A[j]-30, q[j], exact[j], leakage, a[j]))
    write_table("cycles.csv", ["case", "phase_index", "delta_rad", "change_A", "change_B",
                               "predicted_B", "leakage", "a_real", "a_imag"], rows)
    # A scalar phase can leave the *whole* projected trajectory unchanged.
    a, b, A, B, errs, hist = integrate([LOOPS[0], LOOPS[5]], delta, 1., 30., 23.,
                                       256, trajectory=True)
    discrepancy = max(max(np.max(abs(v[0]-v[1])) for v in (pop, coh))
                      for t, _, pop, coh in hist)
    assert discrepancy < 2e-8
    assert abs(hist[128][1][0, 0]-.5) < 1e-8
    write_table("pulse.csv", ["x_rad", "one_B", "scalar_B", "one_b_power",
                              "scalar_b_power", "one_coherence_im", "scalar_coherence_im"],
                [(t, *q0[:, 0], *pop[:, 0], *coh.imag[:, 0]) for t, q0, pop, coh in hist])
    # Independently scan both reservoir actions and the two-mode action.
    N, ia, ib = np.meshgrid(np.linspace(.1, 2., 39), [13.1, 27.35, 40.4],
                            [11.4, 20.05, 36.7], indexing="ij")
    N, ia, ib = [z.ravel() for z in (N, ia, ib)]
    _, _, A, B, errs, _ = integrate([LOOPS[0]], 1.271, N, ia, ib, 512)
    np.testing.assert_allclose(B[0]-ib, N, atol=1e-9, rtol=0)
    np.testing.assert_allclose(A[0]-ia, -N, atol=1e-9, rtol=0)
    write_table("scales.csv", ["N", "A_start", "B_start", "change_A", "change_B"],
                zip(N, ia, ib, A[0]-ia, B[0]-ib))
    print(f"{len(N)} scale checks, transfer from {min(B[0]-ib):.6g} to {max(B[0]-ib):.6g}")
    print(f"Max projected-path discrepancy (pop. and coherence) {discrepancy:.3g}")
    print("Finest-grid errors (exchange, norm, energy)", *(f"{x:.3g}" for x in convergence[-1][1:]))


def offset_test():
    """Bias a single circular coupling continuously. Supply no winding number."""
    delta = 2*pi*np.arange(512)/512
    rows = []
    for reg in (0., .2):
        # Work in small batches. The unregularized axis is undefined at r=1.
        offsets = np.arange(41)/20.
        if reg == 0:
            offsets = offsets[offsets != 1]
        for i in range(0, len(offsets), 5):
            r = offsets[i:i+5, None]
            a, b, A, B, errors, _ = integrate([LOOPS[0]], delta, 1., 50., 50.,
                                              128, offset=r, reg=reg)
            q = B-50.
            # Independent prediction. sinc keeps the expression finite at z=0.
            z2 = abs(r+np.exp(1j*delta))**2
            d2 = z2+reg**2
            expected = ((1+r*np.cos(delta))/d2 * (pi/2)**2
                        * np.sinc(.5*np.sqrt(z2/d2))**2)
            assert np.max(abs(q-expected)) < 5e-7
            assert max(errors) < 1e-6 and np.max(abs(A+B-100)) < 1e-6
            for j, offset in enumerate(r[:, 0]):
                leak = np.max(abs(b[j])**2)
                w = None
                if reg == 0.:
                    assert leak < 1e-12
                    w = winding(a[j])
                    assert abs(w-float(offset < 1)) < 1e-8
                    assert abs(q[j].mean()-w) < 5e-8
                rows.append((offset, reg, w, q[j].min(), q[j].mean(), q[j].max(),
                             leak, np.max(abs(q[j]-expected[j]))))
                if offset in (.5, 1., 1.5):
                    print(f"bias={offset:.1f}, smoothing={reg:.1f}, "
                          f"min/mean/max: {q[j].min():.6f}, {q[j].mean():.6f}, "
                          f"{q[j].max():.6f}, worst leakage {leak:.3g}")
    write_table("offsets.csv", ["bias", "smoothing", "return_winding", "min_B", "mean_B",
                                "max_B", "worst_leakage", "max_abs_exchange_error"], rows)
    print(f"{len(rows)} bias settings including smoothing controls, 512 phases each")


if __name__ == "__main__":
    tests()
    offset_test()
