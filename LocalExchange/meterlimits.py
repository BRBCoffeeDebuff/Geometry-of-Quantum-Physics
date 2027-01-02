"""90S. Classical bounds for bounded instrument readings."""
from common import np, save, figure, finish, blue, orange, green, gray

name = 'meterlimits'
rng = np.random.default_rng(90019)


def cap(y, u, a):
    return np.minimum(np.minimum(1, y), a*(y+u))


def bounds(y, u, ry, ru, a):
    lo = cap(y, u, a)
    hi = cap(np.where(y>=ry, np.inf, y), np.where(u>=ru, np.inf, u), a)
    return lo, hi


rows, checks = [], []
for a in [.4, .21, .72]:
    b = 1-a
    for sy, su in [(1., 1.), (.99, 1.), (1., .99), (a, a/b), (2., 2.)]:
        ry, ru = sy/a, su*b/a
        y = np.unique(np.append(np.linspace(0, ry, 421), min(1, ry)))[:, None]
        u = np.linspace(0, ru, 257)[None, :]
        lo, hi = bounds(y, u, ry, ru, a)
        idx = np.unravel_index(np.argmax(hi-lo), hi.shape)
        width = np.max(hi-lo)
        assert abs(width-max(0, 1-sy, b*(1-su))) < 1e-9
        rows.append(dict(a=a, y_limit=ry, u_limit=ru, ambiguity=width,
                         y_read=y[idx[0], 0], u_read=u[0, idx[1]]))
    prev = 0.
    for j in range(60):
        s = np.exp(rng.uniform(-6, 8, 4000)+prev)
        r = rng.beta(.55, .55, len(s))
        e, l = s*r, s*(1-r)
        x = rng.uniform(size=len(s))*e
        y = x + rng.uniform(size=len(s))*(s-x)
        u = s-y
        phi = rng.uniform(-np.pi, np.pi, len(s))
        z = abs(5*np.sqrt(b*e)-4*np.sqrt(a*l)*np.exp(1j*phi))**2/9
        val = np.minimum(1, x)-cap(np.minimum(y, 1/a), np.minimum(u, b/a), a)-np.minimum(1, z)
        assert max(val)<1e-9
        choice = rng.integers(3, size=len(s))
        score = 1-3*np.choose(choice, [1-np.minimum(1,x), cap(y,u,a), np.minimum(1,z)])
        prev = score.mean()
        checks.append(dict(a=a, block=j, peak=max(s), max_excess=max(val),
                           mean_excess=val.mean(), measured=prev))
save(name+'-data', rows)
save(name+'-check', checks)
a, b = .4, .6
g = (25*b+16*a)/9
bursts = []
for s in np.linspace(0, 6, 601):
    x = a*s
    z = min(1, a*b*s/9)
    for y, mode in [(s, 'take_all'), (x, 'early_only')]:
        u = s-y
        right = min(1, x)-cap(min(y, 1/a), min(u, b/a), a)-z
        assert right<1e-9
        bursts.append(dict(size=s, mode=mode, score=right,
                           clipped_wrong=min(1, x)-cap(min(y, 1), min(u, 1), a)-z))
save(name+'-bursts', bursts)
n = 150000
cut = .008+3*np.sqrt(np.log(200)/(2*n))
power = []
for k, empty, miss in [(1,0,0), (1,.5,0), (.98,.25,0), (1,0,.01), (1,0,.02), (1,0,.04)]:
    p = (1-empty)*np.array([1-np.exp(-a),1-np.exp(-1),a*b*(41-40*k)/(9*g)])
    # Index 0 gives score +1, index 1 gives -2, index 2 gives 1-3a.
    law = np.array([p[0]+1-p[1]+1-p[2], 1-p[0]+p[2], p[1]])/3
    law = law*(1-miss)+np.array([0, miss, 0])
    values = np.array([1, -2, 1-3*a])
    sampled = rng.multinomial(n, law, size=20000)@values/n
    power.append(dict(coherence=k, empty=empty, erased=miss, mean=law@values,
                      cut=cut, power=np.mean(sampled>cut)))
save(name+'-power', power)
fig, (ax,bx) = figure(name, 'A meter can saturate if the comparison saturates first', (10.5,3.85))
for mode, label, color in [('take_all', 'Take both parts', orange), ('early_only', 'Take early only', blue)]:
    data = [r for r in bursts if r['mode']==mode]
    ax.plot([r['size'] for r in data], [r['clipped_wrong'] for r in data], color=color, label=label)
    if mode=='take_all':
        bx.plot([r['size'] for r in data], [r['score'] for r in data], color=green, label='Both cases coincide')
for q, title in [(ax, 'Both meters stop at 1'), (bx, 'Final meter to 2.5, escape meter to 1.5')]:
    q.axhline(0, color=gray, ls='--', lw=1)
    q.set(title=title, xlabel='Pulse energy', ylabel='Apparent quantum excess', ylim=(-.65,.65))
    q.legend(loc='lower left', fontsize=9)
finish(fig, name)
