"""Finite clocks on one certified energy sector. Other sectors are still scored."""
from math import sqrt, pi, log, exp
import numpy as np
from scipy.optimize import linprog
from common import save
from escape import branches
from advance import advance

K=100
N=16384
ETA=.49
SEED=3106001


def law(m):
    j=np.arange(1,m)
    p=np.sin(j*pi/m)
    return j,p/p.sum()


def direct(m,x):
    t,p=law(m)
    return np.cos(np.asarray(x)[...,None]*t)@p


def closed(m,x):
    # Stable near the first root in the principal interval 0 <= x <= pi.
    a=pi/m
    t=x-a
    top=-np.sin(a/2)**2*m*m*t*np.sinc(t*m/(2*pi))**2
    bottom=2*np.sin((x+a)/2)*np.sinc(t/(2*pi))
    return top/bottom


def design_grid():
    rows=[]
    checks=[]
    rng=np.random.default_rng(SEED+1)
    for k in (2,3,8,20,100,37,101):
        ticks,p=law(k)
        for resolution in (32,256):
            x=np.linspace(pi/k,pi,(k-1)*resolution+1)
            f=direct(k,x)
            err=np.max(abs(closed(k,x)-f))
            assert err<1e-9 and max(f)<1e-9
            rows.append(dict(K=k,points=len(x),latest=ticks[-1]/2,
                             floor=(1-max(f))/2,identity_error=err,mean_ticks=p@ticks))
        for v in [0.,1.,.99,.9863,.957,.5,3.,*rng.uniform(0.,1.,12)]:
            x=pi*(1-v)
            # Explicit two-state coherent evolution and independent mode weights.
            probability=p@advance(v,ticks/K)
            expected=(1-direct(k,x))/2
            assert abs(probability-expected)<1e-9
            checks.append(dict(K=k,value=v,matrix=probability,sum=expected,error=abs(probability-expected)))
    save("menu-data",rows)
    save("menu-direct",checks)


def optimization():
    # The grid includes every odd quadrature angle for n=K-1. It is a lower
    # bound for the worst cosine, not by itself a proof on a continuum.
    rows=[]
    found=[]
    for k in (2,3,8,20,37,100,101):
        for n in (max(k-2,0),k-1):
            for step in (4,24):
                x=np.linspace(pi/k,pi,(k-1)*step+1)
                j=np.arange(0,n+1)
                A=np.cos(x[:,None]*j)
                eq=np.r_[np.ones(n+1),0.]
                sol=linprog(np.r_[np.zeros(n+1),1.],A_ub=np.column_stack([A,-np.ones(len(x))]),
                            b_ub=np.zeros(len(x)),A_eq=[eq],b_eq=[1.],
                            bounds=[(0,None)]*(n+1)+[(None,None)],method="highs",
                            options={"dual_feasibility_tolerance":1e-9,"primal_feasibility_tolerance":1e-9})
                assert sol.success
                p=sol.x[:-1]
                dense=np.linspace(pi/k,pi,(k-1)*128+1)
                check=max(np.cos(dense[:,None]*j)@p)
                if k==100:
                    found.extend(dict(last=n,resolution=step,tick=a,weight=w) for a,w in enumerate(p))
                if n==k-1:
                    assert abs(sol.fun)<1e-6
                rows.append(dict(K=k,n=n,step=step,grid_optimum=sol.fun,check_max=check,
                                 grid_violation=check-sol.fun,
                                 residual=max(abs(p.sum()-1.),max(A@p)-sol.fun)))
    save("menu-opt",rows)
    save("menu-lp",found)


