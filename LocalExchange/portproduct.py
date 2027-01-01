"""Recover a joint statistic with one reference per launch."""
from common import np, save, figure, finish, blue, orange, green, gray
from numpy.polynomial.legendre import leggauss

name = 'portproduct'
rng = np.random.default_rng(74010)


def response(x):
    x = abs(np.asarray(x))
    z = np.maximum(x, .1)
    t = np.minimum(x, .1)**2
    return np.where(x < .1, t*(1/20-t/840+t**2/60480-t**3/6652800),
                    1-6*(z-np.sin(z))/z**3)


def fire(x):
    return abs((1-np.exp(1j*x))/2)**2


def source(k, split):
    if split:
        return np.array([(.6, 0., 0.), (.4, .75*k, .75*k)])
    return np.array([(.4, 0., 0.), (.3, k, 0.), (.3, 0., k)])


def rates(law, joint_gain=1.):
    p, l, r = law.T
    s = p@(response(l)+response(r))/4
    v, w = joint_gain*l, joint_gain*r
    j = p@(1-(1-response(v))*(1-response(w)))/2
    plus, minus = p@response(v+w)/2, p@response(v-w)/2
    return np.array([s, j, plus, minus])


def scores(law, factor=1.):
    p, l, r = law.T
    s, j, plus, minus = rates(law, factor)
    ind = 4*s-2*j
    pair = p@(response(l)*response(r))/4
    if factor == 1.:
        assert abs(ind-4*pair) < 1e-9
    return dict(single=s, joint=j, independent=ind, same_abs=4*s-plus-minus,
                sum_only=4*s-2*plus, direct_pair=pair)


A, B = source(100., False), source(100., True)
checks = [
    ('whole', A, 1.), ('split', B, 1.), ('weak', source(.5, True), 1.),
    ('unequal', np.array([(.4, 0., 0.), (.6, 20., .8)]), 1.),
    ('tiny', np.array([(1., 200., .001)]), 1.),
    ('correlated', np.array([(.5, 1., 3.), (.5, 3., 1.)]), 1.),
    ('whole_gain_drift', source(4., False), .8)]
data = [dict(case=label, **scores(src, factor)) for label, src, factor in checks]
assert data[2]['sum_only'] < 0 < data[1]['sum_only']
w = -data[2]['sum_only']/(data[1]['sum_only']-data[2]['sum_only'])
cancel = np.concatenate([B.copy(), source(.5, True)])
cancel[:2, 0] *= w
cancel[2:, 0] *= 1-w
data.append(dict(case="false_zero_sum", **scores(cancel)))
assert abs(data[-1]['sum_only']) < 1e-9 and data[-1]['independent'] > 0
save(name+'-data', data)
scan = [dict(gain=k, **scores(source(k, True))) for k in np.geomspace(.05, 1000, 501)]
save(name+'-scan', scan)

# Numerical integration of the actual reference amplitudes on signed strengths.
quad = []
for degree in (8, 16, 32, 64, 128, 256):
    u, w = leggauss(degree)
    t = (1+u)/2
    wt = np.tile(.75*w*(1-t)**2, 2)
    s = np.r_[t, -t]
    def q1(x):
        return fire(x*s)@wt
    def q2(x, y):
        return wt@fire(s[:, None]*x+s[None, :]*y)@wt
    worst, worst_same = 0., 0.
    for label, law, factor in checks:
        x = sum(p*q2(factor*l, factor*r) for p,l,r in law)
        a = sum(p*(q1(l)+q1(r))/2 for p,l,r in law)
        common = sum(p*(q1(factor*(l+r))+q1(factor*(l-r)))/2 for p,l,r in law)
        pred = scores(law, factor)
        worst = max(worst, abs(4*a-2*x-pred['independent']))
        worst_same = max(worst_same, abs(4*a-2*common-pred['same_abs']))
    quad.append(dict(degree=degree, independent_error=worst, shared_error=worst_same))
assert max(worst, worst_same) < 1e-9
save(name+'-quadrature', quad)

