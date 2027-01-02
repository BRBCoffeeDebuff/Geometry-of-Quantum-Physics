"""Private fraction tags. Direct optical matrices and a separate latent-label simulation."""
from math import ceil, comb, log, sqrt
from scipy.linalg import expm
from scipy.integrate import quad
from common import np, save, figure, finish, blue, orange, green, gray
name = "tagthepulse"


def score(p, u, n):
    return (u+1-(n+2)*p)**2-(n+2)*p*(1-p)


def grid(n, h, phase):
    z, w = np.polynomial.legendre.leggauss(h)
    p, w = (1+z)/2, w/2
    weights = np.sqrt(np.arange(1, n+1)*np.arange(n, 0, -1))
    g = np.diag(weights, -1)-np.diag(weights, 1)
    st = np.array([expm(np.arcsin(np.sqrt(x))*g)[:, 0] for x in p])
    k = np.arange(n+1)
    angles = np.arange(phase)*(2*np.pi/phase)
    waves = st[:, None, :]*np.exp(1j*angles[None, :, None]*k)
    rho = np.einsum("xti,xtj->xij", waves, waves.conj())/phase
    off = rho.copy()
    off[:, k, k] = 0
    ps = np.abs(st)**2
    worst = 0.
    for u in (0., n*.371, n):
        estim = (w*score(p, u, n))@ps*(n+1)
        worst = max(worst, max(abs(estim-(u-k)**2)))
    # A coherent effect assigning n to the symmetric 0/1 superposition.
    rate = (.5*(rho[:, 0, 0]+rho[:, 1, 1])+rho[:, 0, 1]).real
    avg = w@(score(p, 0, n)+rate*(score(p, n, n)-score(p, 0, n)))
    risk = np.mean(k**2+np.where(k <= 1, .5*(n*n-2*n*k), 0))
    return worst, np.max(abs(off)), avg-risk


checks = []
for n in [5, 1, 2, 8, 13]:
    # Independent integration of binomial mass against the score.
    err = 0.
    for k in range(n+1):
        u = n*.371
        val = quad(lambda z: (n+1)*comb(n, k)*z**k*(1-z)**(n-k)*score(z, u, n),
                   0, 1, epsabs=1.e-12, epsrel=1.e-12)[0]
        err = max(err, abs(val-(u-k)**2))
    for h, phases in [(ceil((n+3)/2), n+1), (ceil((n+3)/2)-1, n+1), (80, 1)]:
        diff, off, shift = grid(n, h, phases)
        if h == ceil((n+3)/2):
            assert max(diff, err, off, abs(shift)) < 1.e-10
        checks.append(dict(n=n, fractions=h, phases=phases, direct_error=diff,
                           quad_error=err, coherence=off, effect_shift=shift))
save(name+"-data", checks)

n, L, alpha = 5, 50000, .01
width = (n+1)**2+(n+2)/4
radius = width*sqrt(log(2/alpha)/(2*L))
seed = 81025
rng = np.random.default_rng(seed)
p = rng.random(L)
k = rng.binomial(n, p)
j = rng.hypergeometric(k, n-k, 2)
out = []
ys = [("true", k), ("sample", n*j/2),
      ("delayed", np.r_[rng.integers(n+1), k[:-1]]),
      ("reversed", k[::-1]), ("leaked", np.clip((n+2)*p-1, 0, n))]
for variant, y in ys:
    estimate = score(p, y, n).mean()
    realized = np.mean((y-k)**2)
    out.append(dict(variant=variant, launches=L, seed=seed, realized=realized,
                    estimate=estimate, lower=estimate-radius, upper=estimate+radius,
                    halfwidth=radius, rejects=estimate-radius > .5))
    if variant != "leaked":
        assert abs(estimate-realized) < radius
save(name+"-trials", out)

# Condition on arbitrary fixed label and report arrays. No splitter simulation here.
coverage = []
M, size = 1000, 2048
for kind in ["all_low", "opposite", "scrambled"]:
    k = np.zeros(size, int) if kind == "all_low" else rng.integers(0, n+1, size)
    y = (rng.permutation(k) if kind == "scrambled" else n-k)
    realized = np.mean((y-k)**2)
    r = width*sqrt(log(2/alpha)/(2*size))
    v = []
    for i in range(M):
        t = rng.beta(k+1, n-k+1)
        v.append(np.mean(score(t, y, n))-realized)
    coverage.append(dict(labels=kind, length=size, repeats=M, seed=seed, radius=r,
                         misses=sum(abs(np.array(v)) > r), bias=np.mean(v),
                         sd=np.std(v, ddof=1)))
save(name+"-coverage", coverage)

fig, (a, b) = figure(name, "A private setting tests which pulse was paid", (10.7, 4.3))
t = np.linspace(0, 1, 251)
for k, c in [(0, blue), (2, green), (5, orange)]:
    a.plot(t, (n+1)*comb(n, k)*t**k*(1-t)**(n-k), color=c, label=f"{k} left")
a.set(xlabel="Secret left fraction", ylabel="Conditional density",
      title="Even an unseen count leaves a statistical trace")
a.legend()
for i, d in enumerate(out):
    b.errorbar(d["estimate"], i, xerr=radius, color=blue, fmt="o", capsize=4,
               label="Tag estimate, 99%" if i == 0 else None)
    b.scatter(d["realized"], i+.1, marker="x", color=orange, zorder=4,
              label="Simulated truth" if i == 0 else None)
b.axvline(0, color=gray, lw=.7)
b.set(yticks=range(5), yticklabels=["Exact", "Sample", "Late", "Reversed", "Leaked"],
      xlabel="Mean square error (units squared)", title="Same record, two ways of scoring it",
      ylim=(5.6, -.6))
b.legend(loc="lower right", fontsize=9)
finish(fig, name)
