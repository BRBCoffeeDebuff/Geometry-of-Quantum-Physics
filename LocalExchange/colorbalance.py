"""Two-color action test, independent reference rates and energy comparison."""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.optimize import linprog

name = "colorbalance"
rng = np.random.default_rng(74006)


def source(w, a, p, beta, gain, share=0., retain=1.):
    # p is the total probability of the exclusive pulses. Separate equal splits.
    e = a*w*retain
    probs = np.array([1-p-share, .7*p, .3*p, share])
    assert probs.min() >= -1e-14
    return dict(w=w, action=a, p=p, split=share, retain=retain, sensor=gain, beta=beta,
                energy=probs@np.array([0., e, e, e]), probs=probs,
                phase=beta*np.array([0., e, -e, 0.]))


def probe(device, setting):
    # Recombine an equal pair of reference arms.
    amp = np.exp(1j*setting*device['phase'])
    out = abs((1-amp)/2)**2
    return out@device['probs'], amp.imag@device['probs']


def infer(q, t):
    return 4*q*q/(4*q-t)


red = source(1, 1, .75, 1.8, 1)
blue_a = source(1.6, 1, .60, 2.2/1.6, .9)
blue_b = source(1.6, 1.2, .60, 2.2/1.92, .75)
broken = source(1.6, 1, .60, 2.2/1.6, .75, share=.12)
loss = source(1.6, 1.2, .60, 2.2/1.6, .9, retain=1/1.2)
other = source(1.31, 1.2, .41, .87, .9)
wrap = source(1.6, 1, .60, (2.2+2*np.pi)/1.6, .9)


def reading(d):
    return np.array([probe(d, k)[0] for k in (1, 2)])


def ratio(first, second):
    return ((second['energy']/first['energy'])*(first['w']/second['w'])*
            infer(*reading(first))/infer(*reading(second)))


data = []
for label, d in [('A1_B1', red), ('A2', blue_a), ('B2', blue_b), ('equal_splits', broken),
                 ('loss', loss), ('other_color', other), ('wrap', wrap)]:
    q, t = reading(d)
    p = infer(q, t)
    assert abs(p-d['p']) < 1e-9
    assert abs(ratio(red, d)-d['action']*d['retain']*(d['p']+d['split'])/d['p']) < 1e-9
    data.append(dict(device=label, frequency=d['w'], input_size=d['action'],
                     delivered_size=d['action']*d['retain'], split=d['split'],
                     rate=q, double=t, p_eff=p, active=d['p']+d['split'],
                     mean=d['energy'], indicated_mean=d['sensor']*d['energy'],
                     principal_angle=np.arccos(t/(2*q)-1), inferred_ratio=ratio(red, d)))
save(name+'-data', data)
scan = []
for k in np.linspace(0, 5, 501):
    a, b = probe(blue_a, k), probe(blue_b, k)
    for d in (blue_b, broken, loss):
        assert max(abs(np.subtract(a, probe(d, k)))) < 1e-9
    scan.append(dict(setting=k, A=a[0], B=b[0], A_im=a[1], B_im=b[1],
                     extra_turn=probe(wrap, k)[0]))
assert abs(data[1]['indicated_mean']-data[2]['indicated_mean']) < 1e-9
assert abs(data[2]['mean']-data[3]['mean']) < 1e-9
scaled = [source(d['w'], d['action']*4, d['p'], d['beta']/4, d['sensor']/4)
          for d in (red, blue_b)]
assert abs(ratio(*scaled)-1.2) < 1e-9
save(name+'-scan', scan)

# Independent linear feasibility test for the least nonzero phase weight.
# Grid vertices are physical phases, with either side represented by its magnitude.
# Include no analytic contact angles. Allow 2e-8 rate error for rounding.
grid_checks = []
for n in (64, 128, 256, 512, 1024):
    phase = np.linspace(0, np.pi, n+1)
    m = np.array([abs(1-np.exp(1j*k*phase))**2/4 for k in (1, 2)])
    for j, d in enumerate([red, blue_b, other]):
        rhs = reading(d)
        result = linprog((phase > 0).astype(float), A_eq=np.vstack((np.ones(n+1), m)),
                         b_eq=np.r_[1., rhs], method='highs',
                         options={'dual_feasibility_tolerance':1e-10,
                                  'primal_feasibility_tolerance':1e-10})
        assert result.success
        err = np.max(abs(m@result.x-rhs))
        assert err <= 2e-8 and -1e-9 <= result.fun-d['p'] < .003
        grid_checks.append(dict(color=j+1, intervals=n, min_active=result.fun,
                                excess=result.fun-d['p'], rate_residual=err))
save(name+'-lp', grid_checks)

