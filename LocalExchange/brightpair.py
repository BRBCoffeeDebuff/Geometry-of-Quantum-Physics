"""Two settings, no sharp preparation. Check ordering and conditional division separately."""
from math import sqrt, exp
from scipy.integrate import quad
from scipy.stats import binom, poisson, beta, gamma
from common import np, save, figure, finish, blue, orange, green, gray
name = "brightpair"
seed = 82007
rng = np.random.default_rng(seed)

rows = []
for rate in [.125, .75, 2.5, 5.]:
    k = np.arange(50)
    P = poisson.pmf(k, rate)
    Q = np.convolve(P, P)[:len(k)]
    assert max(abs(Q-poisson.pmf(k, 2*rate))) < 1.e-12
    z = Q/P
    for n in range(20):
        lr = z[:n+1]*z[n::-1]
        cond = P[:n+1]*P[n::-1]
        cond /= cond.sum()
        gap = max(abs(cond-binom.pmf(np.arange(n+1), n, .5)))
        assert gap < 1.e-12 and np.ptp(np.log(lr)) < 1.e-10
        rows.append(dict(rate=rate, total=n, convolution=Q[n], bright=poisson.pmf(n, 2*rate),
                         min_ratio=lr.min(), max_ratio=lr.max(), split_error=gap))
save(name+"-data", rows)

# Irrational size ratio. Integer coordinates keep the support exact.
alt = []
for n in range(10):
    for j in range(n+1):
        alt.append(dict(units=n-j, big=j, total=n+j*(sqrt(2)-1),
                        log2_ratio_shifted=n, prob=poisson.pmf(n-j, 2)*poisson.pmf(j, 2)))
inv = [(r, t) for r in alt for t in alt if r["total"] < t["total"] and
       r["log2_ratio_shifted"] > t["log2_ratio_shifted"]]
assert any(r["units"] == 4 and t["big"] == 3 for r, t in inv)
save(name+"-order", alt)

# Matched totals in a continuous experiment. Orientation of an informative pair:
# larger total outside central half, smaller total inside. Which one was dim?
A, B = gamma(2), gamma(4)
lo, hi = 2., 4.
outside = [2*beta(i, i).cdf(.25) for i in (1, 2)]
ab = np.prod([F.cdf(hi)-F.cdf(lo) for F in (A, B)])
up = quad(lambda x: A.pdf(x)*(B.cdf(x)-B.cdf(lo)), lo, hi, epsabs=1.e-13)[0]
u = outside[0]*(1-outside[1])*up
v = (1-outside[0])*outside[1]*(ab-up)


def power(N, u, v):
    r = u+v
    j = np.arange(1, N+1)
    # isf gives least c-1 satisfying Pr(X>c-1)<=.01.
    cut = binom.isf(.01, j, .5)+1
    w = binom.pmf(j, N, r)
    size = w@binom.sf(cut-1, j, .5)
    rate = w@binom.sf(cut-1, j, u/r)
    return size, rate


def rounded(h):
    # Rounding both deposits. Keep a comparison only when the true order is certain.
    k = np.arange(int(hi/h)+2)
    x, y = np.meshgrid(k, k)
    total = x+y
    upper, lower = round(hi/h), round(lo/h)
    valid = (total >= lower) & (total <= upper)
    marks = (4*x < total) | (4*x > 3*total)
    probs = []
    for density in [gamma(1), gamma(2)]:
        ps = density.cdf((k+.5)*h)-density.cdf((k-.5)*h)
        mass = np.outer(ps, ps)
        pair = []
        for flag in [marks, ~marks]:
            keep = valid & flag
            pair.append(np.bincount(total[keep], weights=mass[keep], minlength=upper+2))
        probs.append(pair)
    (ao, ai), (bo, bi) = probs
    return ao[3:]@np.cumsum(bi)[:-3], bo[3:]@np.cumsum(ai)[:-3]


N = 40000
plans = []
for h in [0., .005, .01, .05, .1, .2]:
    pos, neg = rounded(h) if h else (u, v)
    size, rate = power(N, pos, neg)
    plans.append(dict(resolution=h, sets=N, plus=pos, minus=neg, informative=pos+neg,
                      dim_rate=pos/(pos+neg), null_at_matched_yield=size, power=rate))
assert plans[0]["power"] >= .99
save(name+"-power", plans)

trials = []
for model in ["continuous", "packets"]:
    pos = neg = 0
    trials_n = 1000000
    for i in range(20):
        if model == "continuous":
            a = rng.exponential(1., (50000, 2))
            b = rng.gamma(2., 1., (50000, 2))
        else:
            a = rng.poisson(1., (50000, 2))
            b = rng.poisson(2., (50000, 2))
        x, y = a.sum(1), b.sum(1)
        ok = (x >= lo) & (y >= lo) & (x <= hi) & (y <= hi)
        first = (4*a[:, 0] < x) | (4*a[:, 0] > 3*x)
        second = (4*b[:, 0] < y) | (4*b[:, 0] > 3*y)
        pos += np.sum(ok & first & ~second & (x > y))
        neg += np.sum(ok & second & ~first & (y > x))
    trials.append(dict(model=model, seed=seed, sets=trials_n, plus=pos/trials_n,
                       minus=neg/trials_n, informative=pos+neg, dim_higher=pos/(pos+neg)))
save(name+"-trials", trials)

fig, (a, b) = figure(name, "What two readings can tell us about brightness", (10.9, 4.15))
a.scatter([v["total"] for v in alt], [v["log2_ratio_shifted"] for v in alt],
          s=24, color=blue)
a.plot([4., 3*sqrt(2)], [4, 3], "o-", lw=2.4, color=orange, label="Reversed order")
a.set(xlabel="Total amount", ylabel="Log₂ odds shift from vacuum",
      title="Two sizes can rank the larger total lower")
a.legend()
xx = np.linspace(0, 1, 251)
b.plot(xx, beta.pdf(xx, 1, 1), lw=2, color=blue, label="Dim")
b.plot(xx, beta.pdf(xx, 2, 2), lw=2, color=orange, label="Bright")
for l, r in [(0, .25), (.75, 1)]:
    b.axvspan(l, r, color=gray, alpha=.12)
b.set(xlabel="Fraction of total in the first reading", ylabel="Conditional density",
      title="A continuous model gives away the setting", ylim=(0, 1.95))
b.legend(ncol=2)
finish(fig, name)
