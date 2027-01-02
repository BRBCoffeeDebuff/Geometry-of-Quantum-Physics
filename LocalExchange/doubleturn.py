"""Two real reference outputs bound the total cost with no active size input."""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.optimize import linprog

name = "doubleturn"
rng = np.random.default_rng(74005)
pi = np.pi
k0 = 1.8


def measure(law, k):
    """Reference amplitudes, including the quarter-cycle readout as a check."""
    p, l, r = np.array(law, dtype=float).T
    assert abs(sum(p)-1) < 1e-12 and min(p) >= 0 and min(l) >= 0 and min(r) >= 0
    z = np.exp(1j*k*(l-r))
    a1, a2 = (1-z)/2, (1-z*z)/2
    q, t = p@abs(a1)**2, p@abs(a2)**2
    return q, t, p@(l+r), p@z.imag


def inverse(q, t):
    """Only input is the two normalized raw difference-port rates."""
    if q <= 1e-25:
        return 0., 0., 0.
    node = 2-t/(2*q)
    assert 2*q-1e-10 <= node <= 2+1e-10
    angle = np.arccos(1-node)
    active = 2*q/node
    return angle, active, active*angle


def reference(split=0., size=1., prob=.75):
    return [(1-prob, 0, 0), (.7*(prob-split), size, 0),
            (.3*(prob-split), 0, size), (split, size/2, size/2)]


def report(label, law, k):
    q, t, m, y = measure(law, k)
    v, p, val = inverse(q, t)
    assert val/k <= m+1e-9
    return dict(device=label, strength=k, first=q, double=t, imaginary=y,
                actual=m, inferred_size=v/k if p else "", minimum_active=p,
                minimum=val/k, difference=m-val/k)


# A turn in physical units makes a nonsplit law exactly match the split one.
h = .1*k0/(2*pi)
alias = [(.35-h, 0, 0), (.455, 1, 0), (.195, 0, 1), (h, 2*pi/k0, 0)]
alt = reference(prob=.65)
data = [report("fixed", reference(), k) for k in (k0, .4, 2.95, pi, 3.6)]
for label, src in [('silent', [(1., 0, 0)]), ('balanced', [(1., .5, .5)]),
                   ('split', reference(.1)), ('fewer', alt), ('extra_turn', alias),
                   ('unequal', [(.25, 0, 0), (.375, .6, 0), (.375, 0, 1.4)]),
                   ('all_one', [(1., 1, 0)])]:
    data.append(report(label, src, k0))
for j in range(4):
    assert abs(data[j]['inferred_size']-1) < 1e-9 and abs(data[j]['difference']) < 1e-9
assert data[4]['difference'] > .1
save(name+'-data', data)

tests = []
for mult in range(1, 13):
    split_z = np.array(measure(reference(.1), k0*mult))
    extra_z = np.array(measure(alias, k0*mult))
    assert max(abs(split_z-extra_z)) < 1e-9
    tests.append(dict(harmonic=mult, split_rate=split_z[0], extra_rate=extra_z[0],
                      split_mean=split_z[2], extra_mean=extra_z[2],
                      split_imag=split_z[3], extra_imag=extra_z[3]))
save(name+'-aliases', tests)

# Remove one assumption at a time, including exact ratio and a common ensemble.
controls = []
for factor, p2 in [(2., .75), (1.99, .75), (2.01, .75), (2., .5), (2., 1.)]:
    q = measure(reference(), k0)[0]
    t = measure(reference(prob=p2), k0*factor)[0]
    node = 2-t/(2*q)
    ok = node >= 2*q-1e-12
    value = inverse(q, t)[2]/k0 if ok else ''
    controls.append(dict(ratio=factor, active_second=p2, first=q, second=t,
                         node=node, feasible=int(ok), inferred_minimum=value))
save(name+'-controls', controls)

# Discrete support search uses raw amplitudes at the two strengths.
inputs = [measure(reference(size=v, prob=w), 1.)[:2]
          for v in (.4, .7, 1.1, 1.8, 2.3, 2.95) for w in (.2, .6, .75, .9)]
for _ in range(24):
    phases = rng.uniform(.15, 3, 6)
    weights = .9*rng.dirichlet(np.ones(6))
    law = [(.1, 0, 0)]+[(w, v, 0) for w, v in zip(weights, phases)]
    inputs.append(measure(law, 1.)[:2])
lp = []
last = np.full(len(inputs), np.inf)
for n in (64, 128, 256, 512, 1024):
    v = np.linspace(0, pi, n+1)
    matrix = np.vstack([np.ones(n+1), abs(1-np.exp(1j*v))**2/4,
                        abs(1-np.exp(2j*v))**2/4])
    for j, (q, t) in enumerate(inputs):
        opt = linprog(v, A_eq=matrix, b_eq=[1, q, t], method='highs',
                      options={'primal_feasibility_tolerance':1e-10,
                               'dual_feasibility_tolerance':1e-10})
        assert opt.success and opt.fun <= last[j]+1e-7
        last[j] = opt.fun
        exact = inverse(q, t)[2]
        err = opt.fun-exact
        assert err >= -1e-7 and (n < 1024 or err < .001)
        lp.append(dict(intervals=n, case=j, first=q, double=t, lp=opt.fun,
                       exact=exact, error=err))
