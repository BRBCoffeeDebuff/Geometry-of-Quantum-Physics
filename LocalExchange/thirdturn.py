"""A periodic interval test. All amounts in candidate steps."""
from math import comb, ceil
from scipy.stats import binom
from common import np, save, figure, finish, blue, orange, green, gray
name = "thirdturn"


def fourier(p, L):
    z = np.exp(2j*np.pi/3)
    return (1+2*np.real((1-p+p*z)**(3*L)))/3


def integer(a, d, L):
    return sum(comb(3*L, k)*a**k*(d-a)**(3*L-k) for k in range(0, 3*L+1, 3))/d**(3*L)


def design(null, alt):
    for N in range(1, 501):
        k = int(binom.isf(.01, N, null))+1
        if k <= N:
            size, power = binom.sf(k-1, N, null), binom.sf(k-1, N, alt)
            if size <= .01 and power >= .99:
                return N, k, size, power


rows = []
for a, d in [(1, 5), (3, 10), (1, 2), (1, 50)]:
    for L in [1, 2, 4, 8, 16, 32, 64]:
        p = a/d
        n = integer(a, d, L)
        f = fourier(p, L)
        assert abs(n-f) < 1.e-10
        alt = 1-n-.01
        N, k, size, power = design(.01, alt)
        rows.append(dict(p=p, length=L, violation=1-n, fourier=1-f, conservative=alt,
                         blocks=N, cutoff=k, size=size, power=power))
save(name+"-data", rows)

# Exact arc at a stated initial fill. Each copy of the meter starts empty.
trans = []
for m in [3, 4]:
    for i in range(m):
        for u in range(2*m+1):
            j = (i+u) % m
            v = int(i == 1)
            w = int(j == 1)
            pay = v+u-w
            possible = (pay+i-v) % m in (0, m-1)
            assert pay >= 0 and possible == (j in (0, 1, m-1))
            fake_before = int(i == m-1)
            fake_after = int(j == m-1)
            fake_input = pay+fake_after-fake_before
            if m == 3:
                assert fake_input >= 0 and fake_input % m == 0
            trans.append(dict(denom=m, before=i, received=u, after=j, start_store=v,
                              end_store=w, payment=pay, compatible=int(possible),
                              alternative_input_if_thirds=fake_input/m if m == 3 else "na"))
save(name+"-states", trans)

rates = []
for m in list(range(2, 161))+[1000, 10000]:
    k = (m-1)//3
    rate = (m-1-2*k)/m
    assert rate >= .25
    rates.append(dict(order=m, max_allowed_each_way=k, min_failure=rate))
save(name+"-groups", rates)

# With a finite number of lengths, almost-lattice inputs can be hidden.
slow = []
for N in [1, 8, 32, 1000, 1000000]:
    eps = .2/N
    slow.append(dict(max_length=N, input=1+eps, retained_after_N=N*eps, payments=1))
save(name+"-slow", slow)

# Conventional and adversarial models get the same error budget.
rng = np.random.default_rng(82002)
W, error, L = .2, .03, 8
trials = []
primary = next(v for v in rows if v["p"] == .2 and v["length"] == 8)
N, k = primary["blocks"], primary["cutoff"]
for mode in ["packets", "unequal", "linked_halves_or_double", "smooth"]:
    reps = 20000
    shape = (reps, N)
    if mode == "packets":
        X = rng.binomial(2*L, .2, shape)
    elif mode == "unequal":
        X = (rng.binomial(2*L, .2, shape)+4*rng.binomial(L, .2, shape))/3
    elif mode == "linked_halves_or_double":
        X = np.where(rng.random(shape) < 2/3,
                     .5*rng.binomial(4*L, .2, shape), 2*rng.binomial(L, .2, shape))
    else:
        X = np.full(shape, .4*L)
    # Fill as much as possible toward hiding the positive residue at block end.
    rem = X % 1
    fill = np.where(rem <= .5, np.minimum(W, rem), 0.)
    corrected = X-fill+rng.uniform(-error, error, shape)
    miss = abs((corrected+W/2+.5) % 1-.5) > W/2+error+1.e-12
    bad = rng.random(shape) < .01
    observed = np.where(bad, mode == "packets", miss)
    frac = np.mean(observed.sum(1) >= k)
    trials.append(dict(model=mode, seed=82002, experiments=reps, blocks=N,
                       threshold=k, no_gross=miss.mean(), observed=observed.mean(),
                       rejected=frac, se=np.sqrt(frac*(1-frac)/reps)))
save(name+"-trials", trials)

fig, (a, b) = figure(name, "A third of a turn can escape the meter", (10.7, 4.3))
u = np.linspace(0, 2*np.pi, 301)
a.plot(np.cos(u), np.sin(u), color=gray, lw=1)
for v, w, col, tag in [(-W, 0, blue, "Whole units"), (1/3-W, 1/3, orange, "One third"),
                        (2/3-W, 2/3, green, "Two thirds")]:
    t = np.linspace(v, w, 101)*2*np.pi
    a.plot(np.cos(t), np.sin(t), color=col, lw=8, solid_capstyle="round")
    a.text(1.34*np.cos(t[50]), 1.25*np.sin(t[50]), tag, color=col, ha="center", va="center")
a.text(0, 0, "Store width\n0.2 units", ha="center", va="center")
a.axis("equal")
a.set(xlim=(-1.8, 1.8), ylim=(-1.45, 1.45), title="Possible readings modulo one step")
a.set_aspect("equal", adjustable="box")
a.axis("off")
for p, col in [(.2, blue), (.02, orange), (.5, green)]:
    data = [v for v in rows if v["p"] == p]
    b.plot([v["length"] for v in data], [v["violation"] for v in data],
           "o-", label=f"{100*p:.0f}% left", color=col)
b.axhline(2/3, color=gray, ls=":", lw=1)
b.set(xscale="log", xlabel="Launches per block", ylabel="Guaranteed violation probability",
      title="Unequal pieces at three splitter settings", ylim=(0, .8))
b.legend(fontsize=9)
finish(fig, name)
