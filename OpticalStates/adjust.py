"""40C. Retune the measured pair under a common intrinsic blank cap."""
from math import sqrt,log,exp,e,pi
import numpy as np
from scipy.optimize import brentq
from scipy.stats import binom
from budgetline import Gate,const
from drive import direct,analytic
from common import save
from adjust_cert import enclose

settings=[("ideal",0),("exact",0),("gauss",1.),("gauss",.5),("annulus",16),("circle",0)]
caps=[10.**(-i) for i in (2,4,6,8,16,24,32)]


def trial(g,d,a,kind,z,ind=False):
    def output(t):
        v=g.eval(t,a)
        c=v["rho"],v["plus"],v["minus"],v["cost"]
        if ind:
            s=direct(kind,z,c,88,42,64,exact_grid=True)
        else:
            s=analytic(kind,z,c)
        return v,s
    if kind=="ideal":
        t=d*(1-1.e-7)
    else:
        def slack(y):
            return output(d*exp(y))[1]["dark"]/d-(1-1e-7)
        t=d*exp(brentq(slack,-1.,log(15.),xtol=1e-13))
    v,s=output(t)
    return v,s,t


def build(g):
    data=[]
    for d in caps:
        U=g.upper(d)
        up=g.upper(e*d)/e
        for a in [.5,.75]:
            for kind,z in settings:
                v,s,t=trial(g,d,a,kind,z)
                fixed=analytic(kind,z,tuple(g.eval(d,a)[k] for k in ("rho","plus","minus","cost")))
                assert s["dark"]<=d and s["joint"]<=U*(1+1e-10),(kind,d,s["dark"],s["joint"],U)
                if kind!="ideal":
                    assert s["joint"]<=up*(1+1e-10)
                data.append(dict(d=d,a=a,kind=kind,z=z,raw=t,L=v["L"],q=v["rho"],
                    dark=s["dark"],hit=s["hit"],joint=s["joint"],left=s["left"],
                    conditional=s["conditional"],line=s["line_energy"],frequency=v["cost"],
                    fixed=fixed["joint"],gain=s["joint"]/fixed["joint"],
                    upper=up,interval=U,fraction=s["joint"]/up if kind!="ideal" else "",
                    scaled=s["joint"]/(const*d*log(1/d)**8)))
    save("adjust-data",data)
    return data


def check(data):
    out=[]
    for step,n,stop in [(8.,6,104),(8.,6,160),(4.,30,160)]:
        g=Gate(step,n,stop,True)
        for row in data:
            if row["a"]!=.5 or row["kind"]!="annulus":
                continue
            d=row["d"]
            # Direct displacement Fourier grid as the inner solver.
            v,s,t=trial(g,d,.5,"annulus",16,ind=True)
            w=analytic("annulus",16,(v["rho"],v["plus"],v["minus"],v["cost"]))
            # tiny blank probabilities can be swamped by finite angle roundoff
            direct_error=abs(w["dark"]/s["dark"]-1)
            err=max(abs(v["rho"]/row["q"]-1),abs(s["joint"]/row["joint"]-1),
                    abs(s["hit"]/row["hit"]-1),abs(t/row["raw"]-1))
            up=abs(g.upper(e*d)/e/row["upper"]-1)
            out.append(dict(d=d,step=step,nodes=n,cut=stop,relative=err,
                upper_rel=up,blank_rel=direct_error,raw=t,q=v["rho"],joint=s["joint"]))
            if n==30:
                assert max(err,up,direct_error)<1e-8,(d,err,up,direct_error)
    save("adjust-grid",out)
    raw=[]
    for row in data:
        if row["a"]!=.5 or row["kind"]!="annulus":
            continue
        v=g.eval(row["raw"],.5)
        c=v["rho"],v["plus"],v["minus"],v["cost"]
        fp=direct("annulus",16,c,88,42,64)["dark"]
        eq=direct("annulus",16,c,88,42,64,exact_grid=True)["dark"]
        raw.append(dict(d=row["d"],complex_sum=fp,exact_grid=eq,ratio=fp/eq))
    save("adjust-angular",raw)


def curve(g):
    rows=[]
    for d in np.logspace(-2,-32,31):
        U=g.upper(d)
        row=dict(d=d,upper=g.upper(e*d)/e/U)
        for kind,z in [("gauss",1.),("exact",0),("annulus",16),("circle",0)]:
            v,s,t=trial(g,d,.5,kind,z)
            row[kind]=s["joint"]/U
        rows.append(row)
    save("adjust-curve",rows)


def test(bound):
    # Target for rejection of one push only, with the same blank cap.
    threshold=np.ceil(1000*(bound+.015))/1000
    m,n=2000000,100000
    bx=.001
    by=.000005
    x=threshold+bx
    y=.008-bx
    z=.0001-by
    a=.05/3
    low=int(binom.isf(a,n,x))+1
    high=int(binom.ppf(a,n,y))-1
    blank=int(binom.ppf(a,m,z))-1
    size=binom.sf(low-1,n,x)+binom.cdf(high,n,y)+binom.cdf(blank,m,z)
    # choose a numerical ideal 40A comparator farther below the dark cap.
    g=Gate()
    ideal=g.eval(.00006,.75)
    joint=ideal["p"]*(.001+.999*ideal["error"])
    miss=binom.cdf(low-1,n,ideal["p"]-bx)+binom.sf(high,n,joint+bx)+binom.sf(blank,m,.00006+by)
    save("adjust-test",[dict(n=n,m=m,threshold=threshold,bias=bx,blank_bias=by,
        min_hit=low,max_joint=high,max_blank=blank,size=size,alt=ideal["p"],joint=joint,miss=miss)])


if __name__=="__main__":
    g=Gate()
    data=build(g)
    print("primary bound and log multiplier",data[12]["upper"],g.turn(e*1.e-4,1.))
    check(data)
    curve(g)
    test(enclose())
