"""Direct path versus a reference first. Algebraic orbit, simultaneous solve and response iteration."""
from math import sqrt, ceil, log, comb
from scipy.stats import binom
from common import np, save, figure, finish, blue, orange, gray, green
name = "threefractions"
phi = (1+sqrt(5))/2
q = phi-1
seed = 82004
rng = np.random.default_rng(seed)


def positive(a, b):
    # Sign of a+b*phi via (2a+b)+b sqrt(5), integers throughout.
    z = 2*a+b
    if b == 0:
        return z > 0
    if z*b >= 0:
        return b > 0
    return (z*z > 5*b*b) if z > 0 else (z*z < 5*b*b)


def orbit(m, d):
    a, b = m, 0
    points, seen = [], {}
    while (a, b) not in seen:
        seen[a, b] = len(points)
        flip = positive(2*a-d, 2*b)
        points.append((a, b, (a+b*phi)/d, flip))
        if flip:
            a, b = d-a, -b
        a, b = b, a+b
    return points, seen[a, b]


def law(n, t, variant):
    if variant == "whole":
        v = np.zeros(n+1)
        v[0] += 1-t
        v[n] += t
        return v
    if variant == "squared":
        t = t**2/(t**2+(1-t)**2)
    return binom.pmf(np.arange(n+1), n, t)


def update(arr, nodes, nxt, probs, cap):
    r = np.zeros_like(arr)
    for n in range(cap+1):
        for k in range(n+1):
            r[:, n, :k+1] += probs[n, k]*arr[nxt, k, :k+1]
        flip = [node[3] for node in nodes]
        r[flip, n, :n+1] = r[flip, n, :n+1][:, ::-1]
    return r


def norm(arr):
    cap = arr.shape[1]-1
    return max(np.max(np.sum(abs(np.cumsum(arr[:, n, :n], axis=1)), axis=1))/n
               for n in range(1, cap+1))


def simultaneous(nodes, nxt, cap):
    # Unknown probabilities at every node and size, including the last outcome.
    index = [(j, n, i) for j in range(len(nodes)) for n in range(1, cap+1)
             for i in range(n+1)]
    key = {s: i for i, s in enumerate(index)}
    mat, vec = np.eye(len(index)), np.zeros(len(index))
    for row, (j, n, i) in enumerate(index):
        h = n-i if nodes[j][3] else i
        for k in range(h, n+1):
            w = comb(n, k)*q**k*(1-q)**(n-k)
            if k == 0:
                vec[row] += w
            else:
                mat[row, key[nxt[j], k, h]] -= w
    x = np.linalg.solve(mat, vec)
    return max(abs(x[row]-binom.pmf(i, n, nodes[j][2])) for row, (j, n, i) in enumerate(index))


