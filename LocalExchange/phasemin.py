"""Fixed complex phase and minimum mean action, Note 74D."""
from scipy.optimize import brentq, linprog
from scipy.stats import binom
from common import np, save, figure, finish, blue, orange, green, gray

name = "phasemin"
rng = np.random.default_rng(74004)
theta = brentq(lambda t: np.tan(t/2)-t, 2, 3)
d, b = np.cos(theta), np.sin(theta)
c = 1-d
eps = .002
mu = .75


def envelope(z):
    """Region, principal phase size, probabilities for positive/negative phase."""
    x, y = z.real, z.imag
    if x < d:
        v = np.arccos(max(-1., x))
        u = 0 if x <= -1 else y/np.sin(v)
        return 'left', v, (1+u)/2, (1-u)/2
    if abs(y) <= (1-x)/theta + 1e-14:
        u = (1-x)/c
        return 'triangle', theta, (u+y/b)/2, (u-y/b)/2
    v = 2*np.arctan2(1-x, abs(y))
    p = (1-x)/(2*np.sin(v/2)**2)
    return 'cap', v, p if y > 0 else 0, p if y < 0 else 0


def answer(z):
    region, v, l, r = envelope(z)
    assert abs(1+l*np.expm1(1j*v)+r*np.expm1(-1j*v)-z) < 1e-9
    assert min(1-l-r, l, r) >= -1e-9
    return v*(l+r)


def record(label, z, k, amount):
    region, v, l, r = envelope(z)
    cost = answer(z)
    assert cost <= amount*k+1e-9
    return dict(source=label, kappa_a=k, x=z.real, y=z.imag, region=region,
                actual=amount, minimum=cost/k, gap=amount-cost/k, size_if_active=v/k if l+r > 1e-14 else '',
                blank=max(0., 1-l-r), plus=max(l, 0.), minus=max(r, 0.))


def source(k):
    return .25+.525*np.exp(1j*k)+.225*np.exp(-1j*k)


data = [record("unchanged", source(k), k, mu) for k in (theta, 1.8, .6, 2.95)]
for label, l, r in [('blank', 0, 0), ('positive', .9, 0), ('negative', 0, 1.7),
                    ('minus_one', np.pi, 0), ('cancel', .5, .5),
                    ('full_turn', 0, 2*np.pi), ('split', 2.7, .3)]:
    data.append(record(label, np.exp(1j*(l-r)), 1., l+r))
assert abs(data[0]['gap']) < 1e-9 and data[1]['gap'] > 0
save(name+'-data', data)
ks = np.sort(np.r_[np.linspace(.05, 4., 396), theta])
scan = [record("unchanged", source(k), k, mu) for k in ks]
save(name+'-scan', scan)

# Search the entire disk including the rim, and laws with excess full turns.
zset = np.r_[np.linspace(.1, 1, 10)[:, None]*np.exp(1j*np.linspace(-np.pi, np.pi, 501))].ravel()
checks = []
for z in zset:
    assert abs(answer(z)-answer(z.conjugate())) < 1e-9
rim = max(abs(answer(z)-abs(np.angle(z))) for z in zset[-501:])
assert rim < 1e-9
checks.append(dict(test="rim_max_error", cases=501, value=rim))
law = rng.exponential(size=(12000, 2, 7))*rng.uniform(.1, 20, (12000, 1, 1))
prob = rng.dirichlet(np.ones(7), size=len(law))
phase = (prob*np.exp(1j*(law[:, 0]-law[:, 1]))).sum(axis=1)
slack = (prob*law.sum(axis=1)).sum(axis=1) - np.array([answer(z) for z in phase])
assert min(slack) > -1e-9
checks.append(dict(test="random_law_min_slack", cases=len(law), value=min(slack)))

# Pointwise supporting planes on the principal arc.
u = np.linspace(-np.pi, np.pi, 4001)
for side, angles in [('cap', np.linspace(.004, theta, 301)),
                     ('left', np.linspace(theta, np.pi-.001, 301))]:
    worst = 1.
    for v in angles:
        co, si = np.cos(v), np.sin(v)
        if side == "cap":
            plane = (si-v*co)/(1-co)*(1-np.cos(u))+(v*si/(1-co)-1)*np.sin(u)
        else:
            plane = v-(np.cos(u)-co)/si
        worst = min(worst, min(abs(u)-plane))
    assert worst >= -1e-9
    checks.append(dict(test=side+"_dual_min_slack", cases=len(u)*len(angles), value=worst))
save(name+'-checks', checks)

# Physical phase points specified without using the analytic optimizing angles.
points = np.r_[0j, (np.array([.22, .6, .82, .979])[:, None]
                    *np.exp(1j*np.arange(24)*np.pi/12)).ravel(), source(1.8), source(theta)]
