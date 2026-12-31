"""31G. Swap two stored internal energies between fixed heights.

Coordinates remove common carrier phases. No fitted constants and no menu solver.
"""
import numpy as np
from scipy.linalg import expm
from scipy.stats import binom
from scipy.special import logsumexp
from common import save

C, G, NU, H = 299792458., 9.81, 5e14, 6.62607015e-34
U = 1.660539069e-27  # kg, illustrative atomic mass unit
PI = np.pi
CASES = (0., .5, .985, .99, 1.)


def matrices(v, lifted, rate=1., height=1.):
    # Two opposite arrangements, three work levels. Subtract the common
    # energy at the midpoint. Units are E_* times the nominal lapse difference.
    a, b = np.indices((2, 3)).reshape(2, -1)
    gap = 1.-v
    free = np.diag(gap*((a-.5)*height+(b-1)))
    hold = np.diag(gap*((a-.5)*height+rate*(b-1)))
    exchange = np.eye(6)
    for j in range(3):
        k = j-int(lifted)
        if k >= 0:
            exchange[[j, k+3]] = exchange[[k+3, j]]
    assert np.array_equal(exchange@exchange, np.eye(6))
    return exchange, free, hold


def propagate(v, tick, lifted, rate=1., height=1., bias=0.):
    gate, free, hold = matrices(v, lifted, rate, height)
    wait = expm(-1j*PI*tick*hold)
    initial = np.eye(6)[:, 1]
    left = wait@initial
    right = np.exp(1j*bias)*(gate.T@wait@gate@initial)
    overlap = np.vdot(left, right)
    p = (np.linalg.norm(left-right)/2)**2
    comm = np.linalg.norm(gate@free-free@gate, ord=2)
    prediction = np.exp(1j*(bias-PI*tick*(1-v)*(height-lifted*rate)))
    err = max(abs(overlap-prediction), abs(p-(1-prediction.real)/2))
    assert err < 1e-9
    return p, overlap, comm, err


def sectors():
    rows, scan = [], []
    for v in CASES:
        for label, args in [
                ("phased", (False,)), ("closed", (True,)),
                ("half_battery_rate", (True, .5)), ("battery_stopped", (True, 0.)),
                ("same_height", (False, 1., 0.)), ("pulse_bias", (False, 1., 1., .010))]:
            err = 0.
            for tick in range(100):
                p, w, comm, e = propagate(v, tick, *args)
                err = max(err, e)
                if v == .985:
                    scan.append(dict(tick=tick, protocol=label, alarm=p,
                                     re=w.real, im=w.imag))
                if tick == 67:
                    at_design = dict(alarm67=p, re67=w.real, im67=w.imag)
            rows.append(dict(v=v, protocol=label, comm_norm=comm,
                             max_error=err, **at_design))
        # Carry the escaped energy in the same register.
        p, w, comm, e = propagate(v+(1.-v), 67, False)
        rows.append(dict(v=v, protocol="whole", comm_norm=comm, max_error=e,
                         alarm67=p, re67=w.real, im67=w.imag))
    save("proper-data", rows)
    save("proper-scan", scan)


def coherent():
    # Full tensor product in the common-energy interaction picture.
    # The same gate works on every input of this finite spectral example.
    levels = np.array([0, 100, 197, 198, 200])
    n = len(levels)
    size = 401
    a, b, work = np.indices((n, n, size)).reshape(3, -1)
    idx = np.arange(len(a))
    initial = np.zeros(len(a), complex)
    amplitudes = np.array([2, 1j, 1-2j, -1, 2j])
    amplitudes /= np.linalg.norm(amplitudes)
    initial[(b == n-1) & (work == 200)] = amplitudes
    energy = levels[a] + work
    rows = []
    for kind in ("external", "conserving", "wrap"):
        shift = 0 if kind == "external" else levels[a]-levels[b]
        k = work+shift
        perm = (b*n+a)*size + k % size
        if kind == "conserving":
            perm = np.where((k < 0) | (k >= size), idx, perm)
        assert np.array_equal(perm[perm], idx)
        defect = np.max(abs(energy[perm]-energy))/200
        assert (defect == 0) == (kind == "conserving")
        errors = []
        for tick in range(100):
            u = np.exp(-1j*tick*PI*energy/200)
            base = u*initial
            other = (u*initial[perm])[perm]
            expected = 1. if kind != "external" else np.dot(
                abs(amplitudes)**2, np.exp(-1j*tick*PI*(1-levels/200)))
            errors.append(abs(expected-np.vdot(base, other)))
            if tick == 67:
                alarm = np.linalg.norm((base-other)/2)**2
        assert max(errors) < 1e-9
        rows.append(dict(gate=kind, states=len(idx), max_energy_error=defect,
                         central_preparation_error=max(errors), alarm67=alarm))
    save("proper-coherent", rows)

