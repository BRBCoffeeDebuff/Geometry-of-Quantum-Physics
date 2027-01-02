"""Recovering an incoming law from currents. All optical weights in units of b."""
from math import sqrt
from scipy.stats import binom
from common import np, save, figure, finish, blue, orange, green, gray
name = "stillcurve"


def laws(p):
    q = 1-p
    # Stop immediately on a left. Match the resulting total distribution in all controls.
    return {
        "packets": [(p*p, 1, 0), (p*q, 0, 1), (q*p*p, 2, 0),
                    (2*p*q*q, 1, 1), (q**3, 0, 2)],
        "stop": [(p, 1, 0), (q*p, 1, 1), (q*q, 0, 2)],
        "fractional": [(a*r, p*s+z*sqrt(s), q*s-z*sqrt(s))
                       for a, s in [(p, 1), (q, 2)] for r, z in [(p, q), (q, -p)]],
        "smooth": [(p, p, q), (q, 2*p, 2*q)]}


def growth(d, t, u):
    return np.log(sum(a*np.exp(t*x+u*y) for a, x, y in d))


def stored(d, t, u, L):
    # Each arm saves half its latest input. At first launch stores are empty.
    return ((L-1)*growth(d, t, u)+growth(d, t/2, u/2))/L


def g(p, t, u):
    return np.log(p*np.exp(t)+(1-p)*np.exp(u))


mom, finite, scan = [], [], []
for p in [.5, .3]:
    q = 1-p
    for mode, d in laws(p).items():
        assert min(min(x, y) for a, x, y in d) >= -1.e-14
        assert abs(sum(a for a, x, y in d)-1) < 1.e-14
        mean = sum(a*(x+y) for a, x, y in d)
        h = .003
        f = lambda t: growth(d, q*t, -p*t)
        var = sum(a*(q*x-p*y)**2 for a, x, y in d)
        assert abs(sum(a*(q*x-p*y) for a, x, y in d)) < 1.e-13
        v = (-f(2*h)+16*f(h)-30*f(0)+16*f(-h)-f(-2*h))/(12*h*h)
        assert abs(v-var) < 1.e-7
        zeros, curves = [], []
        for r in np.linspace(.03, .97, 95):
            t, u = np.log(r/p), np.log((1-r)/q)
            z = growth(d, t, u)
            off = growth(d, t+.4, u+.4)-growth(d, .4, .4)
            zeros.append(z)
            curves.append(off)
            scan.append(dict(p=p, model=mode, r=r, neutral=z, shifted=off))
        if mode in ("packets", "stop"):
            assert max(np.abs(zeros)) < 1.e-12
        if mode == "packets":
            assert max(np.abs(curves)) < 1.e-12
        mom.append(dict(p=p, model=mode, mean=mean, var=var, fd=v,
                        inferred_step=var/(p*q*mean), neutral_max=max(np.abs(zeros)),
                        shifted_max=max(np.abs(curves))))
        t, u = .45, -.34
        target = g(p, t, u)
        for L in [1, 4, 16, 64, 256]:
            F = growth(d, t, u)
            FL = stored(d, t, u, L)
            err = abs(F-FL)
            assert err <= (abs(t)+abs(u))/L + 1.e-12
            finite.append(dict(p=p, model=mode, length=L, growth=F, observed=FL,
                               error=err, bound=(abs(t)+abs(u))/L,
                               rel_error=FL-stored(d, target, target, L),
                               rel_bound=(abs(t)+abs(u)+2*abs(target))/L))
save(name+"-data", mom)
save(name+"-scan", scan)
save(name+"-finite", finite)

# Exact distribution by direct convolution and by conditioning on the unknown total.
L = 256
step = np.array([.125, .25, .25, .25, .125])
w = np.array([1.])
for _ in range(L):
    w = np.convolve(w, step)
ix = np.arange(-2*L, 2*L+1)
ns = L+np.arange(L+1)
pw = binom.pmf(ns-L, L, .5)
def tail(k):
    v = w[ix >= k].sum()
    alt = pw@binom.sf(np.ceil((ns+k)/2)-1, ns, .5)
    assert abs(v-alt) < 1.e-12
    return v


cap = 2*tail(22)
sharp = tail(21)+tail(22)
P, alpha = 100, .01
cut = max(k for k in range(P+1) if binom.cdf(k, P, cap) <= alpha)
save(name+"-power", [dict(length=L, blocks=P, threshold=20, general_floor=cap,
                            independent_fill_floor=sharp, cut=cut,
                            size=binom.cdf(cut, P, cap),
                            next_size=binom.cdf(cut+1, P, cap),
                            power_smooth=1., power_at_rate_01=binom.cdf(cut, P, .1))])
seed, reps = 81026, 16000
rng = np.random.default_rng(seed)
trs = []
for mode, d in laws(.5).items():
    a, x, y = np.array(d).T
    count = rng.multinomial(L-1, a, size=reps)
    last = rng.choice(len(a), reps, p=a)
    X, Y = count@x+x[last]/2, count@y+y[last]/2
    step_est = (X-Y).var(ddof=1)/(X+Y).mean()
    prob = np.mean(abs(X-Y) >= 20)
    trs.append(dict(model=mode, seed=seed, blocks=reps, length=L,
                    mean_paid=(X+Y).mean(), step=step_est, exceed=prob,
                    se=sqrt(prob*(1-prob)/reps)))
save(name+"-trials", trs)
fig, ax = figure(name, "One noise reading cannot establish a packet law", (10.9, 4.25))
for mode, col, label, sty in [("smooth", gray, "Equal division", "-"),
                              ("fractional", orange, "Fractional", "-"),
                              ("packets", blue, "Binomial", "-"),
                              ("stop", green, "Stopped coin", "--")]:
    rows = [v for v in scan if v["model"] == mode and v["p"] == .5]
    for a, key in zip(ax, ["neutral", "shifted"]):
        a.plot([v["r"] for v in rows], [v[key] for v in rows],
               sty, color=col, label=label)
for a, title in zip(ax, ["On the zero curve", "With both weights shifted by 0.4"]):
    a.set(title=title, xlabel="Curve parameter", ylabel="Log growth residual per launch")
    a.grid(alpha=.16)
ax[0].legend(loc="lower center", fontsize=9, ncol=2)
finish(fig, name)
