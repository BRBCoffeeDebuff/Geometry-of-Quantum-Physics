"""90T. Two settings, three calibrated readings, one wave ensemble."""
from common import np, save, figure, finish, blue, green, gray, orange
from scipy.optimize import linprog
from scipy.stats import binom

name = 'dimexit'
rng = np.random.default_rng(90020)


def window(x, y):
    a, b = np.sqrt(x), np.sqrt(y)
    return .5*(a-b)**2, np.where(np.maximum(x,y)>=1, 1., np.minimum(.5*(a+b)**2, 1))


def construct(x, y, z):
    if x < y:
        v, w = construct(y, x, z)
        return w, v
    a, b = np.sqrt(x), np.sqrt(y)
    if np.sqrt(2*z)>a+b and x==1:
        a = np.sqrt(2*z)-b
    cosine = np.clip((a*a+b*b-2*z)/(2*a*b), -1, 1) if b else 1
    return a, b*np.exp(1j*np.arccos(cosine))


def compare(x, y, p, z, q):
    lo, hi = window(x, y)
    lo, hi, z = [np.round(v, 12) for v in (lo, hi, z)]
    A = (z[None, :]>=lo[:, None])&(z[None,:]<=hi[:, None])
    m, n = A.shape
    G = np.vstack([np.repeat(np.eye(m), n, axis=1), np.tile(np.eye(n), m)])
    fit = linprog(-A.astype(float).ravel(), A_eq=G, b_eq=np.r_[p,q], method='highs')
    assert fit.success
    # Add endpoints as zero-mass locations, even for an empty observed interval.
    grid = np.unique(np.r_[z,lo,hi])
    f, longest = [0.], 0.
    for j, s in enumerate(grid):
        best = f[-1]
        for i, r in enumerate(grid[:j+1]):
            cost = p[(lo>=r)&(hi<=s)].sum()-q[(z>=r)&(z<=s)].sum()
            best = max(best, f[i]+cost)
            longest = max(longest, cost)
        f.append(best)
    assert abs(1+fit.fun-f[-1])<1e-8, (1+fit.fun, f[-1], grid, np.diff(grid).min())
    return dict(unmatched=f[-1], one_interval=longest, transport=1+fit.fun,
                mean_lower=p@lo, mean_upper=p@hi, mean_measured=q@z)


checks, windows = [], []
for i in range(100):
    m, n = rng.integers(3,18,2)
    x, y = rng.choice(np.linspace(0,1,21), (2,m))
    x[0] = 1
    lo, hi = window(x,y)
    for t in [0, .19, .68, 1]:
        for u,v,w in zip(x,y,(1-t)*lo+t*hi):
            a,b = construct(u,v,w)
            err = np.max(abs(np.minimum(1, [abs(a)**2,abs(b)**2,abs(a-b)**2/2])-[u,v,w]))
            assert err<1e-8
            windows.append(dict(test=i, x=u, y=v, dark=w, residual=err))
    p = rng.dirichlet(np.ones(m))
    if i%5:
        z = np.linspace(0,1,n)
        q = rng.dirichlet(np.ones(n))
    else:
        z = rng.uniform(lo, hi)
        q = p.copy()
    result = compare(x, y, p, z, q)
    if not i%5:
        assert result['unmatched']<1e-8
    checks.append(dict(test=i, direct=m, dark=len(q), **result))
save(name+'-data', checks)
save(name+'-waves', windows)
rows = []
for label, args in [('interior', [[.81,1],[.01,1],[.5,.5],[0,1],[.5,.5]]),
                    ('separate', [[0,1],[0,0],[.5,.5],[.35],[1]]),
                    ('saturated', [[1,1],[0,1],[.6,.4],[.1,.9],[.4,.6]]),
                    ('exclusive', [[1,0],[0,1],[.5,.5],[0],[1]])]:
    rows.append(dict(case=label,**compare(*map(np.array,args))))
save(name+'-controls', rows)

N = 500
cut = .03+2*np.sqrt(np.log(200)/(2*N))
def rates(eta, d, err=.001):
    # Raw joint laws from independent transmission, then clipping at one.
    p = np.array([.09,.90,.01])
    def no(weight, m):
        return (1-err)**m * (p @ ((1-eta*weight)**np.arange(3)))
    empty = no(1,2)
    single = 2*(no(.5,1)-empty)
    dark = 1-no(d,1)
    return single, dark, empty


power = []
for eta in [0,.2,.4,.6,.8,1]:
    for d in [.01,.1,.25,.5]:
        single,dark,empty = rates(eta,d)
        for missing in [0,.05]:
            p = (1+single-dark)*(1-missing)/2
            sim = rng.binomial(N,p,20000)
            assert abs(2*p-1-((single-dark)*(1-missing)-missing)) < 1e-12
            power.append(dict(eta=eta, dark_fraction=d, missing=missing, direct=single,
                              mixed=dark, blank=empty, mean=2*p-1, cutoff=cut,
                              power=binom.sf(np.floor(N*(cut+1)/2),N,p),
                              estimated=np.mean(2*sim/N-1>cut)))
save(name+'-power', power)
fig, (ax,bx) = figure(name, 'One input pair limits the light left after subtraction', (10.6,3.9))
s = np.linspace(0,1,401)
lo, hi = window(np.full_like(s,.81), s)
ax.fill_between(s[:-1],lo[:-1],hi[:-1],color=blue,alpha=.17)
ax.plot(s[:-1], lo[:-1],color=blue, label='Minimum difference energy')
ax.plot(s[:-1], hi[:-1],color=blue)
ax.plot([.01,.01],[.32,.5],lw=4,color=orange,label='Other reading 0.01')
ax.axhline(.25,color=green,ls='--',label='Audit threshold')
ax.set(xlabel='Other direct reading (first = 0.81)', ylabel='Difference port reading',ylim=(-.02,1.04))
ax.legend(fontsize=8,loc='center right')
q = np.linspace(0,1,251)
for d,color in [(.01,blue),(.25,green),(.5,orange)]:
    bx.plot(q, [rates(e,d)[0]-rates(e,d)[1] for e in q], color=color, label=f'Difference probability {d:g}')
bx.axhline(cut,ls='--',color=gray,label='500-launch cutoff')
bx.set(xlabel='Transmission before the choice',ylabel='Direct event rate minus audit rate',ylim=(-.04,1.03))
bx.legend(loc='upper left',fontsize=8)
finish(fig, name)
