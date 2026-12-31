"""29G. Two equilibrium preparations, late reports and a two-sided moment bound."""
from math import log, exp, sinh, cosh, ceil
from scipy.special import roots_legendre
from scipy.stats import binom
from scipy.optimize import linprog
import numpy as np
from common import save

T = log(4.)
R = T/2
SEED = 291207
TOL = 1.e-9
N = 800000
D = .05


def finite(split):
    # Count each state once. No equilibrium probability as input.
    levels = np.repeat([0.,.5,1.5] if split else [0.,1.],
                       [1,2,32] if split else [1,16])
    labels = (levels>0).astype(int)
    return levels,labels,np.ones(len(labels))


def make(name):
    if name in ("sharp","split","late","drift"):
        return finite(name=="split")
    if name=="no_mean":
        return (np.array([0.,.5,1.5]),np.array([0,1,1]),np.array([3,8,64]))
    if name=="hidden":
        # A common density of states (positive real phase volumes).
        d = log(1.25)/(2*T)
        levels = np.array([d,.5-d,1.5-d])
        return levels,np.array([0,1,1]),np.array([.5,.25,.25])*np.exp(2*T*levels)
    if name=="spectator":
        e,n,w = finite(False)
        return np.r_[e,e+.5],np.tile(n,2),np.tile(w,2)
    raise ValueError(name)


def probabilities(e,w):
    cold = w*np.exp(-2*T*e)
    hot = w*np.exp(-T*e)
    return cold/cold.sum(),hot/hot.sum()


def equilibria():
    rows = []
    trials = []
    rng = np.random.default_rng(SEED)
    for name in ("sharp","split","no_mean","hidden","spectator","late","drift"):
        e,n,w = make(name)
        c,h = probabilities(e,w)
        c0 = c@(1-n)
        test = c*np.exp(T*e)
        assert max(abs(h-test/test.sum()))<TOL
        # A temperature-dependent clock mislabels one sixth of warm
        # empty states as occupied. The thermal weights are unchanged.
        hn = n+(1-n)*(1/6 if name=="drift" else 0.)
        h0 = h@(1-hn)
        odds = c0*(1-h0)/((1-c0)*h0)
        B = odds/4
        z = T*(e-n)
        pos = (n==1)
        cond = c[pos]/(1-c0)
        mean = cond@z[pos]
        actual = cond@np.exp(z[pos])
        if name not in ("drift","hidden","spectator"):
            assert abs(B-actual)<TOL
        if name in ("hidden","no_mean","sharp","late","spectator"):
            assert abs(B-1)<TOL
        if name in ("drift","split"):
            assert abs(B-1.25)<TOL
        if name=="hidden":
            assert abs(c@(e-n))<TOL
        wrong = cond@(abs(z[pos])>=R)
        rows.append(dict(model=name,cold_empty=c0,warm_empty=h0,score=B,mean_error=c@(e-n),
                         active_log_mean=mean,active_exp_mean=actual,
                         active_tail=wrong,late_report_tail=1. if name=="late" else wrong,
                         direction=odds/(1+odds)))
        if name in ("sharp","split","late","drift"):
            i,j = rng.choice(len(e),size=N,p=c),rng.choice(len(e),size=N,p=h)
            cold = n[i]
            warm = (rng.random(N)<hn[j]).astype(int)
            reading = e[i] if name!="late" else cold*rng.choice([.5,1.5],size=N)
            cells = np.bincount(2*cold+warm,minlength=4)
            discord = cells[1]+cells[2]
            freq = cells[1]/discord
            ideal = odds/(1+odds)
            se = np.sqrt(ideal*(1-ideal)/discord)
            assert abs(freq-ideal)<6*se
            trials.append(dict(model=name,pairs=N,n00=cells[0],n01=cells[1],n10=cells[2],
                               n11=cells[3],direction=freq,predicted=ideal,se=se,
                               active_late_tail=np.mean(abs(reading[cold>0]-1)>=.5)))
    save("thermal-data",rows)
    save("thermal-trials",trials)


def continuous():
    # Half cold mass in the vacuum, half uniform on [.5,1.5].
    rows = []
    for m in (2,4,8,16,32,64):
        u,w = roots_legendre(m)
        e = np.r_[0.,1+u/2]
        weight = np.r_[.5,w/4]*np.exp(2*T*e)
        c,h = probabilities(e,weight)
        B = c[0]*(1-h[0])/(1-c[0])/h[0]/4
        ideal = sinh(R)/R
        rows.append(dict(nodes=m,cold_empty=c[0],warm_empty=h[0],score=B,
                         truth=ideal,error=abs(B-ideal)))
    assert rows[-1]["error"]<TOL
    save("thermal-continuous",rows)


