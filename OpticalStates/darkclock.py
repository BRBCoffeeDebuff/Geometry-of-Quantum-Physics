"""52U. Separate common and relative trials. No reused sources."""
from math import pi,cos,cosh,log,ceil,exp,sin
import numpy as np
from scipy.stats import binom
from common import save


def terms(a,err):
    # First test accepts a high bright count. Second accepts a low dark count.
    r,c=12000,3000
    nullR=.5+.95/3+err
    altR=5/6-err
    nullC=max(0.,.05*(1-1/cosh(a))/2-err)
    altC=err
    bright=int(binom.isf(.025,r,nullR))+1
    dark=int(binom.ppf(.025,c,nullC))-1
    sizeR=binom.sf(bright-1,r,nullR)
    sizeC=binom.cdf(dark,c,nullC)
    powerR=binom.sf(bright-1,r,altR)
    powerC=binom.cdf(dark,c,altC)
    return dict(a=a,bias=err,r=r,c=c,bright=bright,dark=dark,nullR=nullR,nullC=nullC,
                sizeR=sizeR,sizeC=sizeC,powerR=powerR,powerC=powerC,power=powerR*powerC)


def check(rng):
    tests=[]
    for a in [.007,.05,.1,.2,pi/5,.9]:
        for frac in [.01,.05,.3,1.]:
            u=rng.uniform(0,1)
            x=a*u
            psi=rng.normal(size=4)+1j*rng.normal(size=4)
            psi/=np.linalg.norm(psi)
            r=np.outer(psi,psi.conj())
            Z=np.diag([1,1,-1,-1])
            V=np.diag([1,1,np.exp(1j*x),np.exp(1j*x)])
            pos=V@r@V.conj().T
            neg=V.conj()@r@V.T
            pair=(1-frac)*r+frac*(pos+neg)/2
            q=frac*sin(x/2)**2
            law=(1-q)*r+q*Z@r@Z
            err=np.linalg.norm(pair-law)
            wrong=np.linalg.norm((1-frac)*r+frac*(.8*pos+.2*neg)-law)
            assert err<1e-9
            tests.append(dict(a=a,contamination=frac,u=u,flip=q,error=float(err),wrong=float(wrong)))
    return tests


def main():
    results=[terms(a,e) for e in [0,.0005,.001,.002,.003] for a in [.007,.05,.1,.2,pi/5,.9]]
    save("darkclock-data",results)
    out=check(np.random.default_rng(5221))
    save("darkclock-channel",out)
    cost=[]
    for a in [.007,.01,.02,.03,.05,.075,.1,.2,.3,.4,.5,pi/5,.9,1.2,1.5,2,pi]:
        edge=.05*sin(a/2)**2
        actual=.05*(1-1/cosh(a))/2
        lower=log(.9/.025)/(-np.log1p(-edge))
        upper=ceil(log(1/.025)/(-np.log1p(-actual)))
        full=ceil(log(1/.025)/(-np.log1p(-edge)))
        cost.append(dict(a=a,lower=lower,perfect_lower=full,zero_fail=upper,
                         ratio=upper/full,scaled=a*a*upper))
    save("darkclock-cost",cost)
    rule=terms(pi/5,.0005)
    cases=[]
    for name,w,r,h in [("pure",1.,1.,1.),("no_relative",0.,0.,1.),
                       ("no_total",0.,1.,0.),("split_errors",.9,.95,.95),
                       ("swap_sources",0.,1.,1.)]:
        R=binom.sf(rule["bright"]-1,rule["r"],.5+r/3)
        C=binom.cdf(rule["dark"],rule["c"],(1-h)*(1-1/cosh(pi/5))/2)
        cases.append(dict(case=name,joint=w,relative_stream=r,total_stream=h,
                          both=R*C,either=R+C-R*C))
    save("darkclock-faults",cases)
    print(rule,max(r["error"] for r in out),cost[0],cost[11])


if __name__=="__main__":
    main()
