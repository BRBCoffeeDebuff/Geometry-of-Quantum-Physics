"""90F. Phase coverage, bin-by-bin optical propagation and discontinuous counters."""
from itertools import combinations
from math import pi,sin,cos,sqrt,log
from scipy.stats import binom
from common import np, figure, save, finish, blue, green, orange, gray

name = "pulsearcs"
rng = np.random.default_rng(90006)
tol = 1e-9
cases, checks, controls, filters, budgets, records = [],[],[],[],[],[]


def width(m,k):
    # Independent covering search. Centres halfway between grid phases allowed.
    gap = np.abs(np.arange(2*m)[:,None]-2*np.arange(m))
    distances = np.minimum(gap,2*m-gap)
    return min(distances[list(J)].min(axis=0).max()
               for J in combinations(range(2*m),k))*pi/(2*m)


def powers(A,B,ang):
    z = np.exp(1j*ang[:,None])*B
    return np.stack((abs(A+z)**2,abs(A-z)**2),axis=-1)/2


def beams(imbalance,phi):
    A = np.sqrt(1+imbalance)
    B = np.exp(1j*phi)*np.sqrt(1-imbalance)
    return A,B,np.column_stack([abs(A)**2,abs(B)**2])


def margin(full,direct):
    return (full-direct).min(axis=(1,2)).max()


for m,K in [(2,1),(3,1),(4,1),(4,2),(5,2),(7,2),(7,3),(9,2),(11,3),(13,3),
            (4,4),(17,3)]:
    angles = np.arange(m)*pi/m
    R0 = ((m-1)//K)*pi/(2*m)
    estimate = width(m,K)
    assert abs(estimate-R0)<tol
    groups = np.array_split(angles,K)
    for h in (0.,.02,.025,.10,.25,1.):
        R = max(0.,R0-h)
        cap = .5*sin(R)**2
        c = cos(R)
        # Counterexample at any t above cap. All phase angles are assigned
        # an individual bin near their group's centre.
        phases = -np.concatenate([np.clip(G,G.mean()-h,G.mean()+h) for G in groups])
        u = (1-c*c)/(1+c*c)
        A,B,entries = beams(np.full(m,-u),phases)
        F = powers(A,B,angles)
        excess = margin(F,cap*entries)
        above = cap+.0001
        threshold = (cap+.00005)*(1+u)
        any_double = (F[:,:,1]>=threshold).all(axis=1).any()
        assert abs(excess)<tol and not any_double and min(above*entries[:,1])>threshold
        cases.append(dict(m=m,K=K,h=h,cover=estimate,clearance=R,t=cap,
                          witness_margin=excess,above_full=int(any_double),above_dim=1))
        worst = 3.
        for _ in range(80):
            z = rng.uniform(-1,1,24)
            z[:2] = [-1,1]
            centre = rng.uniform(-pi,pi,K)
            phi = rng.choice(centre,len(z))+rng.uniform(-h,h,len(z))+pi*rng.integers(2,size=len(z))
            A,B,entries = beams(z,phi)
            A[2] = B[2] = 0.
            entries[2] = 0.
            F = powers(A,B,angles)
            worst = min(worst,margin(F,cap*entries))
        assert worst>-tol
        checks.append(dict(m=m,K=K,h=h,pulses=80,bins=24,minimum=worst))

# Unwanted light can hit a threshold with arbitrarily little energy.
for e in (1.,.1,.01,.001,.0001,.00001,.000001,0.):
    G = np.diag([1.,e])
    A = G@np.ones(2)
    B = G@np.exp(1j*pi*np.array([7,3])/8)
    F = powers(A,B,np.arange(4)*pi/4)
    U = .4*np.column_stack([abs(A)**2,abs(B)**2])
    h = .25*np.array([1.,max(e**2,1e-20)])[:,None]
    d = int((U>=h).all())
    a = int((F>=h).all(axis=(1,2)).sum())
    assert (a,d)==(0,int(e>0))
    overlap = abs(np.vdot(A,B))**2/np.vdot(A,A)/np.vdot(B,B).real
    filters.append(dict(secondary_amplitude=e,unwanted_fraction=e*e/(1+e*e),
        overlap=overlap,weak_threshold=h[1,0],sum_full=a,dim=d))

for m,K,h,t,n in [(4,1,.025,.40,2000),(7,2,.02,.15,30000)]:
    R = ((m-1)//K)*pi/(2*m)-h-.01
    safety = 1-t-.01-np.hypot(t,np.cos(R))
    assert safety>0
    # Check sign flips, phase spread, setting errors, and unequal inputs.
    worst = 3.
    for _ in range(500):
        phi = rng.choice(rng.uniform(-pi,pi,K),24)+rng.uniform(-h,h,24)+pi*rng.integers(2,size=24)
        z = rng.uniform(-1.,1.,24)
        A,B,entries = beams(z,phi)
        F = powers(A,B,np.arange(m)*pi/m+rng.uniform(-.01,.01,m))
        worst = min(worst,margin(F-.005,t*entries+.005))
    assert worst>=safety-tol
    controls.append(dict(m=m,K=K,h=h,t=t,margin=safety,measured_minimum=worst))
    b = .0001
    eff = .70*t
    D = (1-(1-b)*(1-eff))**2
    for mismatch in (0.,.01):
        C = b*(1-(1-b)*.3**2)+mismatch/2*(1-b)*.7**2
        p,q = D/(m+1),m*C/(m+1)
        k = np.arange(n+1)
        hi = np.floor((k*log(1.5)-n*log(1+.00005/2)-log(200))/log(2))
        power = binom.pmf(k,n,p)@binom.cdf(hi,n-k,q/(1-p))
        budgets.append(dict(m=m,K=K,t=t,n=n,mismatch=mismatch,direct=D,
                        full=C,mean_score=p-q,fixed_end=power))
        for label,P0,P2 in [("direct",(1-b)**2*(1-eff)**2,D),
                            ("each full",(1-b)**2*.3**2,C)]:
            records.append(dict(m=m,setting=label,mismatch=mismatch,zero=P0,
                            only_A=(1-P0-P2)/2,only_B=(1-P0-P2)/2,both=P2))

for tag,rows in (("data",cases),("trials",checks),("filters",filters),
                 ("margin",controls),("records",records),("power",budgets)):
    save(name+"-"+tag,rows)

fig,(a,bx) = figure(name,"What a weak part of the pulse can hide",(10.5,3.7))
m = np.arange(2,25)
for K,color in [(1,blue),(2,green),(3,orange)]:
    a.plot(m,.5*np.sin(((m-1)//K)*pi/(2*m))**2,"o-",color=color,
           label=str(K)+(" phase" if K==1 else " phases"),ms=3)
a.set(xlabel="Number of balanced settings",ylabel="Largest safe direct transmission",
      title="Exactly K relative phases across time",ylim=(-.02,.53))
a.legend(fontsize=8,loc="center right")
x = np.arange(8)
bx.bar(x-.19,[r["overlap"] for r in filters],.38,label="Squared pulse overlap",color=blue)
bx.bar(x+.19,[r["dim"]-r["sum_full"] for r in filters],.38,label="False excess",color=orange)
bx.set(title="Separate thresholds see the faint bin",xticks=x,xticklabels=["1",".1",".01","10⁻³","10⁻⁴","10⁻⁵","10⁻⁶","0"],
       xlabel="Second amplitude transmission",ylabel="Fraction",ylim=(0,1.23))
bx.legend(fontsize=8,loc="upper center",ncol=2)
finish(fig,name)
