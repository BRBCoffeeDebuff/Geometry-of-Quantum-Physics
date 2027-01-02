"""Interval certificates for the reference kernel. Inverse guesses are untrusted."""
from math import comb, ceil, log, sqrt
from fractions import Fraction as F
from scipy.stats import binom
from common import np, save, figure, finish, blue, orange, gray, green
name = "widthofastep"
q = (sqrt(5)-1)/2
p = 1-q


def bounds(e, eta):
    d = e/q
    g = (1+eta)*(p+d)*(q-d)
    return d, g, g/((p-d)*(q+d))


rows = []
for e, eta in [(.001, .005), (.005, .02), (.01, .01), (.0001, .0005)]:
    d, g, c = bounds(e, eta)
    for n in range(1, 7):
        rows.append(dict(epsilon=e, eta=eta, n=n, delta=d, ceiling=g,
                         ratio=c, band_lo=n, band_hi=n*c,
                         gap_below=1-(n-1)*(c-1)))
save(name+"-data", rows)


def signed_norm(A):
    return max(sum(abs(v) for v in A[:, i]-A[:, j])
               for i in range(A.shape[1]) for j in range(i))


def mat(n, t, z):
    R = np.eye(n+1)[:, ::-1]
    T = np.array([[comb(j, i)*t**i*(1-t)**(j-i) for j in range(n+1)]
                  for i in range(n+1)])
    return np.eye(n+1)-z*R-T@R


# Exact integer matrix at qbar with denominator D**n, midpoint z=zi/2000.
D, Q, scale = 10**6, 618034, 10**9
assert (Q-1)**2+(Q-1)*D < D*D < Q*Q+Q*D
assert F(1, 1000)*D/(Q-1) < F(162, 100000)
a0, a1 = F(381966-1620, D), F(381967+1620, D)
gupper = F(1005, 1000)*a1*(1-a1)
assert a0 > F(380, 1000) and gupper < F(238, 1000)
assert gupper/(a0*(1-a0)) < F(1009, 1000)


def certify(n, l, r):
    # l and r in thousandths. On the zero-sum space use basis e_i-e_0.
    m = D**n
    zmid = (l+r)/2000
    Z = (l+r)*m//2000
    I = np.eye(n+1, dtype=int).astype(object)
    R = I[:, ::-1]
    T = np.array([[comb(j, i)*Q**i*(D-Q)**(j-i)*D**(n-j) if i <= j else 0
                   for j in range(n+1)] for i in range(n+1)], dtype=object)
    M = m*I - Z*R - T@R
    U = (I[:, 1:]-I[:, :1]).astype(float)
    guess = U@np.linalg.inv(np.array(M[1:, 1:]-M[1:, :1], float)/float(m))
    B = np.zeros((n+1, n+1), dtype=object)
    B[:, 1:] = np.rint(scale*guess).astype(int).astype(object)
    B[0, :] = -B[1:, :].sum(0)
    # Recompute both operator bounds from integer entries including inverse error.
    assert not any(B.sum(0))
    norm = F(signed_norm(B), 2*scale)
    residual = F(signed_norm(m*scale*I-B@M), 2*m*scale)
    drift = F(r-l, 2000)+F(2*n, D)
    radius = residual + norm*drift
    assert radius < 1
    cap = norm/(1-radius)
    # Different route through direct exact-q grid checks in floating point.
    seen = 0.
    for z in [l/1000, zmid, r/1000]:
        A = mat(n, q, z)
        op = np.column_stack([np.zeros(n+1), U@np.linalg.solve((A@U)[1:, :], np.eye(n))])
        seen = max(seen, signed_norm(op)/2)
        assert np.max(abs(A@op@U-U)) < 1.e-9
    assert seen <= float(cap)+1.e-9
    return cap, seen, residual