def sharp_lower(r,p):
    b = log(sinh(r)/r)
    if p<b/(r+b):
        return p*exp(-r)+(1-p)*exp(r*p/(1-p))
    return p*cosh(r)+(1-p)*exp(b)*(1-b)


def moment():
    rows = []
    for r in (.2,R,1.4,2.):
        b = log(sinh(r)/r)
        pivot = b/(r+b)
        for p in (0.,.02,.05,.10,pivot,.20,.5,.8,.95,1.):
            bound = sharp_lower(r,p)
            if p<pivot:
                x = np.array([-r,r*p/(1-p)])
                w = np.array([p,1-p])
            else:
                x = np.array([-r,b,r])
                u = (1-p)*b/r
                w = np.array([(p+u)/2,1-p,(p-u)/2])
            assert min(w)>-TOL and abs(x@w)<TOL and abs(np.exp(x)@w-bound)<TOL
            assert abs((abs(x)>=r)@w-p)<TOL
            # Independent LP uses only mean, mass, threshold and exp objective.
            for k in (12,48,192,768):
                j = np.arange(-2*k,2*k+1)
                grid = r*j/k
                out = linprog(np.exp(grid),A_eq=np.stack([np.ones_like(grid),grid]),
                              b_eq=[1.,0.],A_ub=-(np.abs(j)>=k).astype(float)[None,:],
                              b_ub=[-p],method="highs",
                              options={"dual_feasibility_tolerance":1.e-10,
                                       "primal_feasibility_tolerance":1.e-10})
                assert out.success and out.fun>=bound-TOL
                # Linear interpolation inside the gap preserves the mean and mass.
                assert out.fun-bound<=exp(r)*(r/k)**2/8+TOL
                rows.append(dict(radius=r,fraction=p,mesh=k,bound=bound,
                                 grid_min=out.fun,excess=out.fun-bound,pivot=pivot))
    print("Largest fine grid gap",max(row["excess"] for row in rows if row["mesh"]==768))
    save("thermal-moment",rows)


def kl(x,y):
    return x*log(x/y)+(1-x)*log((1-x)/(1-y))


def count_test(label,null,alt,alpha):
    # Exact tail conditional on number M of discordant pairs.
    # First choose M sufficient by a Chernoff bound for a midpoint decision.
    up = alt>null
    mid = (null+alt)/2
    minimum = ceil(max(log(1/alpha)/kl(mid,null),log(1/.02)/kl(mid,alt)))
    pairs = ceil(minimum/.45)
    while binom.cdf(minimum-1,pairs,.45)>.02:
        pairs += 1
    # At each M the exact gate is at least as powerful as the midpoint decision.
    if up:
        k = int(binom.isf(alpha,minimum,null))+1
        size = binom.sf(k-1,minimum,null)
        power = binom.sf(k-1,minimum,alt)
    else:
        k = int(binom.ppf(alpha,minimum,null))-1
        size = binom.cdf(k,minimum,null)
        power = binom.cdf(k,minimum,alt)
    assert size<=alpha and power>=.98
    return dict(test=label,unsafe=null,planned=alt,alpha=alpha,pairs=pairs,min_discord=minimum,
                direction="upper" if up else "lower",cut_at_min=k,size_at_min=size,
                power_at_min=power,shortfall=binom.cdf(minimum-1,pairs,.45))


def design():
    b = log(sinh(R)/R)
    threshold = sharp_lower(R,.50)-D*exp(b)
    unsafe = 4*threshold/(1+4*threshold)
    rows = [count_test("challenge_sharp",.8+.002,5/6-.002,.005),
            count_test("exclude_half",unsafe-.002,.8+.002,.0025)]
    print(rows)
    save("thermal-cost",rows)
    # Use two independent cold preparations per pair, bounded heat and a bit.
    size = ceil((3*T-D)**2*log(1/.0025)/(2*(.2*D)**2))
    save("thermal-mean",[dict(lower_log_mean=-D,threshold=threshold,pairs=size,
                             pass_above=.25*D,bias=.05*D,wrong_limit=.0025)])
    print("Cold pairs",size,"score floor",threshold)


if __name__=="__main__":
    equilibria()
    continuous()
    moment()
    design()
