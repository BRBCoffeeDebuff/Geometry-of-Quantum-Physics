"""92U. Two average response costs and an independent optical monitor."""
from itertools import combinations, product
from math import exp, log, sqrt, comb, erf
from scipy.stats import beta, binom
from scipy.special import roots_laguerre
from common import np, save, figure, finish, blue, orange, green, gray

name = "tenpaths"
groups = np.array(list(combinations(range(6),3)))
points = np.array([0,-1,3,-18])
rng = np.random.default_rng(92021)


def extrema(k,r):
    # k variable stations, r of the fixed ones always flash. All choices
    # of fixed stations are related by permutation. Index the ten answers
    # at each variable station with the bits of a number from 1 to 1022.
    var = np.zeros((1022,20),dtype=np.int8)
    var[:,(groups==0).any(axis=1)] = (np.arange(1,1023)[:,None]>>np.arange(10)) % 2
    t = var.sum(axis=1)
    c = t*(10-t)
    fixed = ((groups>=k)&(groups<k+r)).sum(axis=1).astype(np.int8)
    if k==1:
        total = points[fixed+var].sum(axis=1)
        pairs = c
    else:
        var2 = np.zeros_like(var)
        var2[:,(groups==1).any(axis=1)] = var[:,(groups==0).any(axis=1)]
        total = np.zeros((len(t),len(t)),dtype=np.int16)
        for j in range(20):
            total += points[fixed[j]+var[:,j,None]+var2[None,:,j]].astype(np.int16)
        pairs = c[:,None]+c[None,:]
    return dict(variable=k,fixed_yes=r,assignments=total.size,best_points=total.max()/20,
                best_per_site=total.max()/20/k,best_per_pair_cost=(total*45/(20*pairs)).max())


ext = [extrema(k,r) for k in (1,2) for r in range(7-k)]
# Independently relax the requirement that all declared variable sites vary.
for k,expected in [(1,[0,.3,1.2,1.2,-1.2,-7.5]),(2,[.6,1.35,2.3,1.95,-1.2])]:
    for r,upper in enumerate(expected):
        value = sum(comb(r,j)*comb(k,t)*comb(6-r-k,3-j-t)*max(points[j:j+t+1])
                    for j in range(4) for t in range(4-j))/20
        assert abs(value-upper)<1e-12
        assert all(v["best_points"]<=upper for v in ext if v["variable"]==k and v["fixed_yes"]==r)
for k in range(3,7):
    # Upper bounds only. For k>=3 the score never exceeds 3 and each
    # nonconstant column has at least nine disagreeing pairs.
    ext.append(dict(variable=k,fixed_yes="any",assignments=0,best_points=3,
                    best_per_site=3/k,best_per_pair_cost=15/k))
assert max(r['best_per_site'] for r in ext)==1.2
assert max(r['best_per_pair_cost'] for r in ext)==5.25
save(name+'-extrema',ext)


def reproduce(which):
    mix = (53/128,45/128,30/128) if which=="range" else (13/28,15/56,15/56)
    out = np.zeros((20,8))
    A = B = 0.
    for role,w in enumerate(mix):
        # Empty list, two fixed, or two fixed with one variable.
        for fixed in combinations(range(6),2):
            for i in set(range(6))-set(fixed):
                prob = w/60
                answers = np.isin(groups,fixed).astype(int) if role else np.zeros((20,3),int)
                if role==2:
                    # With one variable station, on groups containing that site,
                    # fire with exactly one fixed yes (range) or fewer than two (pair).
                    count = answers.sum(axis=1)
                    answers[groups==i] = (count[(groups==i).any(axis=1)]==1 if which=="range"
                                           else count[(groups==i).any(axis=1)]<2)
                for s in range(6):
                    t = answers[groups==s].sum()
                    A += prob*(0<t<10)/6
                    B += prob*t*(10-t)/270
                out[np.arange(20),answers@np.array([4,2,1])] += prob
    target = np.array([17,3,3,2,3,2,2,0])/32
    err = np.max(abs(out-target))
    assert err < 1e-12
    assert abs((A-5/128) if which=="range" else (B-1/112)) < 1e-12
    return dict(cost=which,blank=mix[0],two=mix[1],variable=mix[2],range=A,
                pair=B,max_pattern_error=err)


