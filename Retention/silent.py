"""31U. Check the half restart, exchange, threshold controls and finite comparisons."""
from fractions import Fraction as R
import numpy as np
from scipy.optimize import linprog
from scipy.stats import binom
from common import save


def F(x,law):
    x = np.clip(np.array(x,dtype=float),0,1)
    if law=="weight":
        return x
    if law=="smooth":
        return x*x*(3-2*x)
    # Uniform conditional choice of the half interval, then a quadratic local CDF.
    k = np.floor(-np.log2(np.maximum(1-x,1e-100)))
    t = 1-np.exp2(k)*(1-x)
    return 1-np.exp2(-k)*(1-2*t*t)


def laws():
    x = np.linspace(0.,1.,1001)
    rows = []
    for name in ("weight","smooth","half"):
        vals = F(x,name)
        swap = vals+F(1-x,name)-1
        quiet = F((1+x)/2,name)-.5-.5*vals
        assert min(np.diff(vals))>=-1e-9
        if name!="half":
            assert max(abs(swap))<1e-9
        if name!="smooth":
            assert max(abs(quiet))<1e-9
        for j in range(0,len(x),5):
            rows.append(dict(law=name,x=x[j],early=vals[j],swap=swap[j],quiet=quiet[j]))
    save("silent-curves",rows)


def points(x):
    seen = []
    while x not in seen:
        seen.append(x)
        x = abs(2*x-1)
    return seen,seen.index(x)


def solve(X,allowed,mode="both",error=0.):
    # No fitted curve. Only bounds, monotonicity, specified equalities and tolerances.
    domain = sorted(set(allowed)|{X,R(0),R(1)})
    basis = dict(zip(domain,np.eye(len(domain))))
    A = [basis[a]-basis[b] for a,b in zip(domain,domain[1:])]
    b = [0.]*len(A)
    def eq(row,rhs,eps):
        A.extend((row,-row))
        b.extend((rhs+eps,-rhs+eps))
    eq(basis[R(0)],0.,0.)
    eq(basis[R(1)],1.,0.)
    eq(basis[R(1,2)],.5,0.)
    for x in allowed:
        if mode!="quiet" and 1-x in allowed:
            eq(basis[x]+basis[1-x],1.,error)
        if mode!="swap" and (1+x)/2 in allowed:
            eq(basis[(1+x)/2]-.5*basis[x],.5,error)
    out = []
    for sign in (1,-1):
        result = linprog(sign*basis[X],A_ub=A,b_ub=b,bounds=(0,1),method="highs")
        assert result.success
        out.append(sign*result.fun)
    return out


def finite():
    rows = []
    for x in (R(1,3),R(7,10),R(1,4),R(61,100)):
        path,start = points(x)
        grid = set(path+[1-y for y in path]+[R(0),R(1,2),R(1)])
        for tag,measured in [("cycle",grid)]+[(str(n),set(R(j,n) for j in range(n+1)))
                                              for n in (4,8,16,32,64)]:
            for mode,eps in (("both",0.),("quiet",0.),("swap",0.),("both",.002)):
                if tag!="cycle" and (mode!="both" or eps):
                    continue
                lo,hi = solve(x,measured,mode,eps)
                if tag=="cycle" and mode=="both":
                    assert max(abs(lo-float(x)),abs(hi-float(x)))<4*eps+1e-9
                rows.append(dict(target=float(x),tests=tag,size=len(measured),cycle_start=start,
                                 steps=len(path),mode=mode,tolerance=eps,low=lo,high=hi))
    save("silent-grid",rows)


