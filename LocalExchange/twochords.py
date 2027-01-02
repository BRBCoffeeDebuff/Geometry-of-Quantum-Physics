"""Two chords on the unit circle. Pooled nonnegative deposits, Note 74G."""
from common import np, save, figure, finish, blue, orange, green, gray
from itertools import combinations

name = "twochords"
rng = np.random.default_rng(74007)
alpha = np.sqrt(2.)
tau = 2*np.pi


def source(angle, split=0., shift=0.):
    # shift is added on each side on active launches, in base phase units
    return [(.25, 0., 0.), (.7*(.75-split), angle+shift, shift),
            (.3*(.75-split), shift, angle+shift),
            (split, angle/2+shift, angle/2+shift)]


def pool(law, right=1.):
    p, l, r = np.array(law).T
    assert abs(sum(p)-1) < 1e-12
    return np.tile(p/3, 3), np.r_[l, right*r, l+right*r]


def forward(p, x, a=1., b=alpha):
    # Two balanced arms, two quadrature settings on separate trials.
    z = np.exp(1j*np.outer([a, b, b-a], x))
    re = (2*abs((1+z)/2)**2-1)@p
    im = (2*abs((1-1j*z)/2)**2-1)@p
    return re+1j*im


def gram(z):
    u, v, w = z
    return 2*(1-u.real), 2*(1-v.real), w-v-u.conjugate()+1


def metrics(p, x, a=1., b=alpha):
    z = forward(p, x, a, b)
    A, B, C = gram(z)
    f, g = np.expm1(1j*a*x), np.expm1(1j*b*x)
    check = [p@abs(f)**2, p@abs(g)**2, p@(f.conj()*g)]
    assert max(abs(np.array([A, B, C])-check)) < 1e-9
    gap = np.sqrt(max(0., A*B))-abs(C)
    det = A*B-abs(C)**2
    assert det >= -1e-9
    return dict(A=A, B=B, real_C=C.real, imag_C=C.imag, gap=gap, determinant=det,
                apparent_pooled_active=abs(1-z[0])**2/A if A > 1e-12 else '')


law = source(3.1)
bad = source(3.1, .35)
baseline = forward(*pool(law))
assert abs(metrics(*pool(law))['apparent_pooled_active']-.5) < 1e-9
tests = []
for label, d, b, right in [
        ('whole', law, alpha, 1.), ('split', bad, alpha, 1.),
        ('same_total', source(3.1, .75), alpha, 1.),
        ('two_sizes', [(.25, 0, 0), (.375, 1.5, 0), (.375, 0, 2.5)], alpha, 1.),
        ('zero', [(1., 0, 0)], alpha, 1.),
        ('unequal_gain', law, alpha, 1.15),
        ('rational_alias', source(3.1, shift=2*tau), 1.5, 1.),
        ('exceptional', source(2*tau, .75), alpha, 1.)]:
    row = metrics(*pool(d, right), b=b)
    if label in ('whole', 'zero', 'rational_alias', 'exceptional'):
        assert abs(row['determinant']) < 1e-9
    else:
        assert row['determinant'] > 1e-9
    tests.append(dict(case=label, ratio=b, **row))
assert max(abs(forward(*pool(law), b=1.5)-forward(*pool(source(3.1, shift=2*tau)),
                                                    b=1.5))) < 1e-9
# The tag is announced before choosing the preparation. Every active launch splits.
# On either side use (v,v), on sum use (v/2,v/2), active probability .5 throughout.
matched = forward(np.array([.5, .5]), np.array([0., 3.1]))
assert max(abs(matched-baseline)) < 1e-9
tests.append(dict(case="tag_dependent", ratio=alpha,
                  **metrics(np.array([.5, .5]), np.array([0., 3.1]))))
save(name+'-data', tests)

# Three base frequencies. Check the spare pairs at singular angles.
bases = [1., alpha, np.sqrt(3.)]
special = []
for v in [3.1, .8, 8.7, 13.5]+[tau/x for x in bases]+[tau/(b-a) for a,b in combinations(bases, 2)]:
    for split in [0., .75]:
        ms = [metrics(*pool(source(v, split)), a, b) for a, b in combinations(bases, 2)]
        score = max(abs(row['imag_C']) for row in ms)
        det = max(row['determinant'] for row in ms)
        assert (split == 0 and score > 1e-9 and det < 1e-9) or (split > 0 and det > 1e-9)
        special.append(dict(angle=v, equal_split=split, max_imag=score, max_det=det))
