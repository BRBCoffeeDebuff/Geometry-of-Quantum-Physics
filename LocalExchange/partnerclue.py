"""92T. Minimum uniform response dependence for a half-empty two-photon input."""
from itertools import combinations, product
from math import comb, sqrt, log, exp, ceil
from scipy.optimize import linprog, brentq
from common import np, save, figure, finish, green, orange, blue, gray

name = "partnerclue"
pool = range(6)
groups = list(combinations(pool, 3))
weights = np.array([[comb(h,r)*comb(6-h,3-r)/20 for r in range(4)] for h in range(7)])
old = np.array([0,-1,3,-18])/21


def counts(ps):
    out = [1.]
    for x in ps:
        out = np.convolve(out, [1-x, x])
    return out


def optical(d):
    out = np.zeros(4)
    for n in (0, 2):
        for routes in product(range(4), repeat=n):  # 0 means lost
            for flags in product((0,1), repeat=3):
                k = sum(i+1 in routes or bit for i,bit in enumerate(flags))
                out[k] += .5*4**(-n)*d**sum(flags)*(1-d)**(3-sum(flags))
    quiet = [(.5+.5*(1-j/4)**2)*(1-d)**j for j in range(4)]
    p = [comb(3,k)*sum((-1)**i*comb(k,i)*quiet[3-k+i] for i in range(k+1)) for k in range(4)]
    assert np.max(abs(out-p)) < 1e-12
    return out


def score(a):
    h = 1-a
    b = (1/3+a*h)/(1-2*a*h)
    g = 6/h**3+3*a/h-3*b*(a/h)**2
    return np.array([0., -b, 1., -g])


def vertices(a):
    # Choose either endpoint for each member independently in a given triple.
    return np.array([[counts((1-a)*(np.arange(3)<r) + a*np.array(bits))
                      for bits in product((0,1),repeat=3)] for r in range(4)])


def distance(a, p):
    # LP for closest mixture of product records. No test score supplied.
    # x[r,c] is the weight of corner c with r strong sites in the active triple.
    V = vertices(a).reshape(32,4).T
    marginal = np.kron(np.eye(4), np.ones((1,8)))
    eq = np.block([[marginal,-weights.T,np.zeros((4,4))],
                   [np.zeros((1,32)), np.ones((1,7)), np.zeros((1,4))]])
    mat = np.c_[V,np.zeros((4,7))]
    lp = linprog(np.r_[np.zeros(39), .5*np.ones(4)],
                 A_ub=np.r_[np.c_[mat,-np.eye(4)],np.c_[-mat,-np.eye(4)]], b_ub=np.r_[p,-p],
                 A_eq=eq,b_eq=[0,0,0,0,1], options={'primal_feasibility_tolerance':1e-10,
                                                  'dual_feasibility_tolerance':1e-10})
    assert lp.success, lp.message
    return lp.fun


def imitate(h,a):
    # Generate all eight bit patterns, not only totals, separately for every group.
    # Uniform choice of which weak site is eligible when one strong site is present.
    table = np.zeros((20,8))
    bits = np.array(list(product((0,1),repeat=3)))
    for strong in combinations(pool,h):
        for j,G in enumerate(groups):
            t = np.array([i in strong for i in G],dtype=float)
            if t.sum()==1:
                choices = [(1-a)*t + a*e for e in np.eye(3) if not e@t]
            elif t.sum()==3:
                choices = [(1-a)*t]
            else:
                choices = [t]
            for v in choices:
                table[j] += np.where(bits,v,1-v).prod(axis=1)/(comb(6,h)*len(choices))
    assert np.max(np.ptp(table,axis=0)) < 1e-11
    avg = np.bincount(bits.sum(axis=1),weights=table[0])
    assert np.max(abs(table - [avg[k]/comb(3,k) for k in bits.sum(axis=1)])) < 1e-11
    return avg


def boundary(d):
    p = optical(d)
    a = brentq(lambda x: score(x)@p, .15, .2, xtol=1e-14)
    lo,hi = 0.,1.
    for i in range(22):
        mid = (lo+hi)/2
        if distance(mid,p) < 1e-9:
            hi = mid
        else:
            lo = mid
    assert abs(hi-a) < 3e-6
    table = np.array([imitate(h,a) for h in (0,2,3)]).T
    mix = np.linalg.solve(table[[0,1,3]],p[[0,1,3]])
    err = np.max(abs(table@mix-p))
    assert err<1e-8 and mix.min()>-1e-12
    if d==0:
        assert abs(a-(1-sqrt(3/7))/2)<1e-10
    return dict(dark=d,a=a,lp_low=lo,lp_high=hi,w0=mix[0],w2=mix[1],w3=mix[2],
                reconstruction_error=err,p0=p[0],p1=p[1],p2=p[2],p3=p[3])


