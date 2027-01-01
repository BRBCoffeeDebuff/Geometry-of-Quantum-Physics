"""Randomized continuous reference strengths. Pair and two-port warning rates."""
from scipy.stats import binom
from numpy.polynomial.legendre import leggauss
from common import np, save, figure, finish, blue, orange, green, gray

name = 'randomdial'
seed = 74008
rng = np.random.default_rng(seed)
tau = 2*np.pi
eps = .00005
alpha = .001


def fire(x):
    x = np.abs(np.asarray(x, float))
    t = np.maximum(x, .1)
    a = np.minimum(x, .1)**2
    return np.where(x < .1, a*(1/40-a/1680+a*a/120960-a**3/13305600),
                    .5-3*(t-np.sin(t))/t**3)


def arm(x, s):
    return abs((1-np.exp(1j*x*s))/2)**2


def make(split=0., v=tau, rel=.5):
    return np.array([(.25, 0, 0), (.7*(.75-split), v, 0), (.3*(.75-split), 0, v),
                     (split, rel*v, (1-rel)*v)])


def pooled(law, factor=1.):
    p, l, r = law.T
    assert abs(p.sum()-1) < 1e-9 and np.all(law >= 0)
    return np.tile(p/3, 3), np.r_[l, factor*r, l+factor*r]


def stats(law, f=fire, factor=1.):
    p, x = pooled(law, factor)
    w = p*f(x)
    h = f(x[:, None]-x[None, :])
    mass, l, r = law.T
    return w.sum(), w@h@w, mass@(f(l)*f(factor*r))


cases = [('whole', make()), ('split', make(.10)), ('all_split', make(.75)),
         ('arbitrary_unit', make(v=3.1)), ('near_zeros', make(.75, .01)),
         ('tiny_second', make(.75, rel=.0001)),
         ('near_return', make(.75, 5916652.5091, .4999997380275)),
         ('two_totals', np.array([(.25, 0., 0.), (.375, tau, 0.), (.375, 0., tau/2)])),
         ('rare_large', np.array([(.25, 0., 0.), (.75-1e-6, tau, 0.), (1e-6, 0., 1e7)]))]
rows = []
for label, law in cases:
    m, q, d = stats(law)
    w, l, r = law.T
    rows.append(dict(case=label, mean_phase=w@(l+r), first=m, warning=q, direct=d,
                     share_frequency=w@((l>0) & (r>0)), mean_smaller=w@np.minimum(l, r)))
assert abs(rows[0]['warning']) < 1e-9
assert abs(rows[1]['warning']-2*(.2/3)*(1.4/3)*fire(tau)*fire(tau/2)**2) < 1e-9
save(name+'-data', rows)

# Compare quadrature of complex reference arms against the closed form.
quad = []
samples = np.array([0, 1e-5, .099, .101, .4, 1., np.pi, tau, 25., 59., 121.])
for degree in [8, 16, 32, 64, 128, 256]:
    x, w = leggauss(degree)
    s = (1+x)/2
    wt = w*1.5*(1-s)**2
    def f(u):
        return arm(np.asarray(u)[..., None], s)@wt
    err = np.max(abs(f(samples)-fire(samples)))
    qe = abs(stats(make(.1), f)[1]-rows[1]['warning'])
    quad.append(dict(degree=degree, max_error=err, warning_error=qe))
    if degree == 256:
        assert max(err, qe) < 1e-9
save(name+'-quadrature', quad)

# One comparison for each outcome. A grid can hide every activation exactly.
grid = []
for n in [8, 32, 128, 512, 2048, 8192]:
    s = np.arange(n+1)/n
    edges = np.r_[0, (s[1:]+s[:-1])/2, 1.]
    mass = -np.diff((1-edges)**3)
    def f(u):
        return arm(np.asarray(u)[..., None], s)@mass
    q = stats(make(.1), f)[1]
    m = tau/2
    alias = make(.75, 2*tau*n)
    qa = stats(alias, f)[1]
    assert qa < 1e-9 and abs(q-rows[1]['warning']) <= m/n
    grid.append(dict(intervals=n, rounded_rate=q, rounded_error=abs(q-rows[1]['warning']),
                     general_mean_limit=m/n, alias_total=2*tau*n,
                     analog_alias_rate=stats(alias)[1], digital_alias_rate=qa))
save(name+'-grid', grid)

# Independent draws are essential to the pair test.
bad = make(.1)
p, x = pooled(bad)
broken = [dict(control='independent', warning=stats(bad)[1]),
          dict(control='same_reading_twice', warning=p@(fire(x)**2*fire(x-x))),
          dict(control='store_erased_before_difference', warning=stats(bad)[0]**2*fire(0.)),
          dict(control='whole_gain_error', warning=stats(make(), factor=1.2)[1]),
          dict(control='fixed_setting_1', warning=stats(bad, lambda x: arm(x,1.))[1])]
save(name+'-controls', broken)