def refine():
    # Integrate both arms in a rotated arrangement basis with RK4.
    # Repeating a step matrix avoids re-evaluating a constant derivative.
    q = np.kron(np.array([[1, 1j], [1j, 1]])/np.sqrt(2), np.eye(3))
    seed = q[:, 1]
    out = []
    for tick in (67, 99):
        for v in CASES:
            for lifted in (False, True):
                swap, _, hold = matrices(v, lifted)
                gate = q@swap@q.conj().T
                target = propagate(v, tick, lifted)[1]
                for steps in (2048, 8192, 32768):
                    k1 = (-1j*tick*PI/steps)*(q@hold@q.conj().T)
                    k2 = k1+k1@k1/2
                    k3 = k1+k1@k2/2
                    k4 = k1+k1@k3
                    u = np.linalg.matrix_power(np.eye(6)+(k1+2*k2+2*k3+k4)/6, steps)
                    left, right = u@seed, gate@u@gate@seed
                    err = abs(np.vdot(left, right)-target)
                    if steps == 32768:
                        assert err < 1e-6
                    out.append(dict(tick=tick, v=v, conserving=int(lifted),
                                    steps=steps, error=err))
    save("proper-refine", out)


def scales():
    out = []
    carrier = 87*U*C**2/(H*NU)
    for height in (1, 10, 100):
        lapse = G*height/C**2
        for periods in (33.5, 49.5, 50):
            delta = periods/NU
            t = delta/lapse
            limit = .010/(2*PI*periods)
            out.append(dict(height_m=height, cycles=periods, delta_s=delta,
                            lapse=lapse, wait_s=t, ref_Hz=lapse*NU,
                            deficit_Hz=.015*lapse*NU, relative_tol=limit,
                            excess_dt_s=limit*delta, height_tol_m=height*limit,
                            velocity_square_tol=2*G*height*limit,
                            rate_tol_Hz=.010/(2*PI*t),
                            carrier_ratio=carrier, carrier_cycles=carrier*periods,
                            mass_tol_kg=limit*H*NU/C**2, bare_dt_s=limit*delta/carrier,
                            bare_height_m=height*limit/carrier))
    save("proper-scales", out)


def trials():
    p = propagate(.985, 67, False)[0]
    z = propagate(.985, 67, True)[0]
    rows = []
    for n, seed in ((128, 3107001), (512, 3107002)):
        rng = np.random.default_rng(seed)
        for name, (pa, pb) in {"ideal": (p, z), "adverse": (p-.05, z+.05),
                               "equal_with_bias": (.55, .45)}.items():
            a, b = rng.binomial(n, [pa, pb])
            k = np.arange(n+1)
            miss = binom.pmf(k, n, pb) @ binom.cdf(k+n//2, n, pa)
            pos = binom.pmf(k, n, pb) @ binom.sf(k+n//2, n, pa)
            assert abs(miss+pos-1) < 1e-9
            for y, param in [(a, pa), (b, pb)]:
                assert min(binom.cdf(y, n, param), binom.sf(y-1, n, param)) >= .01/24
            # Preserve the very small lower tails even when a double underflows.
            log_b = binom.logpmf(k, n, pb)
            log_a = binom.logpmf(k, n, pa)
            log_cum = np.logaddexp.accumulate(log_a)
            logmiss = logsumexp(log_b+log_cum[np.minimum(k+n//2, n)])
            assert abs(np.exp(logmiss)-miss) < 1e-9
            rows.append(dict(n=n, seed=seed, case=name, p1=pa, p2=pb,
                             count1=int(a), count2=int(b), contrast=(a-b)/n,
                             p_pass=pos, log10_p_fail=logmiss/np.log(10.),
                             hoeffding=np.exp(-n*(pa-pb-.50)**2)))
    save("proper-test", rows)


if __name__ == "__main__":
    sectors()
    coherent()
    refine()
    scales()
    trials()
