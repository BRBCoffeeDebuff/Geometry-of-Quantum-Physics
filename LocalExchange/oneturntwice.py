"""A scalar lossless splitter used twice. Compare the two marginal distributions."""
from math import log, ceil, sqrt
from scipy.linalg import expm
from scipy.optimize import least_squares
from scipy.stats import binom
from common import np, save, figure, finish, blue, orange, green, gray
name = "oneturntwice"
q = (sqrt(5)-1)/2
p = 1-q
seed = 82003
rng = np.random.default_rng(seed)


def optical(n):
    k = np.arange(1, n+1)
    v = np.sqrt(k*(n+1-k))
    g = np.diag(v, -1)-np.diag(v, 1)
    return expm(np.arcsin(sqrt(p))*g)[:, 0]**2


def pair(v, smaller):
    n = len(v)-1
    P = np.zeros((n+1, n+1))
    for i, a in enumerate(v):
        P[i, :n+1-i] = a*(v if i == 0 else smaller[n-i])[::-1]
    return P


def response(P):
    a, b = P.sum(1), P.sum(0)
    k = np.arange(len(a))
    return dict(direct=k@a, twice=k@b, var_direct=k**2@a-(k@a)**2,
                var_twice=k**2@b-(k@b)**2, gap_three=(k**3)@(a-b),
                total_variation=np.abs(a-b).sum()/2, all_gap=a[-1]-b[-1])


def newlaw(x):
    y = np.exp(np.r_[x, 0.])
    return y/y.sum()


rows, checks = [], []
ref, fitted = [np.ones(1)], [np.ones(1)]
for n in range(1, 11):
    k = np.arange(n+1)
    truth, wave = binom.pmf(k, n, p), optical(n)
    ref.append(wave)
    def fun(x):
        v = newlaw(x)
        return v-pair(v, fitted).sum(0)
    candidates = []
    for j in range(6):
        opt = least_squares(fun, rng.normal(0, .55, n), bounds=(-20, 20),
                            ftol=1.e-14, xtol=1.e-14, gtol=1.e-14, max_nfev=700)
        v = newlaw(opt.x)
        err = max(np.abs(fun(opt.x)))
        candidates.append((err, v))
        checks.append(dict(n=n, start=j, residual=err, distance=max(abs(v-truth)),
                           optical=max(abs(wave-truth)), min_prob=v.min(),
                           status=opt.status, evaluations=opt.nfev))
    e, best = min(candidates, key=lambda a: a[0])
    fitted.append(best)
    assert max(abs(truth-wave)) < 1.e-9
    assert max(abs(pair(wave, ref).sum(0)-wave)) < 1.e-9
    assert max(abs(best-truth)) < 1.e-9
    for j in k:
        rows.append(dict(n=n, left=j, nonlinear=best[j], spin=wave[j], classical_count=truth[j],
                         residual=e))
save(name+"-data", rows)
save(name+"-fit", checks)

# Alternative three-count meter preserves the mean and variance, even on reuse.
v = ref[3]+.025*np.array([-1., 3., -3., 1.])
assert min(v) > 0
honest = pair(ref[3], ref)
altered = pair(v, ref)
# A memory reads the incoming parent tag, permitting an antithetic conditional coupling.
edges = np.r_[0, v.cumsum()]
hidden = np.zeros((4, 4))
for i in range(4):
    for j in range(4):
        hidden[i, j] = max(0, min(edges[i+1], 1-edges[j])-max(edges[i], 1-edges[j+1]))
assert abs(hidden[np.add.outer(np.arange(4), np.arange(4))>3]).sum() < 1.e-12
assert max(abs(hidden.sum(1)-v)) < 1.e-12
assert max(abs(hidden.sum(0)-v)) < 1.e-12
whole = [np.ones(1)]+[np.r_[q, np.zeros(n-1), p] for n in range(1, 4)]
cases = {"ordinary": honest, "same_two_moments": altered, "hidden_parent": hidden,
         "whole_or_zero": pair(whole[3], whole)}
controls = [dict(model=m, **response(z)) for m, z in cases.items()]
save(name+"-controls", controls)
save(name+"-pairs", [dict(model=m, small=i, twice=j, prob=z[i, j])
                     for m, z in cases.items() for i in range(4) for j in range(4-i)])
# Two distinguishable weights, recoverable from their sum at every node.
profiles = []
for weights in [[1.], [sqrt(2)], [1., sqrt(2)]]:
    s = sum(weights)
    h = {}
    for i in range(2**len(weights)):
        a = sum(w for j, w in enumerate(weights) if (i >> j) & 1)
        z = i.bit_count()
        h[a] = (p**z*q**(len(weights)-z), (q*q)**z*(1-q*q)**(len(weights)-z))
    var = sum((a-p*s)**2*r for a, (r, _) in h.items())
    profiles.append(dict(amount=s, noise_per_amount=var/s,
                         max_gap=max(abs(a-b) for a, b in h.values())))
save(name+"-unequal", profiles)

gap = response(altered)["all_gap"]
assert gap > 0
N = ceil(8*log(100)/gap**2)
cut = ceil(N*gap/2)
trials = []
for model, z in cases.items():
    pa = z[3, :].sum()
    pb = z[:, 3].sum()
    reps = 10000
    cnt = rng.multinomial(N, [pa, pb, 1-pa-pb], size=reps)
    differences = cnt[:, 0]-cnt[:, 1]
    trials.append(dict(model=model, N=N, cut=cut, gap=pa-pb,
                       se=sqrt((pa+pb-(pa-pb)**2)/N), seed=seed, repeats=reps,
                       mean=differences.mean()/N, rejects=sum(differences >= cut)))
save(name+"-trials", trials)

fig, (a, b) = figure(name, "One diversion and two transmissions have equal intensity", (11., 4.35))
a.plot([0, 1, 2, 3], [0, 0, 0, 0], color=blue, lw=4)
a.plot([1, 1.65], [0, .94], color=green, lw=4)
a.plot([2, 2.65], [0, -.94], color=gray, lw=3)
a.scatter([1, 2], [0, 0], s=130, color=orange, zorder=3)
a.text(.08, .09, "Input")
a.text(1.5, .09, "61.8%", ha="center")
a.text(1.65, 1.06, "Direct   38.2%", ha="center", color=green)
a.text(2.95, .12, "Twice   38.2%", ha="center", color=blue)
a.text(2.65, -1.13, "Remainder   23.6%", ha="center")
a.set(xlim=(-.1, 3.55), ylim=(-1.34, 1.33), title="The same splitter setting at each fork")
a.axis("off")
x = np.arange(4)
b.bar(x-.17, altered.sum(1), .34, color=green, label="Direct")
b.bar(x+.17, altered.sum(0), .34, color=blue, label="Twice")
b.set(xticks=x, xlabel="Units received", ylabel="Probability", ylim=(0,.62),
      title="A meter can match both mean and variance")
b.legend()
finish(fig, name)
