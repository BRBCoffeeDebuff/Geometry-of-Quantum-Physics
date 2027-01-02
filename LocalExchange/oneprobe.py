"""Three ensembles, only one reference on each launch."""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.optimize import brentq, linprog
from numpy.polynomial.legendre import leggauss

name = 'oneprobe'
rng = np.random.default_rng(74009)


def S(x):
    u = np.maximum(np.abs(x), .1)
    a = np.minimum(np.abs(x), .1)**2
    return np.where(np.abs(x) >= .1, 1-6*(u-np.sin(u))/u**3,
                    a*(1/20-a/840+a*a/60480-a**3/6652800))


def inverse(s):
    return brentq(lambda x: S(x)-s, 0., 1+np.sqrt(12/(1-s)), xtol=1e-13)


def source(rows):
    # Each row specifies nonblank probability, total base phase and split flag.
    records = [(1-sum(w for w, _, _ in rows), 0., 0.)]
    for p, x, split in rows:
        if split:
            records.append((p, x/2, x/2))
        else:
            records.extend([(.7*p, x, 0.), (.3*p, 0., x)])
    return np.array(records)


def pool(law, gain=1.):
    p, l, r = law.T
    return np.tile(p/3, 3), np.r_[l, gain*r, l+gain*r]


def moments(law, gain=1.):
    p, x = pool(law, gain)
    y = S(x)
    return np.array([p@y**j for j in [1, 2, 3]])


def reference(x, strength):
    return abs((1-np.exp(1j*x*strength))/2)**2


def quadrature(law, order=24, gain=1.):
    p, x = pool(law, gain)
    s, w = leggauss(order)
    t = (1+s)/2
    # Integrate the two conditional complex arm phases. Independent sums
    # give tensor-product quadrature, evaluated by contracting each factor.
    z = np.exp(1j*np.outer(x, np.r_[-t, t]))@np.tile(.75*w*(1-t)**2, 2)
    return np.array([p@((1-z**j).real/2) for j in [1, 2, 3]])


def rates(m):
    a, b, c = m
    return np.array([a, 2*a-b, 3*a-3*b+c])/2


def infer(z):
    a, b, c = z
    r = 2-b/a
    return r, 3*a/r, c+b-a-b*b/a


low, mid, high = [inverse(s) for s in [.2, .5, .8]]
A = source([(.45, mid, False)])
B = source([(.5625, low, False), (.140625, high, False)])
cases = [('A', A, 1.), ('B', B, 1.),
         ('split', source([(.75, 2*np.pi, True)]), 1.),
         ('unit', source([(.75, 2*np.pi, False)]), 1.),
         ('mismatch', A, 1.3),
         ('tiny', source([(.75, .01, True)]), 1.)]
tables, convergence = [], []
for label, law, gain in cases:
    m = moments(law, gain)
    z = rates(m)
    for degree in (2, 4, 8, 16, 32, 64):
        err = max(abs(quadrature(law, degree, gain)-z))
        convergence.append(dict(case=label, degree=degree, rate_error=err))
    assert err < 1e-9
    r, pi, gap = infer(z)
    assert abs(2*gap-(m[2]-m[1]**2/m[0])) < 1e-9 and gap >= -1e-9
    tables.append(dict(case=label, active=1-law[0, 0], first=z[0], second=z[1],
                       third=z[2], M1=m[0], M2=m[1], M3=m[2], apparent_active=pi,
                       apparent_S=r, apparent_phase=inverse(r), half_residual=gap))
assert max(abs(moments(A)[:2]-moments(B)[:2])) < 1e-9
assert abs(tables[0]['apparent_active']-.45) < 1e-9
save(name+'-data', tables)
save(name+'-quadrature', convergence)

# With the same first two moments the third varies. Include the physical
# pooled mass constraint for exclusive sources, but no support formula.
lp = []
for n in (17, 33, 65, 129, 257, 513):
    v = np.arange(1, n)/(n)
    for sense in [1, -1]:
        result = linprog(sense*v**3, A_ub=[np.ones(len(v))], b_ub=[2/3],
                         A_eq=[v, v*v], b_eq=[.15, .075], method='highs',
                         options={'dual_feasibility_tolerance':1e-10,
                                  'primal_feasibility_tolerance':1e-10})
        assert result.success
        lp.append(dict(denominator=n, target='min' if sense == 1 else 'max',
                       third=sense*result.fun, total_active=1.5*result.x.sum()))
assert abs(lp[-2]['third']-.0375) < .000001
save(name+'-lp', lp)

# Actual launch simulation. One random setting, or three conditional probes.
def simulate(law, n, gain=1.):
    weights, l, r = law.T
    i = rng.choice(len(law), size=n, p=weights)
    sel = rng.integers(0, 3, size=n)
    x = l[i]*(sel != 1)+gain*r[i]*(sel != 0)
    strengths = (1-rng.random((3, n))**(1/3))*rng.choice([-1., 1.], (3, n))
    many = np.cumprod(rng.random((3,n)) < reference(x, strengths), axis=0)
    # Separate random preparations for each new one-probe measurement.
    single = []
    for j in [1, 2, 3]:
        i = rng.choice(len(law), size=n, p=weights)
        sel = rng.integers(0, 3, size=n)
        y = l[i]*(sel != 1)+gain*r[i]*(sel != 0)
        t = (1-rng.random((j, n))**(1/3))*rng.choice([-1., 1.], (j, n))
        single.append((rng.random(n) < reference(y, t.sum(0))).mean())
    return np.array(single), many.mean(1)


