"""A flagged pad, an independently chosen input check and a possibly coherent meter."""
import csv
from itertools import product
from math import sqrt, log, exp, pi
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from scipy.special import ndtr
from scipy.stats import binom

ROOT = Path(__file__).resolve().parent
SEED = 3101001
N = 8192
CUT = 7373
INPUT = .62667914 - .005
OFFSET = .005
NULL = .870
SIGMA = .02
B = .01
PLAN = [
    # case, one probability, share on occupied site, read extra port, add control energy
    ("nominal", .95, .99, False, False),  # .99 is full retention probability here
    ("empty", .95, 0., False, False),
    ("split", .95, .5, False, False),      # half on each site
    ("partial", .95, .88, False, False),   # rest in hidden port
    ("wrong-pad", .95, 0., True, False),
    ("powered", .95, 0., False, True),
    ("held-source", .87, .99, False, False),
    ("held-fraction", .95, .93, False, False),
]


def save(tag, rows):
    with (ROOT / ("pad-"+tag+".csv")).open("w", newline="") as f:
        w = csv.DictWriter(f, rows[0].keys(), lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k:format(v,".13g") if isinstance(v,float) else v for k,v in row.items()})


def lower(r,b):
    return max(0., sqrt(r*(1-b))-sqrt((1-r)*b))**2


def predictions():
    rows = []
    for b in (0., .001, .01, .034, .1, .5, .87, 1.):
        coherent = lower(NULL,b)
        diagonal = max(0., (NULL-b)/(1-b)) if b < 1. else 0.
        assert -1e-10 <= coherent <= diagonal+1e-10
        rows.append(dict(false_bound=b,pass_floor=NULL,one=INPUT,coherent=coherent,
                         diagonal=diagonal,joint=max(0.,coherent+INPUT-1),
                         joint_diagonal=max(0.,diagonal+INPUT-1)))
    assert rows[2]["joint"]>.40
    save("bounds",rows)


def opt2(p,b):
    # Probability on good state = p. Optimize over the two diagonals of the effect.
    # Both PSD constraints limit |off-diagonal|. Phase alignment maximizes the mean.
    def maximize(f,lo,hi):
        if lo==hi:
            return f(lo)
        sol = minimize_scalar(lambda u:-f(u),bounds=(lo,hi),method="bounded",
                              options={"xatol":2e-14})
        assert sol.success
        return max(f(lo),f(hi),-sol.fun)

    def by_low(u):
        def val(v):
            z = min(sqrt(u*v),sqrt((1-u)*(1-v)))
            return (1-p)*u+p*v+2*sqrt(p*(1-p))*z
        return max(maximize(val,0.,1-u),maximize(val,1-u,1.))
    return maximize(by_low,0.,b)


def geometry():
    rows = []
    for b,p in product((0.,.01,.034,.25,.90,1.),(0.,.018,.23,.50,.80,.98,1.)):
        r = opt2(p,b)
        theory = 1. if p+b>=1 else (sqrt(p*(1-b))+sqrt((1-p)*b))**2
        assert abs(r-theory)<1e-6 and lower(min(r,1.),b)<=p+1e-6
        rows.append(dict(b=b,p=p,optimum=r,envelope=theory,error=abs(theory-r),
                         diagonal_ceiling=b+(1-b)*p))
    save("geometry",rows)
    # Direct arbitrary mixed states, nonprojective effects, arbitrary complex coherences.
    rng = np.random.default_rng(SEED+1)
    trials = []
    for d in (2,5,13):
        slack = 1.
        for _ in range(2000):
            def gaussian():
                return rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
            w = gaussian()[:,:rng.integers(1,d+1)]
            rho = w@w.conj().T / np.linalg.norm(w)**2
            U = np.linalg.qr(gaussian())[0]
            F = (U*rng.uniform(size=d))@U.conj().T
            j = int(rng.integers(1,d))
            b = np.linalg.eigvalsh(F[:j,:j])[-1]
            p = np.trace(rho[j:,j:]).real
            r = np.trace(F@rho).real
            slack = min(slack,p-lower(r,b))
        assert slack>=-1e-9
        trials.append(dict(dimension=d,states=2000,min_slack=slack))
    save("matrices",trials)
    # A meter that passes only a coherent sum of 100 individually low states.
    u = np.ones(100)/10
    F = np.outer(u,u)
    assert max(np.diag(F))<=.01+1e-12 and abs(u@F@u-1)<1e-12


def tail(x):
    return ndtr((x-.95)/SIGMA)


def integral(x):
    low = (.95-x)/SIGMA
    if low>12:
        return 0.
    return quad(lambda z:exp(-z*z/2)/sqrt(2*pi),max(-12.,low),12.,
                epsrel=1e-13,epsabs=1e-13)[0]


def allocations(tag,p,x,read_extra,powered):
    # Enumerate vacuum, location and retention branches in the energy basis.
    yield 1-p, np.zeros(2),np.zeros(2),np.zeros(2),0.,0.
    branch = [(1.,x)]
    if tag in ("nominal","held-source"):
        branch = [(x,1.),(1-x,0.)]
    for which, (weight,share) in product(np.eye(2),branch):
        pads = which*share
        if tag=="split":
            pads[:] = .5
        leak = 1-pads.sum()
        pads += which*int(powered)
        meter = pads+which*leak*int(read_extra)
        yield p/2*weight,which,pads,meter,leak,float(powered)