# Construct the continuum of observationally equivalent laws with splits.
curve = []
for u in np.linspace(0, 1, 101):
    pi1, pi2 = .75+.25*u, 1-.4*u
    a, b = .75/pi1, .72/pi2
    d1 = source(1, a, .75, 1.8/a, 1, share=pi1-.75)
    d2 = source(1.6, b, .6, 2.2/(1.6*b), .75, share=pi2-.6)
    for d, comp in [(d1, red), (d2, blue_b)]:
        assert abs(d['energy']-comp['energy']) < 1e-9
        assert max(abs(reading(d)-reading(comp))) < 1e-9
    curve.append(dict(index=u, active1=pi1, active2=pi2, action1=a, action2=b,
                      true_ratio=b/a, inferred_ratio=ratio(d1, d2)))
save(name+'-alternatives', curve)


def p_range(q, t, rad):
    # Increasing in t, in q the only internal minimum is q=t/2.
    lo, hi = np.maximum(0, q-rad), np.minimum(1, q+rad)
    s, u = np.maximum(0, t-rad), np.minimum(1, t+rad)
    x = np.clip(s/2, lo, hi)
    with np.errstate(divide="ignore", invalid="ignore"):
        lower = np.where((lo > 0) & (4*hi > s), infer(x, s), 0.)
        upper = np.where(4*lo > u, np.minimum(1, np.maximum(infer(lo, u), infer(hi, u))), 1.)
        bad = (lower > upper) | (upper <= 0)
        return np.where(bad, 0., lower), np.where(bad, 1., upper)


def interval(rates, energy_ratio, rad, ae, be):
    l, h = p_range(*rates[:2], rad)
    i, j = p_range(*rates[2:], rad)
    with np.errstate(divide="ignore"):
        return energy_ratio/1.6*ae*l/j, energy_ratio/1.6*be*h/i


trials, power = [], []
reps, bias = 20000, .005
for d in (blue_a, blue_b):
    true = ratio(red, d)
    rates = np.r_[reading(red), reading(d)]
    en = d['energy']/red['energy']
    for n in (1024, 262144):
        rad = .001+np.sqrt(np.log(8000)/(2*n))
        bounds = interval(rates, en, rad, 1/(1+bias), 1/(1-bias))
        wf = (1-bias)/(1+bias)
        worst = interval(rates, en, 2*rad, wf, 1/wf)
        guarantee = worst[0] > 1 or worst[1] < 1
        if d is blue_b and n == 262144:
            assert guarantee
        power.append(dict(true_ratio=true, n_each=n, radius=rad, low=bounds[0],
                          high=bounds[1], worst_low=worst[0], worst_high=worst[1],
                          guaranteed_999=int(guarantee)))
        obs = rng.binomial(n, rates[:, None], (4, reps))/n
        low, high = interval(obs, en, rad, 1/(1+bias), 1/(1-bias))
        reject = np.mean((low > 1) | (high < 1))
        miss = np.mean((low > true) | (high < true))
        tol = 5*np.sqrt(.001*.999/reps)+.0001
        assert miss <= .001+tol and (not guarantee or reject >= .999-tol)
        trials.append(dict(true_ratio=true, n_each=n, repeats=reps, reject_rate=reject,
                           miss_rate=miss, first_low=low[0], first_high=high[0]))
save(name+'-power', power)
save(name+'-trials', trials)

fig, (ax, bx) = figure(name, "A change in sensitivity can hide a change in action", (10, 4.2))
ax.plot([s['setting'] for s in scan], [s['A'] for s in scan], color=blue, lw=3,
        label="One unit")
ax.plot([s['setting'] for s in scan], [s['B'] for s in scan], color=orange,
        ls=(0, (3, 4)), lw=2, label="1.2 units, lower gain")
ax.set(xlabel="Phase setting", ylabel="Reference output probability", ylim=(0, .82),
       title="The entire second-color scan agrees", xlim=(0, 5))
ax.legend(loc="upper left", ncol=2, fontsize=9)
bx.set(xlabel="Second action divided by first", yticks=[0, 1, 2],
       yticklabels=["B, splits allowed", "B, whole", "A, whole"], xlim=(.6, 1.7),
       ylim=(-.45, 2.55), title="After an independent energy comparison")
bx.axvline(1, ls=':', color=gray)
for i, left, right, col in [(0, .72, 1.6, gray), (1, power[3]['low'], power[3]['high'], orange),
                             (2, power[1]['low'], power[1]['high'], blue)]:
    bx.plot([left, right], [i, i], lw=3, marker="|", ms=12, color=col)
    bx.text((left+right)/2, i+.13, f"{left:.3f} to {right:.3f}", ha='center', color=col)
finish(fig, name)