def spectra():
    # x in [pi/K,pi] is a deficit expressed as an angle on the half-cycle clock.
    x=np.linspace(pi/K,pi,39601)
    rows=[]
    for label,m,factor in (("one-tick-short",99,1.),("half",100,1.),("one-tick-extra",101,1.),
                           ("whole-period",100,2.),("other-spacing",51,100/51)):
        j,p=law(m)
        vals=(1-direct(m,x*factor))/2
        j0=np.argmin(vals)
        rows.append(dict(menu=label,times=len(j),max_cycles=max(j)*factor/2,
                         deficit=x[j0]/pi,minimum=vals[j0],at_one=(1-direct(m,pi*factor))/2))
    j,p=law(100)
    vals=np.sin(x[:,None]*j/2)**2
    for label,prob in (("uniform",np.ones(99)/99),("fixed",np.eye(99)[-1])):
        mu=vals@prob
        rows.append(dict(menu=label,times=np.count_nonzero(prob),max_cycles=49.5,
                         deficit=x[np.argmin(mu)]/pi,minimum=min(mu),at_one=mu[-1]))
    assert rows[0]["minimum"]<.5 and rows[3]["minimum"]<1e-10 and rows[4]["minimum"]>=.5-1e-9
    save("menu-options",rows)
    # Joint control bias. Move the phase toward the nearest return at each tick.
    ph=np.arccos(np.clip(1-2*vals,-1.,1.))
    worst=np.sin(np.maximum(ph-.010,0)/2)**2
    floor=np.min(worst@p)-.0025
    assert floor>=ETA
    b=.65
    v=np.sqrt([b,1-b])
    f=np.array([[.5,-.5],[-.5,.5]])
    wrong_score=(v@f@v)/ETA
    assert wrong_score<.095
    save("menu-controls",[dict(clock_floor=floor,guarantee=.5-.010/2-.0025,
          outside_ratio=3.,alias=p@advance(3.,j/K),bad_weight=b,
          off_diagonal_score=wrong_score,diagonal_score=(v@np.diag(np.diag(f))@v)/ETA)])
    # Record the exact programmed menu and visibility of both devices.
    save("menu-weights",[dict(tick=t,cycles=t/2,p=wt,wrong=advance(.985,t/K),
                              match=advance(1.,t/K)) for t,wt in zip(j,p)])


def model(tag):
    j,p=law(K)
    miss=success=alarm=0.
    for w,power,a,paid,out,eff,hidden,work in branches(tag):
        miss+=w*(eff[0]*eff[1]+(1-eff[0])*(1-eff[1]))
        for k in (0,1):
            mass=w*eff[k]*(1-eff[1-k])
            if power==1 and abs(paid[k]/a-1)<.01:
                success+=mass
            alarm+=mass*(p@advance(paid[k]/a,j/K))
    return dict(case=tag,not_single=miss,alarm=alarm,score=miss+alarm/ETA,
                single_input_near=success)


def design():
    rows=[model(t) for t in ("nominal","tiny","powered","halves","crossed","bright")]
    save("menu-model",rows)
    mu=rows[0]["score"]
    cut=.095
    limit=.13
    bias=.004
    # On nominal preparations every launch is in Q or vacuum.
    # Retained exact matches see phase-only error <=.01.
    # Empty marked pads may see both timing and weight error.
    drift=(rows[0]["single_input_near"]*.010**2/4+
           (1-rows[0]["not_single"]-rows[0]["single_input_near"])*.0075)/ETA
    size=exp(-2*N*((limit-cut-bias)*ETA)**2)
    miss=exp(-2*N*((cut-mu-bias-drift)*ETA)**2)
    assert size<.001 and miss<.05
    save("menu-test",[dict(n=N,limit=limit,cut=cut,bias=bias,drift=drift,nominal=mu,
                           size=size,miss=miss,sector=.62667914-.005-limit)])
    samples=[]
    j,p=law(K)
    rng=np.random.default_rng(SEED)
    for n in (N,8*N):
        for tag in ("nominal","tiny"):
            v=rng.random(n)<.95
            loc=rng.integers(0,2,n)
            A=rng.random(n)<np.where(v&(loc==0),.995,.001)
            B=rng.random(n)<np.where(v&(loc==1),.995,.001)
            branch=(v&(rng.random(n)<.99)&(loc==B))
            d=branch*(1. if tag=="nominal" else .985)
            ticks=rng.choice(j,p=p,size=n)
            alarm=rng.random(n)<advance(d,ticks/K)
            z=np.where(A==B,1.,alarm/ETA)
            radius=sqrt(log(8/.01)/(2*n))/ETA
            expected=model(tag)["score"]
            assert abs(z.mean()-expected)<radius
            samples.append(dict(case=tag,n=n,none=sum(~A&~B),A=sum(A&~B),B=sum(B&~A),both=sum(A&B),
                                single_alarm=sum(alarm&(A!=B)),expected=expected,
                                mean=z.mean(),radius=radius))
    save("menu-sample",samples)


if __name__=="__main__":
    design_grid()
    optimization()
    spectra()
    design()
