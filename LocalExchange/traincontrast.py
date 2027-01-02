"""Noise of independently prepared trains at fixed total action."""
from math import ceil, sqrt, log, exp
from scipy.stats import binom
from common import np, save, figure, finish, blue, orange, green, gray
name = "traincontrast"
q = (sqrt(5)-1)/2
p = 1-q
s = .25
seed = 82006
rng = np.random.default_rng(seed)


def convolve(a, n):
    b = np.array([1.])
    for _ in range(n):
        b = np.convolve(b, a)
    return b


def cosine(a, step, total):
    z = np.arange(len(a))*step/sqrt(total*s)
    return (a@np.cos(z))**2+(a@np.sin(z))**2


def contrast(a, step, x, n):
    u = 1/sqrt(n*x*s)
    v = np.arange(len(a))*step
    alpha = (a@v**2-(a@v)**2)/(s*x)
    predicted = abs(a@np.exp(1j*u*v))**(2*n)
    actual = cosine(convolve(a, n), step, n*x)
    bound = max(.5*alpha**2, alpha*x/(12*s))/n
    assert abs(predicted-actual) < 1.e-10
    assert abs(actual-exp(-alpha)) <= bound+1.e-10
    return actual, exp(-alpha), bound


rows, curves = [], []
for x, step, a, mode in [(1, 1., np.array([q, p]), "single"),
                          (2, 1., np.array([q*q, 2*q*p, p*p]), "two singles"),
                          (2, 2., np.array([q, p]), "one double"),
                          (sqrt(2), sqrt(2), np.array([q, p]), "irrational"),
                          (.01, .01, np.array([q, p]), "weak")]:
    for n in [1, 2, 4, 8, 16, 32, 64, 128, 256, 512]:
        c, e, bound = contrast(a, step, x, n)
        rows.append(dict(model=mode, amount=x, n=n, total=x*n, contrast=c,
                         limit=e, error=abs(c-e), bound=bound))
save(name+"-data", rows)

b = binom.pmf(np.arange(4), 3, p)
d = b+.025*np.array([-1., 3., -3., 1.])
for n in [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048]:
    a, v = convolve(b, n), convolve(d, n)
    assert max(abs(a-binom.pmf(np.arange(3*n+1), 3*n, p))) < 1.e-10
    curves.append(dict(pulses=n, tv=np.abs(a-v).sum()/2,
                       ordinary=cosine(a, 1., 3*n), changed=cosine(v, 1., 3*n),
                       third_moment_gap_per_pulse=.15))
save(name+"-aggregate", curves)

u = 1/sqrt(128*s)
regular = abs(q+p*np.exp(1j*u))**256
double = abs(q+p*np.exp(2j*u))**128
gap = regular-double
tol = .01
margin = gap-4*tol
N = ceil(16*log(100)/margin**2)
# Each experiment uses N independent differences with values in [-2,2].
assert margin > 0 and exp(-N*margin**2/16) <= .01
save(name+"-power", [dict(regular=regular, double=double, gap=gap, cutoff=gap/2,
                            systematic_each=tol, N=N, total_trains=4*N,
                            alpha=exp(-N*margin**2/16))])
trials = []
for mode in ["ordinary", "one_double", "linked_slots"]:
    means = []
    for i in range(20):
        shape = (2, 50, N)
        a = rng.binomial(128, p, shape)
        if mode == "ordinary":
            b = rng.binomial(128, p, shape)
        elif mode == "one_double":
            b = 2*rng.binomial(64, p, shape)
        else:
            b = 128*rng.binomial(1, p, shape)
        score = np.cos(u*(a[0]-a[1]))-np.cos(u*(b[0]-b[1]))
        means.extend(np.mean(score, axis=1))
    means = np.array(means)
    trials.append(dict(model=mode, seed=seed, N=N, reps=len(means),
                       mean=means.mean(), sd=means.std(ddof=1),
                       adverse_reject=np.mean(means+(.02 if mode=="ordinary" else -.02) > gap/2)))
save(name+"-trials", trials)

fig, (a, b) = figure(name, "What the total of a long train can hide", (10.9, 4.15))
for label, c, desc in [("single", blue, "One unit"), ("one double", orange, "Double unit"),
                       ("irrational", green, "Size √2")]:
    v = [r for r in rows if r["model"] == label]
    a.plot([r["n"] for r in v], [r["contrast"] for r in v], "o-", color=c, label=desc)
    a.axhline(v[-1]["limit"], color=c, ls=":", lw=1)
a.set(xlabel="Pulses per train", ylabel="Mean cosine", xscale="log",
      title="Different noise per unit stays visible", ylim=(0,.48))
a.legend(fontsize=9)
b.loglog([r["pulses"] for r in curves], [r["tv"] for r in curves], "o-", color=orange)
b.set(xlabel="Three-unit pulses per train", ylabel="Total variation distance",
      title="Different laws with matched noise converge")
b.grid(alpha=.18, which="both")
finish(fig, name)