assert max(abs(points)) < .98
lp = []
prev = np.full(len(points), np.inf)
for n in [64, 128, 256, 512, 1024]:
    grid = np.linspace(-np.pi, np.pi, n+1)
    M = np.vstack((np.ones(n+1), np.cos(grid), np.sin(grid)))
    for j, z in enumerate(points):
        result = linprog(abs(grid), A_eq=M, b_eq=[1, z.real, z.imag],
                         method='highs', options={'dual_feasibility_tolerance':1e-10,
                                                  'primal_feasibility_tolerance':1e-10})
        assert result.success and result.fun <= prev[j]+1e-7
        prev[j] = result.fun
        gap = result.fun-answer(z)
        assert gap >= -1e-7 and (n < 1024 or gap < .001)
        lp.append(dict(intervals=n, point=j, x=z.real, y=z.imag, grid=result.fun,
                       analytic=answer(z), error=gap))
save(name+'-lp', lp)

# Independent signs for each quadrature. The calibrated mean is fixed here.
def decisions(x, y, k, r):
    inside = (x-r >= d) & (x+r <= 1) & (abs(y)+r <= (1-x-r)/theta)
    return inside & ((mu-eps)*k > theta*(1-x+r)/c)


def probability(z, n, k, r):
    # Sum over the first binomial count, then integrate the second analytically.
    h = np.arange(n+1)
    x = 2*h/n-1
    keep = decisions(x, np.zeros_like(x), k, r)
    w = (1-x[keep]-r)/theta-r
    lo, hi = np.ceil(n*(1-w)/2), np.floor(n*(1+w)/2)
    yprob = (1+z.imag)/2
    return np.dot(binom.pmf(h[keep], n, (1+z.real)/2),
                  binom.cdf(hi, n, yprob)-binom.cdf(lo-1, n, yprob))


power, trials = [], []
reps = 20000
for k in [theta, 1.8]:
    z = source(k)
    for n in [512, 65536]:
        r = eps+np.sqrt(2*np.log(4000)/n)
        p = probability(z, n, k, r)
        x, y = 2*rng.binomial(n, np.array([[1+z.real], [1+z.imag]])/2,
                              size=(2, reps))/n-1
        freq = np.mean(decisions(x, y, k, r))
        assert abs(freq-p) <= 5*np.sqrt(max(p*(1-p), 0)/reps)+.0001
        inside_margin = (1-z.real-2*r)/theta-abs(z.imag)-2*r
        gap = (mu-2*eps)*k-theta*(1-z.real+2*r)/c
        guarantee = min(z.real-2*r-d, inside_margin, 1-z.real-2*r, gap) > 0
        if k == 1.8 and n == 65536:
            assert guarantee
        power.append(dict(kappa_a=k, n_each=n, radius=r, worst_wedge_margin=inside_margin,
                          worst_cost_margin=gap, guaranteed_999=int(guarantee),
                          ideal_reject_prob=p))
        trials.append(dict(kappa_a=k, n_each=n, repetitions=reps, rejected_rate=freq,
                           first_x=x[0], first_y=y[0], first_reject=int(decisions(x[0], y[0], k, r))))
save(name+'-power', power)
save(name+'-trials', trials)

fig, (ax, bx) = figure(name, "Changing the phase probe changes the least costly explanation", (10.2, 4.55))
a = np.linspace(-np.pi, np.pi, 701)
ax.fill(np.cos(a), np.sin(a), color=orange, alpha=.18, lw=0)
a = np.linspace(theta, 2*np.pi-theta, 251)
ax.fill(np.cos(a), np.sin(a), color=blue, alpha=.44, lw=0)
ax.fill([1, d, d], [0, b, -b], color='white', lw=0)
ax.fill([1, d, d], [0, b, -b], color=green, alpha=.18, ec=green)
ax.plot([1, d, d, 1], [0, b, -b, 0], color=green, lw=1.2)
ax.plot(np.cos(u), np.sin(u), color=gray, lw=1)
ax.set(aspect='equal', xlabel="In-phase reading", ylabel="Quarter-cycle reading",
       title="Which phases minimize the cost?")
ax.text(-.85, 0, "±v", color=blue, ha='center', va='center')
ax.text(-.04, -.08, "0 and ±θ", color=green, ha='center')
for y, label in [(.7, "0 and +v"), (-.7, "0 and −v")]:
    ax.text(.09, y, label, color=orange, ha='center', va='center')
for k, col in [(1.8, orange), (theta, green)]:
    z = source(k)
    ax.scatter(z.real, z.imag, color=col, s=35)
bx.set(title="One unchanged 70/30 source", xlabel="Probe strength  κa  (radians)",
       ylabel="Mean action in units of a", xlim=(0, 4), ylim=(0, .89))
bx.axhline(mu, color=gray, ls="--", label="Actual mean")
bx.plot(ks, [item['minimum'] for item in scan], color=blue, lw=2, label="Minimum at this reading")
for k, col, label in [(1.8, orange, "1.8"), (theta, green, "θ")]:
    v = answer(source(k))/k
    bx.plot([k, k], [0, v], color=col, ls=":", lw=1.2)
    bx.scatter(k, v, color=col, s=35, zorder=5)
    bx.text(k+.045, .08, label, color=col)
bx.legend(loc='lower left', bbox_to_anchor=(0,.09), fontsize=9)
finish(fig, name)