save(name+'-lp', lp)

# Decompose the slack into simultaneous delivery, full turns and residual spread.
checks = []
for scale in (.05, .4, 1., 3., 25.):
    p = rng.dirichlet(np.ones(6), size=5000)
    l, r = scale*rng.exponential(size=(2, len(p), 6))
    z = np.exp(1j*(l-r))
    s = abs(1-z)**2/2
    node = (p*s*s).sum(1)/(p*s).sum(1)
    a = np.arccos(1-node)
    y = np.abs(np.angle(z))
    cost = (p*(l+r)).sum(1)
    val = (p*s).sum(1)*a/node
    share = 2*(p*np.minimum(l, r)).sum(1)
    wraps = (p*(abs(l-r)-y)).sum(1)
    spread = (p*y).sum(1)-val
    lower = (p*s*(s-node[:, None])**2).sum(1)/6
    err = max(abs(cost-val-share-wraps-spread))
    assert err < 1e-9 and min(spread-lower) > -1e-9
    checks.append(dict(scale=scale, draws=len(p), max_error=err,
                       min_spread_slack=min(spread-lower), mean_split=share.mean(),
                       mean_wraps=wraps.mean(), mean_spread=spread.mean()))
save(name+'-checks', checks)


def upper(q, t, radius):
    """Outer box bound. A box reaching zero first rate is inconclusive."""
    lo, hi = q-radius, np.minimum(1., q+radius)
    low = np.maximum(2*lo, 2-np.minimum(1., t+radius)/(2*np.maximum(lo, 1e-15)))
    high = 2-np.maximum(0., t-radius)/(2*np.maximum(hi, 1e-15))
    def g(x):
        x = np.clip(x, 1e-15, 2.)
        return 2*np.arcsin(np.sqrt(x/2))/x
    return np.where((lo > 0) & (low <= high),
                    2*hi*np.maximum(g(low), g(high)), np.inf)


power, trials = [], []
reps = 20000
for split in (0., .1):
    q, t, m, _ = measure(reference(split), k0)
    for n in (512, 65536):
        rad = .001+np.sqrt(np.log(4000)/(2*n))
        worst = (m-.004)*k0-upper(q, t, 2*rad)
        min_power = .999 if worst > 0 else 0.
        if split and n == 65536:
            assert min_power == .999
        x, y = rng.binomial(n, np.array([[q], [t]]), size=(2, reps))/n
        out = upper(x, y, rad)
        reject = np.mean(k0*(m-.002) > out)
        tol = 5*np.sqrt(.999*.001/reps)+.0001
        assert reject >= min_power-tol and (split or reject <= .001+tol)
        power.append(dict(split=split, n_each=n, radius=rad, worst_margin=worst,
                          guaranteed_power=min_power))
        trials.append(dict(split=split, n_each=n, repetitions=reps, rejection_rate=reject,
                           first_q=x[0], first_double=y[0], first_upper=out[0]/k0))
save(name+'-power', power)
save(name+'-trials', trials)

scan = [report("fixed", reference(), k) for k in np.r_[np.linspace(.07, 5.9, 391), pi]]
scan.sort(key=lambda item: item['strength'])
save(name+'-scan', scan)
fig, (ax, bx) = figure(name, "Two turns can reveal one unknown amount", (10.1, 4.25))
v = np.linspace(.01, pi, 500)
ax.plot(v, 2*(1+np.cos(v)), color=blue, lw=2)
ratio = data[0]['double']/data[0]['first']
ax.plot([0, k0, k0], [ratio, ratio, 0], color=orange, ls='--')
ax.scatter([k0], [ratio], color=orange, zorder=4)
ax.text(.11, ratio+.14, f"ratio {ratio:.3f}", color=orange)
ax.set(xlim=(0, pi+.04), ylim=(0, 4.25), title="If the mean reaches its minimum",
       xlabel="Turn for one active pulse (radians)", ylabel="Double rate / first rate")
ax.set_xticks([0, 1, 1.8, 2.5, pi], ["0", "1", "1.8", "2.5", "π"])
ks = np.array([row['strength'] for row in scan])
bx.axvspan(pi, 6, color=orange, alpha=.08)
bx.axhline(1., color=gray, ls='--', lw=2.5, label="Actual active size")
bx.plot(ks, [row['inferred_size'] for row in scan], color=green, lw=2,
        label="Active size at minimum")
bx.plot(ks, [row['minimum'] for row in scan], color=blue, lw=2, label="Least mean")
bx.text(3.72, .84, "Turns can hide", color=orange)
bx.set(ylim=(0, 1.15), xlim=(0, 6), title="One unchanged source, 25% blank",
       xlabel="Base phase for one real pulse (radians)", ylabel="Action in source units")
bx.set_xticks([0, 1, 2, pi, 4, 5, 6], ["0", "1", "2", "π", "4", "5", "6"])
bx.legend(loc="lower left", fontsize=9)
finish(fig, name)
