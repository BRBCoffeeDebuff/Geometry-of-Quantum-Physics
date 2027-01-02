"""90V. Four settings and two steady response curves."""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.stats import beta
from itertools import product

name = 'tradeplaces'
rng = np.random.default_rng(90022)
t = .16
n = 200000
risk = .005/6


def gap(v):
    a,b,w,y,c,d = np.asarray(v).T
    return np.maximum(a-w,0)*np.maximum(b-y,0)-c-d


def optics(eta, h, extra, r=t):
    ports = [(r/2,.5),(.5,r/2),(h,0),(0,h)]
    p = np.array([.09,.91-extra,extra])
    out = []
    for q in ports:
        a,b = np.array(q)*eta
        no = lambda x,j: .999**j*(p@((1-x)**np.arange(3)))
        zero = no(a+b,2)
        analytic = np.array([zero,no(b,1)-zero,no(a,1)-zero,1-no(b,1)-no(a,1)+zero])
        enum = np.zeros(4)
        for j in range(3):
            for results in product([0,1,2],repeat=j):
                for dx,dy in product([0,1],repeat=2):
                    k = int(dx or 1 in results)+2*int(dy or 2 in results)
                    enum[k] += p[j]*np.prod(np.array([1-a-b,a,b])[list(results)])*.001**(dx+dy)*.999**(2-dx-dy)
        assert max(abs(enum-analytic))<1e-8
        out.append(analytic)
    return np.array(out)


def summary(hist):
    a,b,w,y = hist
    return np.stack([a[...,1]+a[...,3],b[...,2]+b[...,3],w[...,1]+w[...,3],
                     y[...,2]+y[...,3],a[...,3],b[...,3]],axis=-1)


def lower(obs):
    # Cache limits at distinct integers for repeated complete experiments.
    numbers, idx = np.unique(obs,return_inverse=True)
    lo = np.zeros(len(numbers))
    hi = np.ones(len(numbers))
    mask = numbers>0
    lo[mask] = beta.ppf(risk,numbers[mask],n-numbers[mask]+1)
    mask = numbers<n
    hi[mask] = beta.ppf(1-risk,numbers[mask]+1,n-numbers[mask])
    return gap(np.where(np.arange(6)<2,lo[idx].reshape(obs.shape),hi[idx].reshape(obs.shape)))


pred, cases = [], []
for h, extra, eb in [(.001,.01,.75),(.01,.01,.75),(.001,.02,.75),(.001,.01,.42),(.04,.01,.75)]:
    raw = optics([.8,eb],h,extra)
    for arm, row in enumerate(raw):
        pred.append(dict(h=h,extra=extra,eff2=eb,setting=arm,blank=row[0],first=row[1],second=row[2],both=row[3]))
    for miss in [0,.0001,.0005]:
        hist = [rng.multinomial(n,np.r_[row*(1-miss),miss],size=6000) for row in raw]
        obs = summary(hist)
        obs[:,2:] += np.stack([x[:,4] for x in [hist[2],hist[3],hist[0],hist[1]]],axis=-1)
        v = summary(raw)*(1-miss)+np.array([0,0,1,1,1,1])*miss
        margin = lower(obs)
        cases.append(dict(h=h,extra=extra,eff2=eb,missing=miss,a=v[0],b=v[1],wa=v[2],wb=v[3],c1=v[4],c2=v[5],
                          gap=gap(v),median_limit=np.median(margin),power=np.mean(margin>.0002)))
save(name+'-data',cases)
save(name+'-optics',pred)
checks = []
for j in range(1500):
    e,l = rng.lognormal(0,2,(2,120))
    z = (e+l-2*np.sqrt(e*l)*rng.uniform(-1,1,120))/2
    cuts = rng.lognormal(0,2,(2,3))
    f = lambda a: (a[:,None]>=cuts[0]).mean(axis=1)
    g = lambda a: a/(a+cuts[1,0])
    s = np.minimum(np.minimum(e,l),t*np.maximum(e,l))
    v = np.mean([f(t*e),g(t*l),f(z),g(z),f(t*e)*g(l),f(e)*g(t*l)],axis=1)
    assert gap(v)<1e-8
    assert np.all(f(s)*g(s)<=f(t*e)*g(l)+f(e)*g(t*l)+1e-8)
    checks.append(dict(case=j,score=gap(v),association=(f(s)*g(s)).mean()-f(s).mean()*g(s).mean()))
save(name+'-check',checks)
control = []
# Exact length of intersection with each complementary threshold output cell.
for j in range(100):
    x,y = rng.dirichlet([1,1,1])[:2]
    u,v = .8*x,.75*y
    edges = sorted([0,u,1-v,1])
    hist = np.zeros(4)
    for left,right in zip(edges,edges[1:]):
        q = (left+right)/2
        hist[int(u>q)+2*int(v>1-q)] += right-left
    assert np.allclose(hist,[1-u-v,u,v,0],atol=1e-10,rtol=0)
    control.append(dict(x=x,y=y,first=hist[1],second=hist[2],blank=hist[0],both=hist[3]))
save(name+'-coordination',control)
fig,(ax,bx)=figure(name,'Two different counters, each with its own stable response',(10.8,3.9))
for h,color in [(.001,blue),(.01,green),(.04,orange)]:
    absc = np.linspace(0,.035,90)
    ax.plot(absc*100,[gap(summary(optics([.8,.75],h,z))) for z in absc],
            label=f'Difference probability {h:g}',color=color)
ax.axhline(0,ls='--',color=gray)
ax.set(xlabel='Two-photon launches (%)',ylabel='Expected excess over the wave bound')
ax.legend(fontsize=8)
for k,color in [(0,blue),(3,green),(6,orange)]:
    block=cases[k:k+3]
    bx.plot([r['missing']*100 for r in block],[r['power'] for r in block],'o-',color=color,
            label=f"Difference {block[0]['h']:g}, pairs {100*block[0]['extra']:g}%")
bx.set(xlabel='Missing records (%)',ylabel='Simulated rejection frequency',ylim=(-.04,1.08))
bx.legend(fontsize=8,loc='center right')
finish(fig,name)
