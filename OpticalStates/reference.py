"""39G. Bound a common arbitrary binary effect with vacuum and a laser."""
from math import ceil, exp, factorial, log, sqrt
import numpy as np
from scipy.optimize import linprog, minimize_scalar
from scipy.stats import poisson
from common import read, save


def p(n, u):
    return exp(-u)*u**n/factorial(n)


def loose(t, v, high):
    assert high in (2, 3)
    arms = [(0., 0., "none"), (1/np.e-t*p(1,v), 1., "one")]
    if high == 3:
        arms.extend([(2*exp(-2)-t*p(2,v), 2., "two"),
                     ((1+sqrt(2))*exp(-sqrt(2))-t*(p(1,v)+p(2,v)), sqrt(2), "both")])
    return max(arms)


def linear_program(u, t, v, high):
    # Relaxation to n=0,...,24 and an overflow bin with a common response.
    # Include monitor cost with the full upper tail.
    nu = np.arange(25)
    weights = poisson.pmf(nu, u)-t*poisson.pmf(nu, v)
    weights[0] -= 1
    weights = np.r_[weights, poisson.sf(24,u)-t*poisson.sf(24,v)]
    opt = linprog(-weights, bounds=(0,1), method="highs",
                  options=dict(dual_feasibility_tolerance=1e-10))
    assert opt.success
    return -opt.fun-poisson.sf(high-1,u)


def grid(x, t, v, high):
    # Positive likelihood ratios form a prefix or suffix among n>=1.
    # Enumerate prefix and suffix filters up to 30 and subtract all bright flags.
    n = np.arange(1,31).reshape((-1,)+(1,)*np.ndim(x))
    pm = poisson.pmf(n,x)-t*poisson.pmf(n,v)
    best = np.maximum(np.cumsum(pm,axis=0).max(axis=0),np.cumsum(pm[::-1],axis=0).max(axis=0))
    return np.maximum(0,best)-poisson.sf(high-1,x)


def ceiling(t,v,k):
    if k == 2:
        assert (t,v)==(1,1)
        return 0.,0.,"none"
    b,u,subset = loose(t,v,k)
    if v == 1.5:  # use conservative upper bound for this diagnostic only
        return b,sqrt(3)-1,"prefix1_candidate"
    assert (t,v) in ((0,1),(.8,1),(.8,.5),(1,1))
    return b-t*float(poisson.sf(2,v)),u,"from2" if subset=="two" else "from1"


def design(t, v, high, h, g, label):
    bound, u, subset = ceiling(t,v,high)
    ref = sum(p(n,v)*r for n,r in enumerate(h))
    tail = float(poisson.sf(len(h)-1,v))
    floor = h[1]-h[0]-t*(ref+tail)
    cut = (floor+bound)/2
    margin = (floor-bound)/2-.005
    weight = 3+t*t
    N = ceil(weight*log(200)/(2*margin**2)) if margin>0 else None
    risk = 2*exp(-2*N*margin**2/weight) if N else None
    lp = linear_program(u,t,v,high)
    assert abs(lp-grid(u,t,v,high))<1e-9
    assert lp<=bound+1e-9 and (v==1.5 or abs(lp-bound)<1e-9)
    return dict(case=label,t=t,v=v,high=high,g=g,loose=loose(t,v,high)[0],ceiling=bound,mean=u,subset=subset,
                lp=lp,ref=ref,tail=tail,floor=floor,cut=cut,margin=margin,N=N,total=4*N if N else None,risk=risk)


def main():
    responses = {}
    for row in read("poisson-data"):
        h = responses.setdefault(float(row["g"]),[])
        assert int(row["n"]) == len(h)
        h.append(float(row["hit"]))
    g = 1/128
    h = responses[g]
    variants = [(.8,1,3,g,"primary"), (0,1,3,g,"no_laser"), (1,1,3,g,"full_laser"),
                (.8,.5,3,g,"dim"), (.8,1.5,3,g,"bright"), (1,1,2,g,"two_flag"),
                (.8,1,3,1/32,"strong"), (.8,1,3,1/64,"middle")]
    rows = [design(t,v,k,responses[a],a,label) for t,v,k,a,label in variants]
    save("reference-data",rows)
    # Independent direct optimization on binary filters and numerical mesh.
    checks = []
    for row in rows[:6]:
        t,v,k = (row[key] for key in ("t","v","high"))
        for n in [64,256,1024,4096]:
            x = np.linspace(0,4,n+1)
            values = grid(x,t,v,k)
            j = np.argmax(values)
            res = minimize_scalar(lambda y:-grid(y,t,v,k),bounds=(x[max(j-1,0)],x[min(n,j+1)]),
                                  method="bounded",options=dict(xatol=1e-12))
            assert abs(res.fun+row["lp"])<1e-9
            checks.append(dict(case=row["case"],steps=n,peak=x[j],value=values[j],
                               gap=row["lp"]-values[j],local=res.x,refined=-res.fun))
    save("reference-grid",checks)
    # Counterexamples: a vacuum projector and a phase-sensitive binary projector.
    # Also remove the common-effect assumption or the high monitor.
    b = rows[0]["ceiling"]
    controls = []
    for name,signal,monitor,ref,vac in [
        ("vacuum_omitted",1.,0.,p(0,1),0.), ("vacuum_included",1.,0.,p(0,1),1.),
        ("opposite_phases",.5*(sqrt(p(1,1))+sqrt(p(2,1)))**2,poisson.sf(2,1),
         .5*(sqrt(p(1,1))-sqrt(p(2,1)))**2,0.),
        ("scrambled",.5*(p(1,1)+p(2,1)),poisson.sf(2,1),.5*(p(1,1)+p(2,1)),0.),
        ("context_leak",1.,0.,0.,0.),("no_monitor",poisson.sf(2,10),0.,poisson.sf(2,1),0.),
        ("monitor_included",poisson.sf(2,10),poisson.sf(2,10),poisson.sf(2,1),0.)]:
        score = signal-monitor-.8*ref-vac
        controls.append(dict(case=name,signal=signal,monitor=monitor,ref=ref,vac_term=vac,
                             score=score,ceiling=b,over=score-b))
    assert [c["over"]>0 for c in controls]==[True,False,True,False,True,True,False]
    save("reference-control",controls)
    plot = []
    for x in np.linspace(0,3,301):
        one,two = p(1,x)-.8*p(1,1),p(2,x)-.8*p(2,1)
        plot.append(dict(u=x,one=one,two=two,both=one+two,
                         loose=max(0,one)+max(0,two),score=float(grid(x,.8,1,3))))
    save("reference-profile",plot)
    margin = (1-exp(-1))/2-.005
    print("direct count N",ceil(log(200)/(2*margin**2)))


if __name__ == "__main__":
    main()
