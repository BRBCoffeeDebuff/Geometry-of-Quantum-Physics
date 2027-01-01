"""Which likelihood information can be hidden in a sum?"""
from math import log, exp, sqrt, ceil, isqrt
from scipy.stats import poisson, binom
from common import np, save, figure, finish, blue, orange, green, gray
name = "hiddencount"
seed = 82008
rng = np.random.default_rng(seed)
powers = []
u = np.arange(40)
i, j = np.meshgrid(u, u)
dim = np.outer(poisson.pmf(u, 1.), poisson.pmf(u, 1.))
bright = np.outer(poisson.pmf(u, 2.), poisson.pmf(u, 2.))
m = (bright/dim)*exp(2)
assert np.max(abs(np.log2(m)-(i+j))) < 1.e-10
for k in range(11):
    for s in [0., .8]:
        actual = np.sum(dim*np.exp(-s*(i+j*sqrt(2)))*m**(-k))
        logphi = exp(-s)+exp(-s*sqrt(2))-2
        expected = exp(-2+(2+logphi)/2**k)
        assert abs(actual-expected) < 1.e-12
        powers.append(dict(k=k, s=s, observed=actual, prediction=expected,
                           vacuum=exp(-2), tail_mass_bound=2*poisson.sf(39, 1.)))
save(name+"-data", powers)


def rounded_index(i, j, d):
    # Index nearest to d*(i+j sqrt(2)); integer square root avoids false ties.
    h = np.array([(isqrt(8*(int(v)*d)**2)+1)//2 for v in range(int(j.max())+1)])
    return d*i+h[j]


rows, trials = [], []
for rate in [1., 3., 10., 30., 100., 300., 1000.]:
    a = max(0, int(rate-12*sqrt(rate)-16))
    b = ceil(rate+12*sqrt(rate)+16)
    v = np.arange(a, b+1)
    size = poisson.pmf(v, rate)
    mass = np.outer(size, size).ravel()
    i, j = np.meshgrid(v, v)
    i, j = i.ravel(), j.ravel()
    n = i+j
    for d in [1, 5, 20, 100]:
        z = rounded_index(i, j, d)
        prob = np.bincount(z, weights=mass)
        moment = np.bincount(z, weights=n*mass)
        est = np.divide(moment, prob, where=prob>0, out=np.zeros_like(moment))
        risk = np.sum((n-est[z])**2*mass)/(2*rate)
        # Off the rectangle estimates are clipped to [0, 2b]. Cauchy-Schwarz.
        tail = 2*(poisson.cdf(a-1, rate)+poisson.sf(b, rate))
        remainder = sqrt(tail*8*(poisson.moment(4, 2*rate)+(2*b)**4))/(2*rate)
        rows.append(dict(rate_each=rate, resolution=1/d, lower=risk,
                         upper=risk+remainder, tail_mass_bound=tail))
        if d in [1, 20]:
            x, y = rng.poisson(rate, (2, 150000))
            idx = rounded_index(x, y, d)
            guess = est[np.clip(idx, 0, len(est)-1)]
            loss = (x+y-guess)**2/(2*rate)
            trials.append(dict(rate=rate, resolution=1/d, seed=seed, n=len(x),
                               exact_truncated=risk, estimate=loss.mean(),
                               se=loss.std(ddof=1)/sqrt(len(x))))
save(name+"-resolution", rows)
save(name+"-trials", trials)

near = []
for d in [1, 10, 100, 1000]:
    for j in range(1, 100000):
        k = (isqrt(8*j*j)+1)//2
        if k > j and (isqrt(8*(j*d)**2)+1)//2 == d*k:
            near.append(dict(resolution=1/d, small_count=k, large_count=j,
                             gap=k-j, distance=abs(k-sqrt(2)*j)))
            break
save(name+"-near", near)

def event(r):
    success = exp(-4*r)*r**2
    allowed = exp(-4*r)*(2*r+2*r**2)
    return allowed, success/allowed


design = []
for t in [1., .25]:
    a, x = event(t)
    b, y = event(2*t)
    diff = y-x
    required = ceil(4*log(200)/diff**2)
    def get_count(prob):
        lo, hi = required-1, ceil(2*required/prob)
        while hi-lo > 1:
            mid = (lo+hi)//2
            if binom.cdf(required-1, mid, prob) <= .0025:
                hi = mid
            else:
                lo = mid
        return hi
    A, B = get_count(a), get_count(b)
    miss = binom.cdf(required-1, A, a)+binom.cdf(required-1, B, b)
    bound = exp(-required*diff**2/4)
    design.append(dict(dim_rate=t, dim_yield=a, bright_yield=b, dim_split=x,
                       bright_split=y, required_each=required, dim_pairs=A,
                       bright_pairs=B, cutoff=diff/2, size_bound=bound,
                       miss_bound=bound+miss))
save(name+"-power", design)
fig, (a, b) = figure(name, "A total can encode a count with unrealistic precision", (10.9, 4.15))
for k in [0, .8]:
    sub = [v for v in powers if v["s"] == k]
    a.plot([v["k"] for v in sub], [v["observed"] for v in sub], "o-",
           color=green if k else blue, label=f"Laplace weight {k}")
a.axhline(exp(-2), color=gray, ls="--", label="Empty probability")
a.set(xlabel="Inverse power index", ylabel="Weighted average",
      title="Inverse likelihoods isolate the empty result")
a.legend(fontsize=9)
for d, c in [(1., blue), (.2, orange), (.05, green)]:
    sub = [v for v in rows if v["resolution"]==d]
    b.semilogx([v["rate_each"] for v in sub], [v["lower"] for v in sub],
               "o-", color=c, label=f"Resolution {d}")
b.set(xlabel="Mean events per size", ylabel="Unresolved fraction of count variance",
      title="Rounding can hide the encoded count")
b.legend(fontsize=9)
finish(fig, name)