results = [boundary(d) for d in (0,.0001,.001)]
save(name+'-data',results)
p = optical(.0001)
diagnostics = []
all_cases = []
for a in [0,.05,.1,.14,.15,.16,.17,results[1]['a'],results[0]['a'],.18,.19,.2,.25,1]:
    V = vertices(a)
    fixed = (V@old).max(axis=1)
    best = (weights@fixed).max()
    launch = []
    for strong in product((0,1),repeat=6):
        r = np.array([sum(strong[i] for i in G) for G in groups])
        launch.append(fixed[r].mean())
        if .15<=a<=.2:
            S = score(a)
            bound = (V@S).max(axis=1)
            assert np.max(abs(bound-[0,-1/3,1,-6])) < 1e-10
            assert bound[r].mean() < 1e-10
            all_cases.append(dict(a=a,types=''.join(map(str,strong)),old_best=launch[-1],
                                  new_best=bound[r].mean(),strong=sum(strong)))
    assert abs(max(launch)-best) < 1e-10
    diagnostics.append(dict(a=a,old_max=best,old_optical=p@old,closest_TV=distance(a,p),
                            adjusted_optical=score(a)@p/np.ptp(score(a)) if .15<=a<=.2 else ''))
save(name+'-checks',diagnostics)
save(name+'-sites',all_cases)

# Compare private continuous phase blur, a disclosed draw, and a finite imitation.
def phase_bins(delta,W,n):
    # Exact interval intersections, accumulate bin masses of shifted copies.
    edges = np.linspace(0.,W+delta,n+1)
    rows = [np.maximum(0,np.minimum(edges[1:],s+W)-np.maximum(edges[:-1],s))/W
            for s in (0.,delta)]
    return np.abs(rows[0]-rows[1]).sum()/2


controls = []
for delta in (0,.0000001,.15,results[0]['a'],1.,1.1):
    # Known starting phase. Uniform extra angle in [0,1] radian.
    for n in (100,1000,10000):
        tv = phase_bins(delta,1,n)
        true = min(delta,1)
        assert abs(true-tv) <= 2*(1+delta)/n+1e-12
        controls.append(dict(span_rad=delta,bins=n,private_TV=true,binned_TV=tv,
                             disclosed_TV=int(delta>0)))
save(name+'-phase', controls)
# Conditional independence removed: same singleton probability for every
# partner, by choosing uniform active sites after sampling an optical total.
marg = sum(k*p[k]/3 for k in range(4))
assert abs(marg-(1-(1-.0001)*(1+.75**2)/2)) < 1e-10
# The same count probabilities can be transmitted with arbitrarily close tags.
# Ten possible tags, one for each partner pair at fixed site. A shared uniform
# cyclic relabeling makes their measured distributions coincide for all settings.
tag = np.add.outer(np.arange(10),np.arange(10))%10
for j in range(10):
    assert sorted(tag[j].tolist())==list(range(10))
    assert np.all((tag[:,j]-np.arange(10))%10==j)

y = score(.15)/np.ptp(score(.15))
mean = p@y
var = p@((y-mean)**2)
risk,bias = .005,.0003
assert mean>2*bias
needed = ceil((sqrt(log(1/risk)/2)+sqrt(log(20)/2))**2/(mean-2*bias)**2)
test = []
for n in [2_000_000,needed]:
    cutoff = bias+sqrt(log(1/risk)/(2*n))
    excess = max(0,cutoff-mean)
    upper = (var/n)/(var/n+excess**2)
    lower = 1-exp(-2*n*max(0,mean-bias-cutoff)**2)
    test.append(dict(n=n,forecast=mean,variance=var,cutoff=cutoff,nominal_power_upper=upper,
                     robust_power_lower=lower,**{'y'+str(k):s for k,s in enumerate(y)}))
assert test[0]['nominal_power_upper']<.05 and test[1]['robust_power_lower']>=.95
save(name+'-power',test)

fig, (ax,bx) = figure(name,"How much may the choice of partners change a detector's response?",(10.0,3.9))
x = np.linspace(0,.2,201)
mx = np.array([(weights@(vertices(a)@old).max(axis=1)).max() for a in x])
ax.plot(100*x,100*mx,color=orange,lw=2.3,label="Best imitating score")
ax.axhline(100*(p@old),ls='--',color=blue,label="Optical forecast")
ax.set(xlabel="Allowed change (percentage points)",ylabel="Mean score × 100",title="The earlier score loses its advantage")
ax.legend(loc='lower right')
grid = np.linspace(.15,.2,101)
gap = np.array([score(a)@p/np.ptp(score(a)) for a in grid])
bx.plot(100*grid,1000*gap,color=green,lw=2.4,label="Reweighted score gap")
bx.axhline(0,lw=1,color=gray)
bx.axvline(100*results[1]['a'],color=gray,ls=":")
bx.text(17.39,.92,"Exact imitation\nfrom 17.23 points",fontsize=9)
bx.scatter([100*d['a'] for d in diagnostics if .15<=d['a']<=.2],
           [1000*d['closest_TV'] for d in diagnostics if .15<=d['a']<=.2],
           color=blue,s=25,label="Distance to best table",zorder=3)
bx.set(xlabel="Allowed change (percentage points)",ylabel="Difference × 1,000",title="Matching all four counts is harder")
bx.legend(loc='lower left',fontsize=9)
finish(fig,name)