save(name+'-special', special)

# Full mean and active fraction retained. The signed phase difference is unchanged. Only the unknown
# phase gain is changed, so total active energy in physical units stays one.
alias = []
for limit in [2, 8, 32, 128, 512, 2048, 8192, 32768, 131072, 524288]:
    n = np.arange(1, limit+1)
    j = int(np.argmin(abs(n*alpha-np.rint(n*alpha))))+1
    shift = j*tau
    p, x = pool(source(3.1, shift=shift))
    measured = forward(p, x)
    diff = max(abs(measured-baseline))
    # A component-wise bound via |exp(i(x+h))-exp(ix)| <= |h| modulo turns
    bound = tau*abs(alpha*j-round(alpha*j))
    assert diff <= bound+1e-7
    normalized = shift/(3.1+2*shift)
    assert abs(p@x/(3.1+2*shift)-.5) < 1e-9
    alias.append(dict(limit=limit, periods=j, gain=3.1+2*shift,
                      smaller_share=normalized, max_complex_diff=diff, upper_bound=bound,
                      determinant=metrics(p,x)['determinant']))
save(name+'-aliases', alias)

# Compare control and split models using only measured signs.
def margin(z, rad):
    A, B, C = gram(z)
    low = np.sqrt(np.maximum(0, A-2*rad)*np.maximum(0, B-2*rad))
    high = np.hypot(abs(C.real)+3*rad, abs(C.imag)+3*rad)
    return low-high


trials, power = [], []
reps = 20000
for label, d in [('whole', law), ('split', bad)]:
    z = forward(*pool(d))
    probs = (np.r_[z.real, z.imag]+1)/2
    for n in [4096, 2**23]:
        rad = .0005+np.sqrt(2*np.log(12000)/n)
        worst = margin(z, 2*rad)
        obs = 2*rng.binomial(n, probs[:, None], size=(6, reps))/n-1
        m = margin(obs[:3]+1j*obs[3:], rad)
        reject = np.mean(m > 0)
        tol = 5*np.sqrt(.001*.999/reps)+.0001
        if worst > 0:
            assert reject >= .999-tol
        if label == 'whole':
            assert reject <= .001+tol
        power.append(dict(case=label, n_each=n, radius=rad, gap=margin(z, 0.),
                          nominal_margin=margin(z, rad), worst_margin=worst,
                          guaranteed_999=int(worst > 0)))
        trials.append(dict(case=label, n_each=n, repeats=reps, reject_rate=reject,
                           first_margin=m[0]))
save(name+'-power', power)
save(name+'-trials', trials)

# Circle in the first phase plane where both putative phases have unit modulus.
angle = np.linspace(0, tau, 601)
e = np.exp(1j*angle)
a = np.exp(3.1j)
b = np.exp(3.1j*alpha)
c = (b-1)/(a-1)
second = 1+(e-1)/c
fig, (ax, bx) = figure(name, "Two circles test one amount. Very large turns can imitate it.", (10.1, 4.45))
ax.plot(e.real, e.imag, color=blue, label="First turn")
ax.plot(second.real, second.imag, color=orange, label="Second constraint")
ax.scatter([1., a.real], [0., a.imag], color=green, zorder=5)
ax.text(.74, -.095, "Blank", ha='right', color=green)
ax.text(-.88, .14, "Active", color=green)
ax.set(aspect='equal', title="Only two exact intersections",
       xlabel="Real component", ylabel="Imaginary component")
ax.legend(loc="upper center", ncol=2, fontsize=8, bbox_to_anchor=(.5, -.16))
bx.loglog([r['periods'] for r in alias], [r['max_complex_diff'] for r in alias],
          color=blue, lw=2, marker='o')
bx.axhline(.0005, ls='--', color=gray)
bx.text(2, .00065, "One component's bias allowance", color=gray, fontsize=9)
bx.set(title="Every active pulse now splits", xlabel="Full turns added at each port",
       ylabel="Largest change in a complex reading")
finish(fig, name)