rows, fits, conv, controls = [], [], [], []
cap = 5
probs = np.array([binom.pmf(np.arange(cap+1), n, q) for n in range(cap+1)])
for m, d in [(1, 2), (7, 10), (1, 3), (1, 10), (9, 10), (2, 5)]:
    nodes, loop = orbit(m, d)
    nxt = list(range(1, len(nodes))) + [loop]
    for j, (a, b, x, flip) in enumerate(nodes):
        y = nodes[nxt[j]][2]
        assert abs(q*y-min(x, 1-x)) < 1.e-12
        rows.append(dict(m=m, d=d, node=j, a=a, b=b, x=x, reflected=flip,
                         next_node=nxt[j], next_fraction=y))
    def family(label):
        out = np.zeros((len(nodes), cap+1, cap+1))
        for i, (_, _, t, _) in enumerate(nodes):
            for n in range(cap+1):
                out[i, n, :n+1] = law(n, t, label)
        return out
    ideal = family("ideal")
    rec = lambda a: update(a, nodes, nxt, probs, cap)
    inst = simultaneous(nodes, nxt, cap)
    res = norm(ideal-rec(ideal))
    # A completely dark initial family, then update every node without using ideal.
    trial = np.zeros_like(ideal)
    trial[:, :, 0] = 1.
    wave = np.zeros(len(nodes))
    angles = np.array([v[2] for v in nodes])
    for k in range(61):
        if k in [0, 1, 2, 3, 5, 10, 15, 20, 30, 40, 50, 60]:
            dist = norm(ideal-trial)
            wdist = max(abs(angles-wave))
            assert max(dist, wdist) <= q**k+1.e-12
            conv.append(dict(m=m, d=d, depth=k, packets=dist, wave=wdist, bound=q**k))
        if k != 60:
            trial = rec(trial)
            wave = np.where([v[3] for v in nodes], 1-q*wave[nxt], q*wave[nxt])
    assert max(dist, wdist, inst, res) < 1.e-9
    fits.append(dict(m=m, d=d, nodes=len(nodes), prefix=loop, period=len(nodes)-loop,
                     max_n=cap, solve_error=inst, identity=res, iterate=dist, wave=wdist))
    for mode in ("whole", "squared", "contamination"):
        target = family(mode) if mode != "contamination" else .986*ideal+.014*family("whole")
        eps, err = norm(rec(target)-target), norm(target-ideal)
        assert err <= eps/(1-q)+1.e-12
        controls.append(dict(m=m, d=d, model=mode, residual=eps,
                             max_error=err, ceiling=eps/(1-q)))
save(name+"-data", fits)
save(name+"-orbit", rows)
save(name+"-iterate", conv)
save(name+"-controls", controls)

# Same pass probability per unit. Two rates for the registered comparison.
t = .5/q
bias = .01
raw_gap = .5-q*q*t
gap = raw_gap-4*bias
N = ceil(4*log(100)/gap**2)
cut = ceil(N*raw_gap/2)
trials = []
for mode, direct, cascade in [("ideal", .25, .25), ("whole", .5, q**2*t),
                              ("tagged", .3, q*q*(.3/(q*q))), ("null_bias", .25+bias, .25-bias),
                              ("alt_bias", .5-bias, q*q*t+bias)]:
    # A tag in the cascade overrides the normal second response. Select both if
    # two arrived with probability .3/q^2, or one if one arrived with probability
    # .4/(2q(1-q)). Otherwise select none. This needs no extra supply.
    assert .3 < q*q and .4 < 2*q*(1-q)
    repeats = 20000
    d = rng.binomial(N, direct, repeats)-rng.binomial(N, cascade, repeats)
    trials.append(dict(model=mode, prob_direct=direct, prob_routed=cascade, N_each=N,
                       cut=cut, mean_delta=d.mean()/N, se=d.std(ddof=1)/N,
                       rejected=sum(d >= cut), repeats=repeats, seed=seed))
save(name+"-trials", trials)
fig, (a, b) = figure(name, "One reference connects different splitter settings", (11., 4.35))
for m, d, col, label in [(1, 2, blue, "50% target"), (7, 10, orange, "70% target")]:
    pts, start = orbit(m, d)
    vals = [v[2] for v in pts]
    a.plot(range(len(vals)+1), vals+[vals[start]], "o-", color=col, label=label,
           markersize=4 if m == 7 else 7)
a.set(xlabel="Comparison number", ylabel="Fraction selected", ylim=(-.02, 1),
      title="The list returns to its starting point")
a.legend(ncol=2, fontsize=9, loc="upper center")
sub = [v for v in conv if v["m"] == 1 and v["d"] == 2]
b.semilogy([v["depth"] for v in sub], [v["bound"] for v in sub], color=green, label="Worst-case bound")
b.semilogy([v["depth"] for v in sub], [v["packets"] for v in sub], "o", color=blue, label="From a dark start")
b.set(xlabel="Number of reference passes in the calculation", ylabel="Normalized transport error",
      title="Each pass reduces the unresolved amount")
b.legend(fontsize=9)
finish(fig, name)