def fields():
    # Disjoint rectangular blocks on a 1 s reference window. The phase varies inside each.
    rows = []
    for label,width in (("ordinary",[.2,.25,.15]),("short",[.002,.23,.09]),
                        ("changed_tail",[.2,.07,.15])):
        weights = np.array([1/3,.5,1/6])
        # Quartic future-weighting control for a fixed first pulse.
        q4 = weights**2/width
        exact = q4/q4.sum()
        for n in (500,2000,8000):
            t = (np.arange(n)+.5)/n
            psi = np.zeros(n,complex)
            masks = []
            for j,(a,l,w) in enumerate(zip([0.,.35,.75],width,weights)):
                mask = (t>=a)&(t<a+l)
                masks.append(mask)
                psi[mask] = np.sqrt(w/l)*np.exp(1j*(3*j+t[mask]**2*(23+j)))
            gap = np.logical_not(np.logical_or.reduce(masks))
            amp = abs(psi)**2
            assert np.max(amp[gap])==0.
            vals = np.array([amp[j].sum()/n for j in masks])
            quartic = np.array([(amp[j]**2).sum() for j in masks])
            quartic /= quartic.sum()
            assert max(abs(vals-weights))<1e-9 and max(abs(quartic-exact))<1e-9
            rows.append(dict(case=label,n=n,first=vals[0],second=vals[1],third=vals[2],
                             fourth_power_first=quartic[0],gap=amp[gap].sum(),
                             quadrature_error=np.max(abs(vals-weights))))
    save("silent-fields",rows)

def samples():
    rows,examples = [],[]
    orders = dict(AHY=np.array([1/3,.5,1/6]),HYA=np.array([.5,1/6,1/3]))
    for name in ("weight","smooth","half"):
        for device,eta in (("ideal",np.ones(3)),("common",np.full(3,.9)),
                           ("bad_middle",np.array([.9,.6,.9]))):
            probs = {key:np.diff(F(np.r_[0,np.cumsum(w)],name))*eta
                     for key,w in orders.items()}
            a,h = probs.values()
            examples.append(dict(law=name,detector=device,early_A=a[0],early_H=h[0],
                                 middle_Y=h[1],swap_total=a[0]+h[0]+h[1],
                                 naive_after_miss=h[1]/(1-h[0]),contrast=a[0]-2*h[1],
                                 miss_AHY=1-sum(a),miss_HYA=1-sum(h)))
    save("silent-data",examples)
    for seed,n in ((3121001,8192),(3121002,65536)):
        rng = np.random.default_rng(seed)
        for name in ("weight","smooth","half"):
            trial = {}
            for key,w in orders.items():
                if name=="weight":
                    t = rng.random(n)
                elif name=="smooth":
                    t = rng.beta(2.,2.,n)
                else:
                    k = rng.geometric(.5,n)-1
                    t = 1-np.exp2(-k)*(1-.5*np.sqrt(rng.random(n)))
                j = np.searchsorted(np.cumsum(w),t)
                j[rng.random(n)>.90] = 3
                count = np.bincount(j,minlength=4)
                ideal = np.diff(F(np.r_[0,np.cumsum(w)],name))
                # Compare hitting times directly with exact event probabilities.
                truth = np.r_[.90*ideal,.10]
                lo,hi = binom.interval(1-.01/48,n,truth)
                assert sum(count)==n and np.all((lo<=count)&(count<=hi))
                trial[key] = count
                for m,(num,p,l,h) in enumerate(zip(count,truth,lo,hi)):
                    rows.append(dict(seed=seed,n=n,law=name,order=key,
                                     block=(key+"-")[m],slot=m+1,count=num,prob=p,
                                     rate=num/n,low=int(l),high=int(h)))
            score = (trial["AHY"][0]-2*trial["HYA"][1])/n
            for row in rows[-8:]:
                row.update(contrast=score,reject=int(abs(score)>.04) if n==65536 else "")
    save("silent-test",rows)
    n = 65536
    size = 2*np.exp(-2*n*.03**2/5)
    miss = np.exp(-2*n*(.2-.01-.04)**2/5)
    assert size<.01 and miss<.05
    save("silent-design",[dict(n=n,size=size,log_miss=-2*n*.15**2/5,miss=miss,
                              effect=-.20,bias=.01,cut=.04)])


if __name__=="__main__":
    laws()
    finite()
    fields()
    samples()
