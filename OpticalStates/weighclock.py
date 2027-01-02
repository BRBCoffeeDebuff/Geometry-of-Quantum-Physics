"""52C. An inverse phase problem with a possibly continuous reference."""
from math import sqrt,log,ceil,exp
import numpy as np
from scipy.linalg import block_diag
from scipy.optimize import brentq,minimize
from common import save


def limit(w,d):
    a=w*d/(1+w)
    def q(z):
        return (a/2)*(1-z/sqrt(1+z*z))+(1-a)*(1-z/sqrt(.5+z*z))
    z=brentq(lambda z:q(z)-.5,0,1)
    l1=(sqrt(1+z*z)-z)/2
    l2=sqrt(.5+z*z)-z
    beta=2*z/3
    gamma=2*(l2-l1)/(3*(1+w))
    ceiling=.5+2*l2/3-gamma*(2+w*d)
    err=1-ceiling-.5*beta-2*gamma
    return dict(width=w,outside=d,weight1=a,weight2=1-d,weight_high=d-a,
                beta=beta,gamma=gamma,ceiling=ceiling,error=err)


def experiment(w,d):
    # One registered null, other widths and fractions are sensitivities only.
    r=limit(w,d)
    b,g=r["beta"],r["gamma"]
    B=2*b+(2+w)*g
    tol=.0005
    ideal=.5+sqrt(6)/6-.5*b-2*g
    gap=ideal-r["ceiling"]-2*tol
    if gap<=0:
        return dict(width=w,outside=d,margin=gap,n_score=0,n_monitor=0,
                    reject_above="NA",miss_upper="NA")
    # Optimize two independent sample sizes for the Hoeffding range.
    n=ceil((1+B)*(sqrt(log(1/.025))+sqrt(log(1/.05)))**2/(2*gap**2))
    m=ceil(n*B)
    v=1/n+B*B/m
    cut=r["ceiling"]+tol+sqrt(log(1/.025)*v/2)
    miss=exp(-2*(ideal-tol-cut)**2/v)
    assert cut<ideal-tol and miss<=.05
    return dict(width=w,outside=d,margin=gap,n_score=n,n_monitor=m,
                reject_above=cut,miss_upper=miss)


def numeric(w,d):
    # No sector weights, probabilities or multipliers from limit() are used.
    # Build the actual six-angle correlations within each available total.
    K=[0.,.93,1.,1.32,1.98,2.,2+w*.6,2+w,4.3,1.e8]
    amps=[]
    cost=[]
    orders=[]
    bad=[]
    for t in K:
        j=np.arange(min(int(t),2)+1)
        G=np.zeros((len(j),len(j)))
        for b in [0,1]:
            for h in range(6):
                for i in range(3):
                    angle=h*np.pi/3-b*np.pi-i*2*np.pi/3
                    v=np.exp(1j*angle*j)/sqrt(3)
                    G+=np.sign(np.cos(angle))*np.outer(v,v.conj()).real/24
        amps.append(G)
        cost.extend([min(t,2+w)]*len(j))
        orders.extend(j)
        bad.extend([float(t<2 or t>=2+w)]*len(j))
    A=block_diag(*amps)
    B=np.array([cost,orders,-np.array(bad)])
    rhs=np.array([2.,.5,-d])
    x=np.ones(len(cost))/sqrt(len(cost))
    fit=minimize(lambda x:-x@A@x,x,jac=lambda x:-2*A@x,method="SLSQP",
        constraints=[dict(type="eq",fun=lambda x:x@x-1,jac=lambda x:2*x),
                     dict(type="ineq",fun=lambda x:rhs-B@(x*x),jac=lambda x:-2*B*x)],
        options=dict(ftol=5.e-13,maxiter=1000))
    assert fit.success and min(rhs-B@(fit.x*fit.x))>=-1.e-9,fit.message
    return .5+fit.fun


def main():
    rows=[limit(w,d) for w in [1.,.5,.1,.037] for d in np.linspace(0,1,101)]
    save("weighclock-data",rows)
    checks=[]
    for w in [1.,.5,.1,.037]:
        for d in [.1,.2,.23,.5,.79,.99]:
            val=numeric(w,d)
            e=abs(val-limit(w,d)["error"])
            assert e<1.e-7
            checks.append(dict(width=w,outside=d,opt_error=val,abs_diff=e))
    save("weighclock-checks",checks)
    tests=[experiment(w,d) for w in [1.,.5,.1,.037] for d in [.2,.5,.8]]
    save("weighclock-power",tests)
    tiny=[dict(offset=u,atom_at_2=0.,weight1=u/(1+u),error=limit(u,1.)["error"])
          for u in [1.,.1,.01,.001,.0001,1.e-6,1.e-8]]
    save("weighclock-offsets",tiny)
    print(limit(1.,.2),tests[0],max(a["abs_diff"] for a in checks))

if __name__=="__main__":
    main()