# Independent trial-level simulation. Amplitudes use individual random controls,
# never the closed-form average. Total counts are also simulated separately.
def simulate(law, n, legacy=False):
    p, l, r = law.T
    def draw():
        idx = rng.choice(len(p), n, p=p)
        choice = rng.integers(0, 3, size=n)
        return l[idx]*(choice != 1)+r[idx]*(choice != 0), l[idx], r[idx]
    x, left, right = draw()
    if legacy:  # Reproduce the failed first implementation, isolated below.
        l, r = left, right
    y, _, _ = draw()
    def event(x):
        s = 1-rng.random(n)**(1/3)
        return rng.random(n) < arm(x, s)
    a = event(x)
    return np.array([a.mean(), (a & event(y) & event(x-y)).mean(),
                     (event(left) & event(right)).mean()])


# Old code rebound the lookup arrays after the first draw, changing the second law.
# Preserve the falsification and replay with the same seed after fixing the lookup.
failed = []
for label, law in cases[:3]:
    actual = simulate(law, 262144, legacy=True)[1]
    expected = stats(law)[1]
    limit = 5*np.sqrt(expected*(1-expected)/262144)+.0001
    failed.append(dict(case=label, invalid_pair_rate=actual, expected=expected,
                       tolerance=limit, passes=int(abs(actual-expected)<=limit)))
assert failed[-1]['passes'] == 0
save(name+'-failed', failed)
rng = np.random.default_rng(seed)
direct = []
for label, law in cases[:5]+cases[6:8]:
    n = 262144
    theory = np.array(stats(law))
    freq = simulate(law, n)
    assert np.all(abs(freq-theory) <= 5*np.sqrt(theory*(1-theory)/n)+.0001)
    direct.append(dict(case=label, n=n, first=freq[0], pair=freq[1], direct=freq[2]))
save(name+'-launches', direct)

# Under the exclusive null the ideal probability of a warning is zero.
power, trials = [], []
reps = 20000
for n in (4096, 65536):
    k = int(binom.isf(alpha, n, eps))+1
    assert binom.sf(k-1, n, eps) <= alpha < binom.sf(k-2, n, eps)
    for label, truth in [('whole', 0.), ('split', rows[1]['warning'])]:
        rate = eps if label == 'whole' else max(0., truth-eps)
        p = binom.sf(k-1, n, rate)
        counts = rng.binomial(n, rate, size=reps)
        obs = (counts >= k).mean()
        assert abs(obs-p) <= 5*np.sqrt(p*(1-p)/reps)+.0001
        power.append(dict(case=label, n_pairs=n, ideal=truth, biased=rate,
                          threshold=k, exact_rejection=p, zero_upper=1-alpha**(1/n)+eps))
        trials.append(dict(case=label, n_pairs=n, repeats=reps, first_count=int(counts[0]),
                           rejection=obs))
save(name+'-power', power)
save(name+'-trials', trials)

# Bounds at arbitrary scales, including large gains and atoms.
bounds = []
for h in (1., np.pi/2, np.pi, tau, 10.):
    worst = 1.
    for _ in range(300):
        z = 10**rng.uniform(-2, 4)
        p = rng.dirichlet(np.ones(5))
        l, r = rng.exponential(z, (2, 5))
        law = np.array([p, l, r]).T
        m, q, d = stats(law)
        split = p@(np.minimum(l, r) >= h)
        worst = min(worst, d-split*fire(h)**2, q-split*m*fire(h)*fire(h/2)/3)
    assert worst >= -1e-9
    limit = 1-alpha**(1/65536)+eps
    bounds.append(dict(min_port=h, min_slack=worst, marginal_lower_assumed=.18,
                       pair_upper=min(1., 3*limit/(.18*fire(h)*fire(h/2))),
                       direct_upper=min(1., limit/fire(h)**2)))
save(name+'-bounds', bounds)

fig, (ax, bx) = figure(name, "A random phase setting removes distant blind spots", (10, 4.1))
s = np.linspace(0, 18, 601)
ax.plot(s, arm(s, 1.), color=gray, lw=1.5, label="Fixed strength")
ax.plot(s, fire(s), color=blue, lw=2.4, label="Random strength")
ax.set(xlim=(0, 18), ylim=(-.015, 1.19), xlabel="Amount in base phase units",
       ylabel="Reference firing probability", title="A single stored amount")
ax.legend(loc="upper center", fontsize=9, ncol=2)
angles = np.linspace(.02, 35, 450)
for split, col, label in [(0., gray, "Whole"), (.10, blue, "10% split"), (.75, orange, "75% split")]:
    y = np.array([stats(make(split, v))[1] for v in angles])
    bx.plot(angles, y*100, lw=2.3, color=col, label=label)
bx.set(xlabel="Active total in base phase units", ylabel="Pair warnings (%)",
       title="Two independent launches", xlim=(0, 35), ylim=(-.07, 3.5))
bx.legend(loc="upper left", fontsize=9)
finish(fig, name)
