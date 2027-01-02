"""Displacing a positive amplitude. Direct compound-Poisson sums and Fourier inversion."""
from math import exp, sqrt, ceil, log
from scipy.stats import poisson, norm
from common import np, save, figure, finish, blue, orange, green, gray
name = "equalchange"
seed = 82009
rng = np.random.default_rng(seed)
sig = .25
cases = {"equal": [1.], "unequal": [.5, 1.5], "irrational": [.5, sqrt(2)]}


def grid(w, n, step):
    mu, sd = np.mean(w), np.sqrt(np.mean(np.square(w)))
    left = np.floor(mu*n*n-14*(sd*(n+1)+sig)-18)
    right = np.ceil(mu*(n+1)**2+14*(sd*(n+1)+sig)+18)
    return np.arange(left, right, step)


def invert(w, n, x, blank):
    # Fourier series for wrapped densities on a large interval. Independent of any limit.
    dx = x[1]-x[0]
    t = np.fft.rfftfreq(len(x), d=dx)*2*np.pi
    jump = np.mean([np.exp(-1j*v*t) for v in w], axis=0)
    phi = np.exp(n*n*(jump-1))
    if blank:
        phi -= exp(-n*n)
    readout = np.exp(-.5*sig*sig*t*t+1j*x[0]*t)
    mass = np.fft.irfft(phi*readout, n=len(x))
    assert mass.min() > -1.e-11 and abs(mass.sum()+blank*exp(-n*n)-1) < 1.e-11
    return np.maximum(0., mass)


def atoms(w, n, blank):
    rate = n*n/len(w)
    k = np.arange(int(ceil(rate+13*sqrt(rate)+22))+1)
    p = poisson.pmf(k, rate)
    loc, prob = np.array([0.]), np.array([1.])
    for v in w:
        loc = (loc[:, None]+v*k[None, :]).ravel()
        prob = (prob[:, None]*p[None, :]).ravel()
    tail = len(w)*poisson.sf(k[-1], rate)
    if blank:
        prob[0] = 0
    return loc, prob, tail


def direct(w, n, x, blank):
    loc, prob, tail = atoms(w, n, blank)
    # Integrate Gaussian peaks on the grid only within ten standard deviations.
    dx = x[1]-x[0]
    out = np.zeros(len(x))
    for a, v in zip(loc, prob):
        if v == 0:
            continue
        j, k = np.searchsorted(x, [a-10*sig, a+10*sig])
        out[j:k] += v*dx/(sig*np.sqrt(2*np.pi))*np.exp(-.5*((x[j:k]-a)/sig)**2)
    return out, tail+2*norm.sf(10)


def affinity(w, n, dx, blank=True, explicit=False):
    x = grid(w, n, dx)
    if explicit:
        f, tf = direct(w, n, x, blank)
        g, tg = direct(w, n+1, x, blank)
        tail = tf+tg
    else:
        f, g = [invert(w, a, x, blank) for a in [n, n+1]]
        tail = 0.
    lost = max(abs(1-f.sum()-blank*exp(-n*n)), abs(1-g.sum()-blank*exp(-(n+1)**2)))
    return np.sqrt(f*g).sum()+blank*exp(-.5*(n*n+(n+1)**2)), lost, tail


rows, checks = [], []
for mode, w in cases.items():
    eta = np.mean(w)**2/np.mean(np.square(w))
    for n in [0, 1, 2, 4, 8, 16, 32]:
        v, _, _ = affinity(w, n, 1/32)
        finer, _, _ = affinity(w, n, 1/64)
        plain, _, _ = affinity(w, n, 1/64, False)
        assert abs(v-finer) < 1.e-6
        if n <= 4:
            other, deficit, tail = affinity(w, n, 1/64, explicit=True)
            assert abs(finer-other) < 1.e-6
            checks.append(dict(model=mode, n=n, Fourier=finer, direct=other,
                               error=abs(finer-other), mass_error=deficit, omitted=tail))
        rows.append(dict(model=mode, n=n, affinity=finer, no_flag=plain, efficiency=eta,
                         limit=exp(-eta/2), vacuum=exp(-.5), refinement=abs(v-finer)))
