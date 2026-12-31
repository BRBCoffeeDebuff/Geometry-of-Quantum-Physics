"""Directionwise lower bounds using integers. Ordinary floating quadrature is separate."""
import numpy as np
from common import save
from memory import emitted, A, B, gauss

SCALE = 10**8
V = (0, 1, 2, 3, 4)       # initial velocities in tenths
J = (1, 1, 1, 1, -4)      # velocity increments in tenths
START = (A+(12,), B+(12,))


def log_tables(l=4096):
    # Lower/upper bounds for 2 atanh(j/l), times SCALE.
    low, high = [], []
    for j in range(l):
        lo = 0
        for k in (1, 3, 5, 7, 9, 11, 13):
            lo += (2*SCALE*j**k)//(k*l**k)
        rem = (2*SCALE*j**15)//(15*l**13*(l*l-j*j))
        low.append(lo)
        high.append(lo+8+rem)
    return low, high


def certificate(n, m, table):
    """n equal cells per ramp, 2m bins of direction cosine. No floats in decision."""
    low, high = table
    length = len(low)
    times = []
    for starts in START:
        xy = []
        for i, t in enumerate(starts):
            pos = sum(J[k]*(2*(t-starts[k])-1) for k in range(i))
            xy.append([(20*n*(n*t+j), n*n*pos+2*V[i]*j*n+J[i]*j*j)
                       for j in range(n+1)])
        times.append(xy)
    bins = []
    den = 10*n*m
    for q in range(-m, m):
        # Q = 20*n*n*m. U=Q*(time - mu*position).
        u = [[[[m*t-a*x for t, x in ramp] for ramp in history] for history in times]
             for a in (q, q+1)]
        # extrema of 10*n*m*(1 - mu*beta) on each box
        factor = []
        for i in range(5):
            v = [n*V[i]+J[i]*x for x in range(n+1)]
            factor.append([])
            for r in range(n):
                extrema = [den-a*v[j] for a in (q, q+1) for j in (r, r+1)]
                assert min(extrema) > 0
                factor[i].append((min(extrema), max(extrema)))
        total = 0
        for i in range(1, 5):
            for j in range(i):
                dif = [(h[0][i][0]-h[0][j][0])-(h[1][i][0]-h[1][j][0]) for h in u]
                if not any(dif):
                    continue
                assert dif[0]*dif[1] > 0
                base = int(dif[0] > 0)  # B is shorter if A-B positive
                positive = dif[0]*J[i]*J[j] > 0
                width = (min if positive else max)(map(abs, dif))
                # Both trajectories move forward, so lags decrease with mu.
                z = u[0 if positive else 1][base]
                k = int(positive)
                numerator = den**4*abs(J[i]*J[j])
                for r in range(n):
                    top = z[i][r+k]
                    weight = factor[i][r][k]
                    for s in range(n):
                        base_gap = top-z[j][s+1-k]
                        assert base_gap > 0
                        # log(1+w/g) = 2 atanh(w/(2g+w)).
                        idx = (length*width)//(2*base_gap+width)
                        logbound = low[idx] if positive else -high[idx+1]
                        total += numerator*logbound//(weight*factor[j][s][k])**2
        bins.append(total)
    # Sum over azimuth and mu. Integrate 1-mu^2 exactly on each bin.
    # Sign decision uses the integer lower bounds even if some are negative.
    num = sum(v*(3*m*m-(3*q*q+3*q+1)) for q, v in zip(range(-m, m), bins))
    norm = SCALE*100*n*n
    return dict(ramp_cells=n, angular_bins=2*m, failed_bins=sum(v <= 0 for v in bins),
                smallest_numerator=min(bins), denominator=norm, scaled_min=min(bins)/norm,
                sky_numerator=4*num, sky_denominator=norm*3*m**3,
                sky_lower=4*num/(norm*3*m**3))


def estimate(n, m):
    mu, weights = gauss(m, -1., 1.)
    delta = 0.
    for direction, wt in zip(mu, weights):
        for sign, case in ((1, A), (-1, B)):
            u, f, du = emitted(case, direction, True, n=n)
            times, amp = u.reshape(5, n), (f*du).reshape(5, n)
            offset = sum(amp[i] @ np.log(times[i, :, None]-times[j, None, :]) @ amp[j]
                         for i in range(1, 5) for j in range(i))
            delta += 4*sign*wt*offset
    return dict(ramp_nodes=n, angular_nodes=m, braked_B_minus_A=delta)


if __name__ == "__main__":
    table = log_tables()
    rows = [certificate(n, m, table) for n, m in ((4, 4), (8, 8), (16, 16), (32, 16), (32, 32))]
    save("memory-certificate", rows)
    save("memory-sky", [estimate(n, m) for n, m in ((12, 8), (24, 8), (48, 8), (48, 16), (96, 16), (128, 24))])
    assert rows[-1]["smallest_numerator"] > 0