save(name+'-data',[reproduce(kind) for kind in ("range","pair")])

def dark(v):
    n = len(v)
    # First splitter at amplitude 1/sqrt(n), then loss included in v.
    outputs = np.fft.fft(v/np.sqrt(n),axis=0,norm="ortho")
    D = (abs(outputs[1:])**2).sum()
    variance = (abs(v-v.mean(axis=0))**2).sum()/n
    dist2 = np.array([(abs(v[i]-v[j])**2).sum() for i,j in combinations(range(n),2)])
    assert np.allclose([variance,dist2.mean()*9/20], D, rtol=1e-9,atol=1e-18)
    assert dist2.max() <= 20*D*(1+1e-9)+1e-25
    return D,dist2


def cost(D,sigma):
    if not sigma:
        return (1.,1.) if D else (0.,0.)
    a = sqrt(2.5*D)/sigma
    return erf(a),erf(a/3)


prop = []
for dim in (1,2,8):
    for kind in ("equal","opposite","complex","omitted","calibration_bypass"):
        if kind=="omitted" and dim==1:
            continue
        for amp in (1.e-6,.0001,.01,.1):
            v = np.zeros((10,dim),complex)
            v[:,0] = .5
            if kind=="complex":
                v += amp*(rng.normal(size=v.shape)+1j*rng.normal(size=v.shape))/sqrt(2*dim)
            if kind in ("opposite","calibration_bypass","omitted"):
                v[:2,-1] += np.array([-amp,amp])
            D,ds = dark(v)
            if kind=="omitted":
                measured = dark(v[:,:-1])[0]
            elif kind=="calibration_bypass":
                measured = dark(np.ones_like(v)*.5)[0]
            else:
                measured = D
            cap1,cap2 = cost(measured,.05)
            pairs = [erf(sqrt(r/8)/.05) for r in ds]
            if kind not in ("calibration_bypass","omitted"):
                assert max(pairs)<=cap1+1e-10 and np.mean(pairs)<=cap2+1e-10
            prop.append(dict(modes=dim,case=kind,amplitude=amp,D=D,measured=measured,
                             max_pair_TV=max(pairs),range_cap=cap1,mean_pair_TV=np.mean(pairs),
                             pair_cap=cap2,alarm=-np.expm1(-.8*measured)))
save(name+'-monitor',prop)


def optical(sigma,m):
    nu = 2*sigma*sigma
    h,e = .9999/(1+nu)**m, .75/(1+nu)
    z = [h**j*(.5+.5*(1-j*e/3)**2) for j in range(4)]
    return np.array([comb(3,k)*sum((-1)**i*comb(k,i)*z[3-k+i] for i in range(k+1))
                     for k in range(4)])


def quadrature(sigma,m,order):
    # Vacuum likelihood of a displaced number state. All other modes begin empty.
    u,w = roots_laguerre(order)
    x = 2*sigma**2*u
    no = np.array([w@(np.exp(-x)*p) for p in [np.ones(order),x,x*x/2]])
    no *= .9999*no[0]**(m-1)
    out = np.zeros(4)
    for n in (0,2):
        for route in product(range(4),repeat=n):
            # Each photon is lost or arrives at one of three gates.
            row = [1.]
            for i in (1,2,3):
                s = no[route.count(i)]
                row = np.convolve(row,[s,1-s])
            out += .5*4**(-n)*row
    return out


def caps(q,s):
    if q>=1 or (not s and q>0):
        return 12/35,1.5
    A,B = cost(-np.log1p(-q)/.8,s)
    return 12*A/35,1.5*B