save(name+"-data", rows)
save(name+"-checks", checks)

# Controls. Exact totals in the two irrational coordinates recover the number.
control = []
for n in [0, 1, 2, 4, 8, 16, 32]:
    upper = max(40, int((n+1)**2/2+14*(n+1)))
    k = np.arange(upper)
    affinity1 = np.sqrt(poisson.pmf(k, n*n/2)*poisson.pmf(k, (n+1)**2/2)).sum()
    assert abs(affinity1**2-exp(-.5)) < 1.e-10
    control.append(dict(n=n, irrational_exact=affinity1**2,
                        deterministic=exp(-(2*n+1)**2/(8*sig**2)) if n else 0.))
save(name+"-exact", control)

a = exp(-1.)
m = 1/(1-a)
r = sqrt(2*m-m*m)
vals, weights = np.array([0., m-r, m+r]), np.array([a, (1-a)/2, (1-a)/2])
assert abs(vals@weights-1) < 1.e-12 and abs(vals**2@weights-2) < 1.e-12
save(name+"-impostor", [dict(amount=v, prob=w) for v,w in zip(vals, weights)])

def rate(w, n):
    loc, prob, _ = atoms(w, n, False)
    return prob@norm.sf((72.5-loc)/sig)


pred = []
for label in ["equal", "unequal"]:
    x, y = [rate(cases[label], n) for n in [8, 9]]
    pred.append((x, y, y-x))
z0, z1 = pred[0][2], pred[1][2]
margin = z0-z1-.02
assert margin > 0
N = ceil(4*log(100)/margin**2)
cut = (z0+z1)/2
trials = []
for model, (x,y,z), bias in zip(["equal", "unequal"], pred, [.005, -.005]):
    reps = 30000
    t = rng.binomial(N, y-bias, size=reps)-rng.binomial(N, x+bias, size=reps)
    trials.append(dict(model=model, at8=x, at9=y, contrast=z, N_each=N, reject_below=cut,
                       seed=seed, repeats=reps, adverse_rejection=np.mean(t/N < cut),
                       sd=t.std(ddof=1)/N))
save(name+"-trials", trials)

fig, (a, b) = figure(name, "The same amplitude change on different backgrounds", (11., 4.25))
for (mode, label), col in zip([("equal", "One size"), ("unequal", "Two sizes"),
                               ("irrational", "Two irrationally related sizes")], [blue,orange,green]):
    sub = [v for v in rows if v["model"] == mode]
    a.plot([v["n"] for v in sub], [v["affinity"] for v in sub], "o-", color=col, label=label)
    a.axhline(sub[0]["limit"], color=col, ls=":", lw=1)
a.set(xscale="symlog", xlim=(-.13, 40), xticks=[0,1,2,4,8,16,32], xticklabels=[0,1,2,4,8,16,32],
      xlabel="Starting wave amplitude", ylabel="Statistical overlap", ylim=(.595,.746),
      title="Large overlap means harder to distinguish")
a.legend(fontsize=8.8, loc="upper left")
sub = [v for v in rows if v["model"]=="irrational"]
for key, label, c in [("affinity", "Blur with empty flag",green), ("no_flag", "Blur only",orange)]:
    b.plot([v["n"] for v in sub], [v[key] for v in sub], "o-", label=label, color=c)
b.axhline(exp(-.5), ls="--", label="Exact totals", color=blue)
b.set(xscale="symlog", xlim=(-.13, 40), xticks=[0,1,2,4,8,16,32], xticklabels=[0,1,2,4,8,16,32],
      xlabel="Starting wave amplitude", ylabel="Statistical overlap",
      title="The second size can hide in exact arithmetic", ylim=(.595,.795))
b.legend(fontsize=8.8, loc="upper right")
finish(fig, name)