certs, alloc = [], []
delta = F(162, 100000)
C = F(1009, 1000)
risk = delta
levels = [F(0), delta]
for n in range(2, 7):
    high = ceil(1000*F(238000, 238000+380**2*n))
    rho = F(n, 1000)*C/(1-(n-1)*(C-1))
    worst = better = F(0)
    # Maximum cost for smaller inputs per label, and per squared label.
    first = max(levels[i]/i for i in range(1, n))
    second = max(levels[i]/(i*i) for i in range(1, n))
    m1 = F(620, 1000)*n*C
    m2 = m1*m1 + F(238, 1000)*n*C
    for left in range(0, high, 10):
        right = min(high, left+10)
        cap, check, residual = certify(n, left, right)
        # Upward rounding of operator bounds and risks at each stage.
        cap = F(ceil(cap*10**6), 10**6)
        worst = max(worst, cap*(rho+(1-F(left, 1000))*risk))
        z = F(left, 1000)
        extra = min((1-z)*max(levels), (m1-n*z)*first, (m2-n*n*z)*second)
        assert extra >= 0
        better = max(better, cap*(rho+extra))
        certs.append(dict(n=n, zlo=left/1000, zhi=right/1000,
                          grid=check, exact_upper=float(cap), inverse_residual=float(residual)))
    risk = min(F(1), max(risk, F(ceil(worst*10**6), 10**6)))
    levels.append(min(F(1), F(ceil(better*10**6), 10**6)))
    alloc.append(dict(n=n, z_ceiling=high/1000, binned_path=float(rho), unweighted=float(risk), TV_max=float(max(levels)),
                      action_W1_max=min(1, float(max(levels)+C-1))))
save(name+"-intervals", certs)
save(name+"-allocation", alloc)

# Real-level control. Unequal terminal sizes are recoverable from the amount.
ctrl = []
for r in [1.004, 1.008, 1.015]:
    levels = [1, r, 1+r]
    g = [p*q, p*q*r, p*q*(1+r*r)/(1+r)]
    eta = max(g[j]/g[i]-1 for i in range(3) for j in range(i, 3))
    ctrl.append(dict(kind="unequal", change=r-1, eta=eta, path=abs(p-q*q),
                     discrepancy=r-1, inside=eta <= .005))
base = [binom.pmf(np.arange(n+1), n, p) for n in range(4)]
for h in [.0001, .0005, .005, .025]:
    a = base[3]+h*np.array([-1., 3., -3., 1.])
    b = np.zeros(4)
    for i in range(4):
        b[:4-i] += a[i]*(a if i == 0 else base[3-i])[::-1]
    gap = sum(abs(np.cumsum(a-b)[:-1]))/3
    tv = sum(abs(a-base[3]))/2
    if gap <= .001:
        assert tv <= alloc[1]["TV_max"]
    ctrl.append(dict(kind="three", change=h, eta=0., path=gap,
                     discrepancy=tv, inside=gap <= .001))
save(name+"-controls", ctrl)

# Independent Monte Carlo for a sampling diagnostic, not the proof.
rng = np.random.default_rng(82005)
tr = []
for e in [.01, .005, .001]:
    N = ceil(2*log(4*6/.01)/e**2)
    z, y = rng.multinomial(N, base[3], size=(2, 4000)).astype(float)
    w = np.sum(abs(np.cumsum(z-y, axis=1)[:, :-1]), axis=1)/(3*N)
    tr.append(dict(epsilon=e, pairs=6, N_per_distribution=N, seed=82005, draws=4000,
                   mean=w.mean(), q99=np.quantile(w, .99), max=w.max()))
save(name+"-trials", tr)

fig, (a, b) = figure(name, "Locating the level is easier than fixing the probabilities", (10.9, 4.25))
for i, (e, eta, col) in enumerate([(.001, .005, blue), (.005, .02, orange)]):
    d, g, c = bounds(e, eta)
    for n in range(1, 7):
        a.plot([n, n], [0, 100*n*(c-1)], lw=6 if i else 9, color=col, alpha=.92,
               label=f"{e*100:g}% path, {eta*100:g}% noise" if n == 1 else None, zorder=2-i)
a.set(xlabel="Level", ylabel="Band width (% of smallest scale)",
      title="Action bands from relative errors")
a.legend(fontsize=9)
b.bar(range(1, 7), 100*np.array([float(delta)]+[x["unweighted"] for x in alloc]), color="#b8cbd8", label="First bound")
b.bar(range(1, 7), 100*np.array([float(delta)]+[x["TV_max"] for x in alloc]), color=blue, label="Using transmitted moments")
b.legend(fontsize=9)
b.set(xlabel="Largest level included", ylabel="Certified error ceiling (%)",
      title="Allocation error at 0.1% path, 0.5% noise")
finish(fig, name)