n_sig,n_mon = 2_000_000,20_000_000
sig_pad = sqrt(log(200)/(2*n_sig))
bias = .0003
alarm = 1e-8
rows = []
for s in (0,.025,.05,.1):
    for m in (1,2,8):
        p = optical(s,m)
        qerr = [np.max(abs(p-quadrature(s,m,o))) for o in (8,16,32)]
        assert max(qerr)<1.e-8
        rows.append(dict(sigma=s,modes=m,**{'p'+str(i):v for i,v in enumerate(p)},
                         score=p@points/21,err8=qerr[0],err16=qerr[1],err32=qerr[2]))
save(name+'-optics',rows)
forecast = optical(.05,1)@points/21
results = []
for k in range(41):
    high = beta.isf(.005,k+1,n_mon-k)
    assert abs(binom.cdf(k,n_mon,high)-.005)<1e-8
    A,B = caps(high,.05)
    threshold = min(A,B,1/7)+sig_pad+bias
    passed = -np.expm1(-2*n_sig*max(0.,forecast-bias-threshold)**2)
    prob = binom.cdf(k,n_mon,alarm)
    results.append(dict(alarms_at_most=k,alarm_upper=high,range_bound=A,pair_bound=B,
                        cutoff=threshold,signal_lower=passed,monitor_pass=prob,
                        joint_power_lower=passed*prob))
save(name+'-power',results)
kbest = max(results,key=lambda r:r['joint_power_lower'])
extra = []
for b in (0,1e-8,1e-7,2e-7,5e-7,1e-6,1e-5):
    x = sum(binom.pmf(r['alarms_at_most'],n_mon,b)*r['signal_lower'] for r in results)
    extra.append(dict(monitor_rate=b,mean_alarms=n_mon*b,overall_power_lower=x))
save(name+'-background',extra)
fig,(ax,bx) = figure(name,"Can a separate optical comparison constrain a hidden change of mind?",(10.3,4))
grid = np.linspace(0,1,351)
A,B = np.array([caps(v*1e-6,.05) for v in grid]).T
ax.plot(grid,A*1000,lw=2,color=blue,label="Range across groups")
ax.plot(grid,B*1000,lw=2,color=orange,label="Average across pairs")
ax.axhline(forecast*1000,color=green,ls='--',label="Optical forecast")
ax.set(xlabel="Monitor alarm upper limit per million",ylabel="Mean score × 1,000",title="Two ways to charge for a clue")
ax.legend(loc="lower right",fontsize=9)
x = np.arange(15)
bx.plot(x,[r["cutoff"]*1000 for r in results[:15]],color=blue,marker="o",label="Rejection cutoff")
bx.axhline((forecast-bias)*1000,ls="--",color=green,label="Conservative forecast")
bx.set(xlabel="Raw alarms in 20 million monitor trials",ylabel="Mean score × 1,000",
       title="A few false alarms matter")
bx.legend(loc="lower right",fontsize=9)
finish(fig,name)


# A private displacement released to the reader is subtractable.
# Exact recovery of a tiny group label requires no change to its histogram.
checks = []
for eps in (1e-4,1e-7):
    labels = np.arange(10)
    code = (labels[:,None]+labels[None,:])%10
    field = eps*code + 0j
    z = .05*(rng.normal(size=code.shape)+1j*rng.normal(size=code.shape))
    decoded = (np.rint(((field+z)-z).real/eps).astype(int)-labels[:,None])%10
    assert np.all(decoded==labels[None,:])
    D,ds = dark(field[0,:,None])
    for fraction in (1.,.01,1e-5):
        # Changes only on a small fraction of launches. Directly bound
        # the mean of the conditional distances, not distance of the means.
        q = fraction*(-np.expm1(-.8*D))
        A,B = caps(q,.05)
        required = np.array([erf(sqrt(r/8)/.05) for r in ds])*fraction
        assert required.max() <= A*35/12+1e-11
        assert required.mean() <= B/1.5+1e-11
        checks.append(dict(spacing=eps,fraction=fraction,alarm=q,range_score_bound=A,
                           pair_score_bound=B,private_TV_mean=required.mean(),
                           shared_noise_decode_rate=(decoded==labels[None,:]).mean(),
                           unconditional_histogram_distance=0))
save(name+'-leaks',checks)
