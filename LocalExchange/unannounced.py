"""90Q. Common stopping histories and the least delayed energy reserve."""
from math import exp,log,sqrt
from scipy.optimize import brentq
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching
from scipy.stats import binom
from common import np, figure, save, finish, blue, green, orange, gray

name = "unannounced"
rng = np.random.default_rng(90017)
tol = 1e-8
pairs,numerics,mesh,history,controls,tests = [],[],[],[],[],[]


def edge(t):
    return 1. if t<=1 else brentq(lambda v: v*exp(-v)-exp(-t),0.,1.,xtol=1e-14)


def law(t,u):
    x = -np.log(u)
    return np.minimum(x,t) if t<=1 else np.where(x>=edge(t),1.,x)


def matching(y,z,dt):
    # Test whether ANY permutation of equally weighted samples works.
    cost = z[None,:]-y[:,None]
    choices = np.unique(np.maximum(0.,cost[cost>=-tol]-dt))
    def ok(v):
        adj = (cost>=-tol)&(cost<=dt+v+tol)
        return min(maximum_bipartite_matching(csr_matrix(adj),perm_type="column"))>=0
    if not len(choices) or not ok(choices[-1]):
        return -1.
    lo,hi = -1,len(choices)-1
    while hi-lo>1:
        i = (lo+hi)//2
        if ok(choices[i]):
            hi = i
        else:
            lo = i
    return choices[hi]


def reserve(s,t):
    if t<=1:
        return 0.
    return max(0.,1-edge(t)-(t-s))


for s,t in [(.5,1.),(.8,1.2),(1.,1.2),(1.15,1.2),(1.,1.75),(1.65,1.75)]:
    b = reserve(s,t)
    pairs.append(dict(early=s,late=t,early_atom=exp(-s if s<=1 else -edge(s)),
                      late_atom=exp(-edge(t)),width=1-edge(t),reserve=b))
    for n in (16,32,64,128,256):
        u = (np.arange(n)+.5)/n
        y,z = law(s,u),law(t,u)
        dense = max(0.,np.max(z-y)-(t-s))
        tested = matching(rng.permutation(y),rng.permutation(z),t-s)
        assert abs(tested-dense)<tol and dense<=b+tol
        numerics.append(dict(s=s,t=t,n=n,quantiles=dense,matching=tested,error=b-dense))
for stop in (1.05,1.2,1.5,1.75):
    for n in [1,2,4,8,16,32,64,128]:
        points = np.r_[0.,np.linspace(1.,stop,n+1)]
        b = max(reserve(s,t) for i,s in enumerate(points) for t in points[i+1:])
        assert abs(b-max(0.,1-edge(stop)-(stop-1)/n))<tol
        mesh.append(dict(end=stop,n=n,capacity=b,continuous=1-edge(stop)))
        # Greedy storage with zero initial credit. Force a rank very close
        # to the last transition, in addition to an equal-weight grid.
        u = np.r_[(np.arange(5000)+.5)/5000,exp(-edge(stop))-1e-9]
        bank = np.zeros_like(u)
        spill = bank.copy()
        prev = bank.copy()
        for s,t in zip(points,points[1:]):
            value = law(t,u)
            available = bank+t-s-(value-prev)
            assert min(available)>-tol and min(value-prev)>-tol
            spill += np.maximum(0.,available-b)
            bank = np.minimum(b,available)
            assert np.max(abs(value+bank+spill-t))<tol
            prev = value
for t in [.2,.4,.6,.8,1.,1.1,1.19,1.2]:
    for x in [.4,.5,.55,.7,.9,1.,1.1]:
        # Direct causal recipe, using the current incident fluence.
        crossing = x-log(x) if x<1 else 1.
        value = min(x,t) if t<crossing else 1.
        tank = 0. if value==1. else min(max(t-x,0.),1-edge(1.2))
        if x<edge(1.2):
            tank = 0.
        assert value+tank<=t+tol
        assert abs(value-law(t,np.exp(-x)))<tol
        history.append(dict(s=t,x=x,report=value,auxiliary=tank,combined=value+tank))

u = (np.arange(50)+.5)/50
for label,y,z in [("smooth",np.full(50,1-exp(-1)),np.full(50,1-exp(-1.2))),
                  ("decrease",np.full(50,.75),np.full(50,.6)),
                  ("same_mean_binary",law(1.,u),np.where(u<=1-exp(-1.2),1.,0.))]:
    val = matching(y,z,.2)
    controls.append(dict(model=label,min_reserve=val))
    if label=="smooth":
        assert val==0.
    else:
        assert val==-1.

n = 2000
cut = .02+sqrt(log(200)/n)
for label,p,q in [("nominal",exp(-edge(1.2)),exp(-.70)),
                  ("shifted_early",exp(-edge(1.2)),exp(-.69)),
                  ("missed_late",.98*exp(-edge(1.2)),exp(-.70)),
                  ("both",.98*exp(-edge(1.2)),exp(-.69))]:
    k = np.arange(n+1)
    exact = binom.pmf(k,n,q)@binom.sf(np.floor(n*cut+k),n,p)
    sample = ((rng.binomial(n,p,20000)-rng.binomial(n,q,20000))>n*cut).mean()
    se = sqrt(exact*(1-exact)/20000)
    assert abs(sample-exact)<6*se+.0001
    tests.append(dict(case=label,late=p,early=q,contrast=p-q,
                      threshold=cut,power=exact,simulation=sample,se=se))
for tag,rows in (("data",pairs),("matching",numerics),("mesh",mesh),
                 ("paths",history),("controls",controls),("power",tests)):
    save(name+"-"+tag,rows)

fig,(ax,bx) = figure(name,"One past must work for every stopping point",(11.,3.95))
t = np.linspace(.8,1.2,501)
l = np.array([edge(v) for v in t])
ax.fill_between(t,l,1.,where=t>1,color="#f4dece",label="No readings here")
ax.plot(t,np.minimum(l,t),color=blue,lw=2)
ax.plot(t[t>=1],np.ones(sum(t>=1)),color=blue,lw=2,label="Full store")
x = .55
y = x-log(x)
ax.plot([.8,y,y,1.2],[x,x,1.,1.],color=orange,lw=2,ls="--",label="One possible report")
ax.set(xlabel="Incident energy / capacity",ylabel="Reported energy / capacity",
       title="The probability of a full reading rises",ylim=(.37,1.06))
ax.legend(fontsize=8,loc="lower left",ncol=2)
for stop,c in [(1.2,blue),(1.75,green)]:
    r = [s for s in mesh if s["end"]==stop]
    bx.plot([s["n"] for s in r],[s["capacity"] for s in r],"o-",color=c,
            label=f"Through {stop:g} capacities")
    bx.axhline(r[-1]["continuous"],color=c,ls=":")
bx.set(title="A finer stop grid reveals the reserve",xscale="log",xlabel="Number of intervals after one capacity",
       ylabel="Required extra storage / capacity",xticks=[1,4,16,64,128],
       xticklabels=["1","4","16","64","128"],ylim=(0,.89))
bx.legend(fontsize=8,loc="lower right")
finish(fig,name)
