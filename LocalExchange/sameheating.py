"""90O. Equal mean energy in a recovering layer, three different records."""
from itertools import product
from math import exp,sqrt
from scipy.stats import binom
from common import np, save, figure, finish, blue, green, orange, gray

name = "sameheating"
rng = np.random.default_rng(90015)
tol = 1e-9
data,partitions,moments,mc,signals,guard,decision,flashes = [],[],[],[],[],[],[],[]


def drive(e,gaps):
    partial = 0.
    uptake = []
    for j,p in enumerate(e):
        if j:
            partial *= exp(-gaps[j-1])
        inc = -np.expm1(-p)*(1-partial)
        uptake.append(inc)
        partial += inc
    return np.array(uptake)


def segments(e,gaps):
    for mask in product([0,1],repeat=len(gaps)):
        prob = np.prod(np.where(mask,-np.expm1(-gaps),np.exp(-gaps)))
        cells = np.split(e,np.flatnonzero(mask)+1)
        yield mask,prob,np.array([sum(c) for c in cells])


def full_pmf(e,gaps):
    # Columns are the probabilities of empty and full. Count entries.
    arr = np.array([[1.,0.]])
    for j,p in enumerate(e):
        if j:
            dumped = arr[:,1]*(-np.expm1(-gaps[j-1]))
            arr[:,0] += dumped
            arr[:,1] -= dumped
        new = np.zeros((len(arr)+1,2))
        new[:-1,0] = arr[:,0]*exp(-p)
        new[:-1,1] = arr[:,1]
        new[1:,1] += arr[:,0]*(-np.expm1(-p))
        arr = new
    return arr.sum(axis=1)


def trial(label,e,gaps,N,mu,site_cont,site_disc):
    n = 50000
    X = np.zeros((n,N))
    B = X.copy()
    total_c = np.zeros(n)
    total_d = np.zeros(n)
    for j,p in enumerate(e):
        if j:
            keep = rng.exponential(size=X.shape)>gaps[j-1]
            X *= keep
            B *= keep
        addition = (1-X)*(-np.expm1(-p))
        one = (B==0)*(rng.exponential(size=B.shape)<p)
        assert p>=1. and np.all(addition<=p+tol)
        X += addition
        B += one
        for tag,T,inc in [("partial",total_c,addition),("full",total_d,one)]:
            Y = inc.mean(axis=1)
            T += Y
            se = Y.std(ddof=1)/sqrt(n)
            assert abs(Y.mean()-mu[j])<6*se+.0001
            signals.append(dict(train=label,N=N,pulse=j,rule=tag,
                            mean=mu[j],simulation=Y.mean(),se=se))
    for tag,T,variance in [("partial",total_c,site_cont/N),("full",total_d,site_disc/N)]:
        y = (T-mu.sum())**2
        se = y.std(ddof=1)/sqrt(n)
        assert abs(y.mean()-variance)<6*se+.0001
        mc.append(dict(train=label,N=N,rule=tag,variance=variance,
                       empirical_msd=y.mean(),se=se))


trains = [("unit",[1.],[]),("same_time",[1.,1.],[0.]),("short",[1.,1.],[.1]),
          ("half_reset",[1.,1.],[np.log(2)]),("long",[1.,1.],[10.]),
          ("recovered",[1.,1.],[np.inf]),("varied",[2.,1.,1.5],[.4,2.]),
          ("held",[1.,1.1,2.,1.3,1.7],[.7,.2,1.3,.1])]
for label,e,g in trains:
    e,g = np.array(e),np.array(g)
    u = drive(e,g)
    double = drive(2*e,g).sum()
    f = u.sum()
    partial = conditional = check = 0.
    for mask,p,v in segments(e,g):
        y = -np.expm1(-v)
        check += p*y.sum()
        partial += p*(y.sum()-f)**2
        conditional += p*(y*(1-y)).sum()
        partitions.append(dict(train=label,cuts="m"+"".join(map(str,mask)),weight=p,
                            mean=y.sum(),extra=(y*(1-y)).sum()))
    pmf = full_pmf(e,g)
    k = np.arange(len(pmf))
    full = pmf@(k-f)**2
    assert max(abs(pmf.sum()-1),abs(pmf@k-f),abs(f-check),
               abs(conditional-(double-f)),abs(full-conditional-partial))<tol
    data.append(dict(train=label,mean=f,twice=double,partial_variance=partial,
                     full_variance=full,extra=conditional,naive_site=full/(double-f)))
    for N in [1,4,16]:
        law = np.array([1.])
        for _ in range(N):
            law = np.convolve(law,pmf)
        j = np.arange(len(law))/N
        assert abs(law@(j-f)**2-full/N)<tol
        for x,p in zip(j,law):
            moments.append(dict(train=label,N=N,energy=x,probability=p))
        trial(label,e,g,N,u,partial,full)

for e in [.01,.1,.5,.99,1.,2.]:
    mean = -np.expm1(-e)
    guard.append(dict(input=e,partial=mean,full_if_accepted=1.,attempt=mean,
                      success_shortfall=max(0.,1-e),mean_fits=int(e>=mean)))
for mode,p in [("full",.05),("partial",.95)]:
    error = binom.sf(9,20,p) if mode=="full" else binom.cdf(10,20,p)
    assert error<.005
    decision.append(dict(rule=mode,bound_on_wrong_side=error,independent_trials=20))
for gap in np.linspace(0,6,121):
    p = 1-exp(-1)
    r = exp(-gap)
    v = p**4*r*(1-r)
    m = 2*p-r*p*p
    u = 1-exp(-2)
    plus = 2*u-r*u*u-m
    flashes.append(dict(gap=gap,mean=m,partial=v,extra=plus,full=v+plus))

for tag,rows in (("data",data),("cuts",partitions),("law",moments),("trials",mc),
                 ("timing",signals),("guard",guard),("test",decision),("pair",flashes)):
    save(name+"-"+tag,rows)
fig,(ax,bx) = figure(name,"The same mean release can conceal different energy records",(10.8,3.9))
x = np.array([r["gap"] for r in flashes])
ax.plot(x,[r["mean"] for r in flashes],color=blue,label="All three models")
ax.set(xlabel="Gap / recovery time",ylabel="Mean energy / capacity",
       title="Two equal flashes, one capacity each",ylim=(.8,1.32))
ax.legend(loc="lower right",fontsize=8)
for tag,c,label in [("full",orange,"Entire site fills"),("extra",gray,"If recovery noise is omitted"),
                    ("partial",green,"Site fills by a fraction")]:
    bx.plot(x,[r[tag] for r in flashes],color=c,label=label,ls="--" if tag=="extra" else "-")
bx.set(xlabel="Gap / recovery time",ylabel="Variance / capacity squared",
       title="A single site, three variance predictions",ylim=(-.02,.52))
bx.legend(loc="center right",fontsize=8)
finish(fig,name)
