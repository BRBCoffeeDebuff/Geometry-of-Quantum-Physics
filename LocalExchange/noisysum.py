"""Information about brightness before and after adding bounded-error readings."""
from math import exp, sqrt, log, ceil, comb, factorial
from scipy.stats import poisson
from common import np, save, figure, finish, blue, orange, green, gray

name = "noisysum"
seed = 82010
rng = np.random.default_rng(seed)
top = 40
assert poisson.sf(top, 4) < 1.e-25
marks = {"one":1., "double":2., "irrational":sqrt(2), "close":1+.001*sqrt(2), "edge":None}
widths = [.08,.12,.17,.2,.25,.3,1/3,.36,.4,.5,.6,.8,1.,1.25]


def atoms(model, rate):
    # Draw count first and allocate to the two possible payments with equal chance.
    b = marks[model]
    if b is None:  # A single report is 1 or 2. Higher intensity sums these.
        return np.arange(rate, 2*rate+1, dtype=float), np.array(
            [comb(rate, k)*.5**rate for k in range(rate+1)])
    pmf = {}
    for n in range(top+1):
        mass = exp(-rate)*rate**n/factorial(n)
        for k in range(n+1):
            amount = n-k+k*b
            pmf[amount] = pmf.get(amount, 0.) + mass*comb(n,k)*.5**n
    u = np.array(sorted(pmf))
    v = np.array([pmf[x] for x in u])
    assert abs(v.sum()-1.) < 1.e-13
    return u,v


def component(u, m, h, knots, n):
    # On each knot interval the density is constant, linear or quadratic.
    # Sum values locally at 0, 1/2, 1 to avoid cumulative cancellation in the tails.
    v = np.zeros((len(knots)-1,3))
    for x,p in zip(u,m):
        i, j = np.searchsorted(knots,[x,x+n*h])
        if n == 1:
            v[i:j] += p/h
        else:
            lo, hi = knots[i:j], knots[i+1:j+1]
            g = np.column_stack([lo, .5*(lo+hi), hi])
            z = np.minimum((g-x)/h, n-(g-x)/h)
            if n == 3:
                val = np.where(z<=1, .5*z*z, .75-(z-1.5)**2)
            else:
                val = z
            v[i:j] += p/h*np.maximum(val,0.)
    return v


def evaluate(m, h, n, counts, orders):
    u,p = atoms(m, counts)
    r,q = atoms(m, 2*counts)
    knots = np.unique(np.concatenate([x+k*h for x in (u,r) for k in range(n+1)]))
    widths = np.diff(knots)
    v = component(u,p,h,knots,n)
    w = component(r,q,h,knots,n)
    weights = np.array([1.,4.,1.])/6
    assert max(abs(widths@(a@weights)-1) for a in (v,w)) < 1.e-11
    def integrate(order):
        if n == 1:
            return widths@np.sqrt(v[:,0]*w[:,0])
        t,c = np.polynomial.legendre.leggauss(order)
        M = np.array([t*(t-1)/2, 1-t*t, t*(t+1)/2])
        A,B = np.maximum(v@M,0.),np.maximum(w@M,0.)
        return widths@(np.sqrt(A*B)@(c/2))
    return [integrate(order) for order in orders]


rows = []
for model in marks:
    for w in widths:
        L = evaluate(model,w,1,1,[1])[0]**2
        s = evaluate(model,w,2,2,[48,96])
        g = evaluate(model,w,3,2,[24,48])
        err = max(abs(g[1]-g[0]),abs(s[1]-s[0]))
        assert err < 1.e-6, (w,model,err)
        assert g[1]+1.e-7 >= s[1] and s[1]+1.e-7 >= L
        if model in ("edge","one") and w<=1/3:
            assert abs(g[1]-L)<1.e-11
        rows.append(dict(model=model, width=w, pair=L, sum_only=s[1], extra=g[1],
                         gap=g[1]-L, refinement=err, tail=poisson.sf(top,4)))
save(name+"-data", rows)

# Independent control at w=.2. Obtain probabilities on integers by expanding
# exp(t*(G(z)-1)) via its derivative, not by assigning events to sizes.
def recursive(b,t):
    p = np.zeros(101)
    p[0] = exp(-t)
    for j in range(1,len(p)):
        p[j] = t/(2*j)*(p[j-1]+(b*p[j-b] if j>=b else 0))
    return p


checks, preds = [], []
for model,b in [("one",1),("double",2)]:
    p,q = recursive(b,1),recursive(b,2)
    g,d = np.convolve(p,p),np.convolve(q,q)
    row = next(x for x in rows if x["width"]==.2 and x["model"]==model)
    ref1,ref2 = np.sqrt(p*q).sum()**2, np.sqrt(g*d).sum()
    err = max(abs(ref1-row["pair"]),abs(ref2-row["extra"]))
    assert err < 1.e-12
    checks.append(dict(model=model, pair=ref1, extra=ref2, error=err))
    for rate,u in [(1,p),(2,q)]:
        plus,minus = u[1]**2,2*u[0]*u[2]
        N = 400000
        readings = rng.poisson(rate/2,(N,2)) + b*rng.poisson(rate/2,(N,2)) + rng.uniform(0,.2,(N,2))
        k = np.floor(readings).astype(int)
        score = .5*np.all(k==1,axis=1)-.5*((k.sum(axis=1)==2)&(k[:,0]!=1))
        target = (plus-minus)/2
        assert abs(score.mean()-target)<6*score.std()/sqrt(N)
        preds.append(dict(model=model,rate=rate,plus=plus,minus=minus,expected=target,
                          N=N,seed=seed,estimate=score.mean(),se=score.std()/sqrt(N)))
save(name+"-checks",checks)
save(name+"-sample",preds)

cut = (preds[0]["expected"]+preds[2]["expected"])/2
margin = abs(cut)-.005
N = ceil(log(100)/(2*margin**2))
trials = []
for index,bias in [(0,-.005),(2,.005)]:
    row = preds[index]
    plus,minus = row["plus"],row["minus"]
    reps = 30000
    p,m,_ = rng.multinomial(N,[plus,minus,1-plus-minus],size=reps).T
    z = (p-m)/(2*N)+bias
    trials.append(dict(model=row["model"],expected=row["expected"],bias=bias,N_pairs=N,
                       reject_below=cut,reps=reps,seed=seed,rejected=np.mean(z<cut),
                       sd=np.std(z,ddof=1)))
save(name+"-trials",trials)

fig,(a,b) = figure(name,"Can we throw away the two readings and keep a noisy sum?",(11.3,4.55))
for m,l,c in [("one","One size",blue),("double","Sizes 1 and 2",orange),
              ("irrational",r"Sizes 1 and $\sqrt{2}$",green)]:
    z = [v for v in rows if v["model"]==m]
    a.plot(widths,[v["gap"] for v in z],".-",label=l,color=c)
    if m=="one":
        for key,lab,col in [("pair","Separate readings",blue),("sum_only","Sum",green),
                            ("extra","Sum with extra blur",orange)]:
            b.plot(widths,[v[key] for v in z],".-",label=lab,color=col)
for ax in a,b:
    ax.axvline(1/3,color=gray,ls=":",lw=1.3)
    ax.set_xlabel("Error interval width in reference units")
    ax.legend(loc="upper left",fontsize=9,frameon=True,facecolor="white",edgecolor="white",framealpha=1)
a.set(title="Loss of brightness information",ylabel="Increase in overlap",ylim=(-.0006,.015))
b.set(title="One size with three ways to read it",ylabel="Statistical overlap",ylim=(.840,.866))
finish(fig,name)