def exact(case):
    flags = np.zeros((2,2))
    met = np.zeros(2)
    good = rate = wrong = signal = leak = supply = 0.
    for prob,loc,pads,meter,other,work in allocations(*case):
        assert abs(loc.sum()+work-pads.sum()-other)<1e-10
        signal += prob*pads.sum()
        leak += prob*other
        supply += prob*work
        eff = np.where(loc,.995,.001)
        for i,j in product(range(2),repeat=2):
            f = np.array([i,j])
            m = prob*np.prod(np.where(f,eff,1-eff))
            flags[i,j] += m
            if i+j==1:
                high = (pads@f>=.90)
                h = tail(meter@f)
                assert abs(h-integral(meter@f))<1e-9
                met += m*h*f
                good += m*high
                wrong += m*h*(not high)
                rate += m*h
    assert abs(flags.sum()-1)<1e-10 and abs(met[0]-met[1])<1e-10
    assert abs(flags[0,1]-flags[1,0])<1e-10
    assert abs(signal+leak-supply-case[1])<1e-10
    if not case[3]:
        assert wrong<=B*(1-good)+1e-10 and good>=lower(rate,B)-1e-9
    return dict(case=case[0],none=flags[0,0],A=flags[1,0],B=flags[0,1],both=flags[1,1],
                paid=signal,hidden=leak,work=supply,good=good,pass_rate=rate,
                false_mass=wrong)


def sample(rng,case,n):
    tag,p,x,read_extra,power = case
    side = rng.integers(2,size=n)
    site = (side[:,None]==[0,1]) & (rng.random((n,1))<p)
    hit = rng.random((n,2))<np.where(site,.995,.001)
    if tag in ("nominal","held-source"):
        value = site*(rng.random((n,1))<x)
    elif tag=="split":
        value = site.any(axis=1,keepdims=True)*np.full((n,2),.5)
    elif read_extra or power:
        value = site
    else:
        value = site*x
    measured = value+SIGMA*rng.standard_normal((n,2))
    accepted = ((hit&(measured>=.95)).any(axis=1))&(hit.sum(axis=1)==1)
    counts = np.bincount(hit[:,0]+2*hit[:,1],minlength=4)
    return dict(none=counts[0]/n,A=counts[1]/n,B=counts[2]/n,both=counts[3]/n,
                pass_rate=accepted.mean())


def design(good):
    # Count unknowns and include the worst case in OFFSET. Exact one-sided tails.
    size = binom.sf(CUT-1,N,NULL+OFFSET)
    miss = binom.cdf(CUT-1,N,good-OFFSET)
    assert size<.0002 and miss<.05
    n,k = 65536,524
    size_cal = binom.cdf(k,n,B-.0003)
    miss_cal = binom.sf(k,n,tail(.90)+.0003)
    assert size_cal<.0001 and miss_cal<.001
    save("test",[
        dict(test="receiver",n=N,limit=NULL,adverse=OFFSET,forecast=good,
             cut=CUT,size=size,miss=miss),
        dict(test="calibration_per_side",n=n,limit=B,adverse=.0003,forecast=tail(.90),
             cut=k,size=size_cal,miss=miss_cal)])


def impostors():
    # Extra diagnostic following the fixed controls. Route the same energy
    # allocation to a real pad, an unobserved chamber or a switched battery.
    rows = []
    for mode in ("pad","chamber","battery"):
        paid = hidden = work = 0.
        law = {}
        for w,loc,pads,_,other,_ in allocations(*PLAN[0]):
            chamber = pads if mode=="chamber" else np.zeros(2)
            actual = pads-chamber
            extra = pads.sum() if mode=="battery" else 0.
            hidden_energy = other+chamber.sum()+extra
            assert abs(actual.sum()+hidden_energy-loc.sum()-extra)<1e-10
            # Conditional on this key, both the local flags and the meter
            # noise have exactly the same distributions in all three models.
            key = (*loc,*(actual+chamber))
            law[key] = law.get(key,0.)+w
            paid += w*actual.sum()
            hidden += w*hidden_energy
            work += w*extra
        if mode=="pad":
            reference = law
        assert law==reference
        rows.append(dict(model=mode,paid=paid,hidden=hidden,work=work,
                         equal_weight=sum(min(w,reference[k]) for k,w in law.items())))
    save("impostors",rows)


def runs():
    exact_rows = [exact(c) for c in PLAN]
    save("data",exact_rows)
    design(exact_rows[0]["pass_rate"])
    rng = np.random.default_rng(SEED)
    rows = []
    for n in (N,N*32):
        for case,truth in zip(PLAN,exact_rows):
            vals = sample(rng,case,n)
            err = max(abs(v-truth[k]) for k,v in vals.items())
            rad = sqrt(log(2*5*2*len(PLAN)/.01)/(2*n))
            assert err<rad
            rows.append(dict(case=case[0],n=n,**vals,max_error=err,radius=rad))
    save("sample",rows)


if __name__=="__main__":
    predictions()
    geometry()
    runs()
    impostors()
