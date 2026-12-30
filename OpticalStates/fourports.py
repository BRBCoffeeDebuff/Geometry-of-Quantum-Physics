"""45F. Joint feasibility from output groups. No independent detector premise in LP."""
import numpy as np
from itertools import product
from math import exp
from scipy.optimize import linprog
from common import save


def family(tag,t):
    if tag=="one":
        return .8*t
    if tag=="two":
        return 1-(1-.8*t)**2
    if tag=="threshold":
        return 1-np.exp(-1.4*t)
    return t-max(0.,2*np.sqrt(t)-1)**3/3


def check(d,t,tag,groups):
    # Minimize uniform error on subset unions over all 2**d binary records.
    H=np.array(list(product((0,1),repeat=d)))
    if groups=="siblings":
        assert d==4
        masks=[v for v in H if sum(v) in (1,d) or list(v) in ([1,1,0,0],[0,0,1,1])]
    else:
        masks=H[1:]
    U=(np.array(masks)@H.T>0).astype(float)
    y=np.array([family(tag,t*sum(v)/d) for v in masks])
    m=len(H)
    constraints=np.vstack((np.c_[U,-np.ones(len(y))],np.c_[-U,-np.ones(len(y))]))
    fit=linprog(np.r_[np.zeros(m),1],A_ub=constraints,b_ub=np.r_[y,-y],
                A_eq=np.r_[np.ones(m),0][None,:],b_eq=[1],method="highs")
    assert fit.success
    return fit.fun


def feasible():
    table=[]
    for d,group in ((2,"all"),(3,"all"),(4,"all"),(4,"siblings")):
        for tag in ("one","two","threshold","deficit"):
            for i in range(1,25):
                t=i/24
                slack=check(d,t,tag,group)
                if tag!="deficit" or d==2 or group=="siblings":
                    assert slack<1e-8
                if tag=="deficit" and i==24 and group=="all" and d>2:
                    assert slack>.001
                table.append(dict(ports=d,groups=group,case=tag,t=t,min_error=slack))
    save("fourports-lp",table)
    table=[]
    for tag in ("one","two","threshold","deficit"):
        for n in range(6):
            t=.5**n
            p=family(tag,t)
            a=family(tag,t/2)
            b=family(tag,t/4)
            table.append(dict(case=tag,t=t,p=p,singles=a,joint=2*a-p,
                              fine=2*b-a,violation=2*a-p-4*(2*b-a),
                              expected_arms=2*a))
    save("fourports-chain",table)


def binary(n=4):
    # Loss into bin zero, then free propagation into distinct output modes.
    rng=np.arange(n+1)
    cases={"one":[0,1,0],"two":[0,0,1],"mixed":[0,.9,.1],"dim":[.5,.5,0]}
    rows=[]
    stats=[]
    H=np.array(list(product((0,1),repeat=n)))
    for case,pr in cases.items():
        for d in (0.,.002):
            for t in (1.,.5,.25,.125):
                q=np.r_[1-.8*t,np.repeat(.8*t/n,n)]
                probs={tuple(h):0. for h in H}
                for k,v in enumerate(pr):
                    if v==0:
                        continue
                    for paths in product(rng,repeat=k):
                        hits=np.array([int(j in paths) for j in rng[1:]])
                        weight=v*np.prod([q[j] for j in paths])
                        for dark in H:
                            r=d**sum(dark)*(1-d)**(n-sum(dark))
                            probs[tuple(np.maximum(hits,dark))]+=weight*r
                assert abs(sum(probs.values())-1)<1e-8
                p=np.array([probs[tuple(h)] for h in H])
                for count in range(n+1):
                    union=(H[:,:count].sum(axis=1)>0)@p
                    target=1-(1-d)**count*sum(v*(1-.8*t*count/n)**k for k,v in enumerate(pr))
                    assert abs(union-target)<1e-8
                    rows.append(dict(case=case,dark=d,t=t,k=count,any=union,
                                     exactly=p[H.sum(axis=1)==count].sum()))
                stats.append(dict(case=case,dark=d,t=t,blank=p[0],single=p[H.sum(axis=1)==1].sum(),
                                  multi=p[H.sum(axis=1)>1].sum(),mean=(H.sum(axis=1)@p)))
    save("fourports-record",rows)
    save("fourports-count",stats)
    p,q=[next(r["multi"] for r in stats if r["case"]==s and r["dark"]==.002 and r["t"]==1)
         for s in ("one","mixed")]
    gap=(q-p)/2-.005
    assert gap>0
    save("fourports-test",[dict(n=n,one=p,mixed=q,cut=(p+q)/2,gap=gap,risk=exp(-2*n*gap**2))
                           for n in (5000,7000,8000,10000)])
    return stats


def curves():
    rows=[]
    for x in np.linspace(0,1,501):
        p=family("deficit",x)
        a=family("deficit",x/2)
        b=family("deficit",x/4)
        rows.append(dict(t=x,plain=x,deficit=p,coincidence=2*a-p,
                         bound=4*(2*b-a),two=2*family("two",x/2)-family("two",x)))
    save("fourports-data",rows)


if __name__=="__main__":
    feasible()
    binary()
    curves()
