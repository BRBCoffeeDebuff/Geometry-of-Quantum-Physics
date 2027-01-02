"""50U. Power and errors for a pre-specified sign on a four-signal square."""
from math import exp,log,log1p,sinh,sqrt,ceil,fsum
from itertools import product
import numpy as np
from scipy.stats import binom
from common import save
from pulsebits import weights,optimum

N=40000
tolerance=.002
miss=.001
level=.04


def success(n,eff,d,xi,dark):
    x=sqrt(eff*n)
    return .5+exp(-dark-x*x-d*d)*sinh(2*xi*x*d)


def lower(eff):
    return min(success(.099,eff,d,.99,.001) for d in (.70,.72))-tolerance-miss


def patterns(n,eff,d,xi,dark,tag):
    # Prepare opposite phase advances. Sum/difference then rephase.
    M=np.array([[1,1],[-1j,1j]])/sqrt(2)
    rows=[]
    for j in range(4):
        a=M@np.array([1j**j,(-1j)**j])*sqrt(n*eff/2)
        b=a+d*(xi+1j*sqrt(1-xi**2))
        means=abs(b)**2+dark
        off=np.exp(-means)
        for h,v in product(range(2),repeat=2):
            prob=(1-off[0] if h else off[0])*(1-off[1] if v else off[1])
            rows.append(dict(case=tag,symbol=j,n=n,eff=eff,d=d,visibility=xi,dark=dark,
                             H=h,V=v,prob=prob,success=int((h,v)[j%2]==int(j<2))))
    for j in range(4):
        assert abs(sum(a["prob"] for a in rows if a["symbol"]==j)-1)<1.e-11
    assert abs(sum(a["prob"]*a["success"] for a in rows)/4-success(n,eff,d,xi,dark))<1.e-11
    return rows


def direct_tail(p,k):
    # Relative weights anchored at the mode, no log-factorials or special functions.
    mode=int((N+1)*p)
    w=[1.]*(N+1)
    for i in range(mode,N):
        w[i+1]=w[i]*(N-i)/(i+1)*p/(1-p)
    for i in range(mode,0,-1):
        w[i-1]=w[i]*i/(N-i+1)*(1-p)/p
    return fsum(w[k:])/fsum(w)


def main():
    null=optimum(weights(.101))[0]+tolerance
    k=int(binom.isf(level,N,null))+1
    assert binom.sf(k-1,N,null)<=level<binom.sf(k-2,N,null)
    rows=[]
    for case,p in [("null",null),("guarantee",lower(.94)),
                   ("nominal",success(.100,.97,1/sqrt(2),.995,.0005)),
                   ("bad_phase",success(.100,.97,1/sqrt(2),0.,.0005)),
                   ("extra_loss",lower(.80))]:
        tail=binom.sf(k-1,N,p)
        dif=abs(tail-direct_tail(p,k))
        assert dif<1.e-9
        rows.append(dict(case=case,N=N,k=k,success=p,tail=tail,recursion_error=dif))
        print(case,p,k,tail)
    save("areatest-data",rows)
    configs=[(.100,.97,1/sqrt(2),.995,.0005,"nominal"),(.1,.97,1/sqrt(2),0.,.0005,"lost_phase")]
    for i,(n,e,d,v,q) in enumerate(product([.099,.101],[.94,1.],[.70,.72],[.99,1.],[0.,.001])):
        assert success(n,e,d,v,q)-tolerance-miss>=lower(.94)-1.e-11
        configs.append((n,e,d,v,q,"corner"+str(i)))
    save("areatest-patterns",[r for cfg in configs for r in patterns(*cfg)])
    save("areatest-eff",[dict(eff=e,floor=lower(e),power=binom.sf(k-1,N,lower(e)))
                         for e in np.linspace(.70,1.,301)])
    checks=[]
    for err in [.001,.002,.004]:
        count=ceil(log(.005/4)/log1p(-.90*err**2))
        checks.append(dict(tolerance=err,per_symbol=count,total=4*count,union_risk=4*(1-.90*err**2)**count))
    save("areatest-cal",checks)
    print(checks[1])


if __name__=="__main__":
    main()