empirical = []
for label, law, gain in cases:
    n = 262144
    one, repeated = simulate(law, n, gain)
    m = moments(law, gain)
    for read, freq, target in [('sum', one, rates(m)), ('repeated', repeated, m/[2,4,8])]:
        assert np.all(abs(freq-target) <= 5*np.sqrt(target*(1-target)/n)+.0001)
        for j in range(3):
            empirical.append(dict(case=label, mode=read, j=j+1, n=n, expected=target[j],
                                  observed=freq[j]))
save(name+'-launches', empirical)

# If the store is refreshed after each probe with a new draw, three marginal
# powers of the average replace the actual moments.
control = []
for label, law in [('A', A), ('B', B)]:
    m = moments(law)
    for kind, measured in [('preserved', m), ('refreshed', m[0]**np.arange(1,4))]:
        r, pi, gap = infer(rates(measured))
        control.append(dict(case=label, store=kind, triple=measured[2]/8, inferred_pi=pi, true_active=1-law[0,0],
                            half_residual=gap))
# Preparation changes with j. Each nominal rate of A is mimicked by a
# setting-dependent active fraction. Every active launch splits.
for j in range(3):
    # A brighter equal split law linearly diluted with blanks.
    full = source([(1., 2*mid, True)])
    weight = rates(moments(A))[j]/rates(moments(full))[j]
    fake = source([(weight, 2*mid, True)])
    assert 0 < weight < 1 and abs(rates(moments(fake))[j]-rates(moments(A))[j]) < 1e-9
    control.append(dict(case='type_dependent_'+str(j+1), store="all_split",
                        triple=moments(fake)[2]/8, inferred_pi=infer(rates(moments(fake)))[1], true_active=weight,
                        half_residual=infer(rates(moments(fake)))[2]))
save(name+'-controls', control)

# Same physical mean, same phase gain across explanations. At high gain
# even the continuous response loses the distinction between large sizes.
sat = []
for k in [2, 5, 10, 20, 50, 100, 200, 500, 1000, 1e4]:
    whole = rates(moments(source([(.60, k, False)])))
    split = rates(moments(source([(.40, 1.5*k, True)])))
    sat.append(dict(gain=k, mean=.6, max_gap=max(abs(whole-split)),
                    split_residual=infer(split)[2], split_apparent_pi=infer(split)[1]))
save(name+'-saturation', sat)


def lower(z, e):
    # inf over u in [0,1] of z3-(1+2u)z2+(2u+u*u)z1, u=1-r.
    a, b, c = z[0]-e, z[1]+e, z[2]-e
    u = np.clip(b/np.maximum(a, 1e-15)-1., 0., 1.)
    return c-(1+2*u)*b+(2*u+u*u)*a


power, trials = [], []
reps = 20000
for label, law in [('A', A), ('B', B)]:
    z = rates(moments(law))
    for n in (65536, 2**24):
        bias = .0001
        rad = bias+np.sqrt(np.log(6000)/(2*n))
        worst = lower(z, 2*rad)
        power.append(dict(case=label, n_each=n, e=rad, nominal_lower=lower(z, rad),
                          worst_lower=worst, guaranteed_999=int(worst > 0)))
        obs = rng.binomial(n, z[:, None], (3, reps))/n
        rej = np.mean(lower(obs, rad) > 0)
        tol = 5*np.sqrt(.999*.001/reps)+.0001
        assert (worst <= 0 or rej >= .999-tol) and (label != 'A' or rej <= .001+tol)
        trials.append(dict(case=label, n_each=n, repeats=reps, rejection_rate=rej,
                           first_lower=lower(obs[:, 0], rad)))
save(name+'-power', power)
save(name+'-trials', trials)

fig, (ax, bx) = figure(name, "Two rates can agree even when every active amount differs", (10, 4.1))
t = np.arange(1, 4)
for label, law, col, dx in [('One size', A, blue, -.16), ('Two sizes', B, orange, .16)]:
    ax.bar(t+dx, rates(moments(law))*100, .3, label=label, color=col)
ax.set(xticks=t, title="One probe on each launch", xlabel="Signed terms in the setting",
       ylabel="Difference output (%)", ylim=(0, 17.))
ax.legend(loc="upper left", fontsize=9)
bx.loglog([r['gain'] for r in sat], [r['max_gap'] for r in sat], marker='o', color=blue)
bx.axhline(.0001, ls=':', color=gray)
bx.text(2, .00016, "Rate bias allowance", color=gray, fontsize=9)
bx.set(title="At high gain, even split pulses can hide", xlabel="Gain per unit",
       ylabel="Largest rate difference")
finish(fig, name)