# Direct random strengths and reference realizations at both signed phases.
direct = []
for label, law, factor in checks:
    n = 262144
    for protocol in ('single', 'independent', 'same_magnitude', 'double_reference'):
        idx = rng.choice(len(law), size=n, p=law[:, 0])
        L, R = law[idx, 1:].T
        t, u = (1-rng.random((2, n))**(1/3))*rng.choice([-1, 1], (2, n))
        a, b, c, d = rates(law, factor)
        if protocol == 'single':
            truth = a
            out = rng.random(n) < fire(t*np.where(rng.random(n) < .5, L, R))
        elif protocol == 'double_reference':
            truth = scores(law, factor)['direct_pair']
            out = (rng.random(n)<fire(t*L)) & (rng.random(n)<fire(u*R))
        else:
            truth = b
            if protocol == 'same_magnitude':
                u = abs(t)*np.sign(u)
                truth = (c+d)/2
            out = rng.random(n)<fire(factor*(t*L+u*R))
        assert abs(out.mean()-truth) <= 5*np.sqrt(truth*(1-truth)/n)+.0001
        direct.append(dict(case=label, protocol=protocol, n=n, exact=truth, observed=out.mean()))
save(name+'-launches', direct)

# Sharp bound with fixed phase threshold. Linear-program extremizer is an atom
# at the threshold on both sides, with the rest at zero.
bounds = []
for h in (1., 2., np.pi, 5., 10., 75.):
    lo, right = np.exp(rng.uniform(-6, 10, (2, 100000)))
    slack = response(lo)*response(right)-response(h)**2*((lo>=h) & (right>=h))
    assert min(slack) >= -1e-9
    count = 16384
    e = .001+np.sqrt(np.log(4000)/(2*count))
    atom = np.array([(.6, 0., 0.), (.4, h, h)])
    hit = scores(atom)['independent']/response(h)**2
    assert abs(hit-.4) < 1e-9
    bounds.append(dict(h=h, min_slack=min(slack), separation=response(h)**2,
                       upper_if_measured_zero=min(1., 6*e/response(h)**2), constructed=hit))
save(name+'-bounds', bounds)

# A discrete, uniformly spaced menu misses an entire family of equal splits.
grid = []
for n in [4, 16, 64, 256, 1024, 4096]:
    v = 2*np.pi*n
    steps = np.arange(n+1)/n
    digital = max(fire(steps*v))
    assert digital < 1e-9
    grid.append(dict(intervals=n, phase_each=v, analog=response(v)**2, max_one=digital))
save(name+'-grid', grid)

trials, power = [], []
for label, law in [('whole', A), ('split', B)]:
    s, j = rates(law)[:2]
    p = 4*s-2*j
    for n in [512, 16384]:
        e = .001+np.sqrt(np.log(4000)/(2*n))
        worst = p-12*e
        power.append(dict(case=label, n_each=n, radius=e, exact_score=p,
                          nominal_lower=p-6*e, worst_lower=worst, guaranteed_999=int(worst>0)))
        reps = 20000
        x, y = rng.binomial(n, np.array([[s], [j]]), size=(2, reps))/n
        measured = 4*x-2*y
        prop = np.mean(measured > 6*e)
        tol = 5*np.sqrt(.999*.001/reps)+.0001
        assert (label != 'whole' or prop<=.001+tol) and (worst<=0 or prop>=.999-tol)
        trials.append(dict(case=label, n_each=n, repeats=reps, fraction_reject=prop,
                           first_score=measured[0], first_low=measured[0]-6*e,
                           first_high=measured[0]+6*e))
save(name+'-power', power)
save(name+'-trials', trials)

fig, (ax,bx) = figure(name, "Keeping the port choice reveals sharing at high gain", (10, 4.1))
for j, (title, law, col) in enumerate([('Whole', A, blue), ('Split', B, orange)]):
    s, x = rates(law)[:2]
    ax.bar(np.arange(2)+(j-.5)*.32, [2*s, x], width=.32, color=col, label=title)
ax.set(xticks=[0,1], xticklabels=['Twice one-port rate', 'Joint rate'],
       title="Same mean delivered energy", ylabel="Reference rate comparison", ylim=(0,.54))
ax.legend(ncol=2, loc="upper center", fontsize=9)
for key, col, desc in [('independent', blue, "Independent strengths"),
                       ('same_abs', green, "One magnitude, random signs"),
                       ('sum_only', orange, "Sum alone")]:
    bx.semilogx([r['gain'] for r in scan], [r[key] for r in scan], lw=2, color=col, label=desc)
bx.axhline(0, color=gray, lw=.7)
bx.axhline(.4, color=gray, lw=.7, ls=':')
bx.set(title="40% of launches split equally", xlabel="Base phase gain per energy",
       ylabel="Sharing contrast", xlim=(.05, 1000), ylim=(-.16, .77))
bx.legend(loc='upper left', fontsize=8.5)
finish(fig, name)
