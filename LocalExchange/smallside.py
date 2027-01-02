"""Two optical arms under separate spatial permutations. No common weight assumed."""
import itertools
from math import log, exp, ceil, sqrt
from scipy.special import logsumexp
from common import np, save, figure, finish, blue, orange, green, gray
name = "smallside"
cases = {"two": ([1., 1.], 0.), "unequal": ([1/3, 1/3, 4/3], 0.),
         "halves": ([.5]*4, 0.), "one_double": ([2.], 0.), "smooth": ([], 2.)}


def f(p, t, x):
    return log(1+p*np.expm1(t*x))/x if x else t*p


def cert(p, t):
    r = p*exp(t)/(1-p+p*exp(t))
    r2 = p*exp(2*t)/(1-p+p*exp(2*t))
    slope = t*r-f(p, t, 1)
    curvature = t**3*p*(1-r2)*(1-2*r2)/6
    return slope, curvature


def enumerate_law(p, case):
    w, d = case
    left, prob = [], []
    for mask in itertools.product([0, 1], repeat=len(w)):
        left.append(p*d + np.dot(mask, w))
        prob.append(p**sum(mask)*(1-p)**(len(w)-sum(mask)))
    return np.array(left), np.array(prob)


def calc(p, t, case):
    w, d = case
    x, a = enumerate_law(p, case)
    v = t*x-2*f(p, t, 1)
    z = logsumexp(v, b=a)
    logprod = sum(log(1-p+p*exp(t*u)) for u in w) + p*t*d-2*f(p, t, 1)
    Q = a@(x-2*p)**2/(p*(1-p))
    loss = sum(u*(u-1)**2 for u in w)+d
    s, c = cert(p, t)
    eps = 1.e-5
    fd = (f(p, t, 1+eps)-f(p, t, 1-eps))/(2*eps)
    assert max(abs(z-logprod), abs(fd-s), abs(Q-sum(u*u for u in w))) < 1.e-7
    if c > 0:
        assert z >= s*(Q-2)+c*loss-1.e-12
    return Q, loss, z, s*(Q-2)+c*loss


rows, mem, ctrl = [], [], []
for p, t in [(.2, .6), (.1, .4*log(9)), (.3, .4*log(7/3)), (.5, .6)]:
    stats = {}
    for mode, case in cases.items():
        q, d, z, bound = calc(p, t, case)
        stats[mode] = z
        rows.append(dict(p=p, t=t, component=mode, Q=q, loss=d,
                         growth=z, lower_if_applicable=bound, valid=p < .5))
    a, b = stats["halves"], stats["one_double"]
    for L in [1, 2, 8, 32, 128]:
        common = logsumexp([a*L, b*L], b=np.array([2/3, 1/3]))/L
        indep = logsumexp([a, b], b=np.array([2/3, 1/3]))
        assert common+1.e-14 >= indep
        mem.append(dict(p=p, length=L, Qmean=2., loss_mean=1.,
                        independent=indep, same_profile=common,
                        tangent_avg=(2*a+b)/3, bound=cert(p, t)[1]))
    if p == .5:
        lo, hi = 2*stats["unequal"], logsumexp([2*a, 2*b], b=np.array([2/3, 1/3]))
        assert stats["unequal"] < 0 and indep < 0  # both first M=2 controls missed on the same side
        fraction = np.expm1(hi)/(np.expm1(hi)-np.expm1(lo))
        assert 0 < fraction < 1
        ctrl.append(dict(control="balanced", p=p, total=4, low=lo, high=hi,
                         low_fraction=fraction, mean_exp=fraction*exp(lo)+(1-fraction)*exp(hi)))
save(name+"-data", rows)
save(name+"-memory", mem)

# One large weight plus small ones. Both profiles have Q=M, same M.
p, t = .2, .6
giant = 100
halves = 4*giant*(giant-1)
M = giant+halves//2
lo = giant*(f(p, t, giant)-f(p, t, 1))+halves*.5*(f(p, t, .5)-f(p, t, 1))
hi = calc(p, t, cases["unequal"])[2]
assert M == giant**2+halves/4 and lo < 0 < hi
fraction = np.expm1(hi)/(np.expm1(hi)-np.expm1(lo))
ctrl.append(dict(control="above_cap", p=p, total=M, low=lo, high=hi,
                 low_fraction=fraction, mean_exp=fraction*exp(lo)+(1-fraction)*exp(hi)))
save(name+"-controls", ctrl)

# Independent worst-case block bounds. General spectral allowance t W for each log mean.
gap = calc(p, t, cases["unequal"])[2]
alpha = .01
power = []
for W in [0., .002, .01, .1, 1.]:
    L = int(2*t*W/gap)+1
    # Always choose L=1 when allowed. Record the price even with tiny margins.
    a = t*W
    b = L*gap-t*W
    logrange = 2*L*(t-f(p, t, 1))+t*W+np.log1p(-exp(-2*L*t-2*t*W))
    logdiff = b+np.log(-np.expm1(a-b))
    logN = (log(2*log(1/alpha))+2*(logrange-logdiff))/log(10)
    power.append(dict(width=W, length=L, log_cap=a, log_floor=b,
                      cutoff=(exp(a)+exp(b))/2, log10_blocks=logN,
                      blocks=ceil(10**logN) if logN < 14 else "see_log10"))
save(name+"-power", power)
seed = 82001
rng = np.random.default_rng(seed)
trials = []
for mode in ["two", "unequal"]:
    x, a = enumerate_law(p, cases[mode])
    reps = 2000
    N = power[0]["blocks"]
    counts = rng.multinomial(N, a, size=reps)
    values = np.exp(t*x-2*f(p, t, 1))
    estimates = counts@values/N
    trials.append(dict(model=mode, seed=seed, n=N, repeats=reps,
                       estimate=estimates.mean(), analytic=a@values,
                       se=estimates.std(ddof=1), rejected=sum(estimates > power[0]["cutoff"])))
save(name+"-trials", trials)

fig, (a, b) = figure(name, "How an unequal split reveals unequal pieces", (10.7, 4.15))
w = np.linspace(0, 2, 301)
for p, col, label in [(.2, blue, "20% left"), (.5, orange, "50% left")]:
    s = cert(p, t)[0]
    y = np.array([f(p, t, x)-f(p, t, 1)-s*(x-1) for x in w])
    a.plot(w, 1000*y, color=col, label=label)
a.axhline(0, color=gray, lw=.8)
a.set(xlabel="Size in candidate units", ylabel="Gap above tangent (thousandths)",
      title="The curve bends the other way at balance")
a.legend()
for key, col, label in [("same_profile", green, "Same profile for whole train"),
                        ("independent", blue, "Independent profiles"),
                        ("tangent_avg", orange, "Average conditional log")]:
    sample = [v for v in mem if v["p"] == .2]
    b.plot([v["length"] for v in sample], [v[key] for v in sample], "o-", color=col, label=label)
b.set(xlabel="Pulses per train", xscale="log", ylabel="Log growth per launch",
      title="Linked sizes can increase the signal")
b.legend(fontsize=9)
finish(fig, name)
