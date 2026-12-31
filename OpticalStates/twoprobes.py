"""42K. Two local currents, their Gaussian shifts and a one-bit sign test."""
from math import pi,sqrt,exp,log,ceil,asin
import numpy as np
from scipy.special import ndtr
from scipy.integrate import quad
from scipy.stats import binom
from twowindows import coupling
from common import save


def correlation(D):
    def kernel(t):
        x=D-np.cos(t)
        r=sqrt(x*x-1)
        return np.sin(t)**2/(r*(x+r))
    return -2/pi*quad(kernel,0,pi,epsabs=1.e-14,epsrel=1.e-12)[0]


def optimized(C,sign):
    # Difference of the unrestricted optimum and the first-mode result,
    # evaluated via a Schur complement to avoid subtractive cancellation.
    x=1+sign*C[0,0]
    u=C[1:,0]
    B=np.eye(len(u))+sign*C[1:,1:]
    b=u@np.linalg.solve(B,u)
    val=2*pi/(x-b)
    direct=2*pi*np.linalg.inv(np.eye(len(C))+sign*C)[0,0]
    assert abs(val-direct)<1.e-11
    return val,2*pi*b/(x*(x-b))


def integrate(x,y,rho):
    # P(X>0,Y>0) by conditioning on the first actual readout.
    def density(z):
        return exp(-.5*(z-x)**2)/sqrt(2*pi)*ndtr((y+rho*(z-x))/sqrt(1-rho*rho))
    return quad(density,0,np.inf,epsabs=1.e-13,epsrel=1.e-12)[0]


def price(x,y,rho):
    # Independent differentiation of the Gaussian quadrant integral.
    def density(r):
        return exp(-.5*(x*x-2*r*x*y+y*y)/(1-r*r))/(2*pi*sqrt(1-r*r))
    return ndtr(x)*ndtr(y)+quad(density,0,rho,epsabs=1.e-13)[0]


def agreement(x,y,rho):
    a=integrate(x,y,rho)+integrate(-x,-y,rho)
    b=price(x,y,rho)+price(-x,-y,rho)
    assert abs(a-b)<1.e-7
    return a,abs(a-b)


def readout(A,D,eta):
    mu=A*sqrt(2*pi*eta)
    r=eta*correlation(D)
    p,e=agreement(mu,mu,r)
    q,f=agreement(mu,-mu,r)
    blank,u=agreement(0.,0.,r)
    assert abs(blank-.5-asin(r)/pi)<1.e-12
    return dict(D=D,A=A,eta=eta,mu=mu,rho=r,plus=p,minus=q,blank=blank,
                independent_sign=(p+q)/2,reversed_first=1-p,gap=p-q,
                check=max(e,f,u),raw_plus=r+mu**2,raw_minus=r-mu**2)


def window():
    rows=[]
    conv=[]
    bits=[]
    for D in (3,4,6,10,20,40,80):
        r=correlation(D)
        for n,m in [(1,4),(2,8),(4,12),(8,20),(16,32),(32,64),(64,128)]:
            C=coupling(D,n,m)
            p,e=optimized(C,1)
            q,f=optimized(C,-1)
            conv.append(dict(D=D,n=n,nodes=m,cross=C[0,0],error=abs(C[0,0]-r),
                            plus=p,minus=q,extra_plus=e,extra_minus=f))
        a=2*pi/(1+r)
        b=2*pi/(1-r)
        assert abs(C[0,0]-r)<1.e-10 and abs(conv[-2]["plus"]-p)<1.e-9
        assert min(e,f)>0. and abs(p-a-e)+abs(q-b-f)<1.e-11
        rows.append(dict(D=D,rho=r,fixed_plus=a,fixed_minus=b,fixed_gap=a-b,
                    optimal_plus=p,optimal_minus=q,gap=p-q,scaled=(p-q)*D*D,
                    extra=e,scaled_extra=e*D**6,ratio=(p-q)*D**2/(64*pi/15)))
        if D>=40:
            assert abs((p-q)*D**2/(2*pi)-1)<.01
        for A in (.025,.10,.25):
            bits.append(readout(A,D,.8))
    save("twoprobes-data",rows)
    save("twoprobes-grid",conv)
    save("twoprobes-bits",bits)


def test():
    t=readout(.25,4,.80)
    bias=.01
    mid=(t["plus"]+t["minus"])/2
    delta=t["gap"]/2-bias
    n=ceil(log(200)/(2*delta**2))
    cal=ceil(log(6/.005)/(2*.005**2))
    cut=ceil(mid*n)
    save("twoprobes-test",[dict(mid=mid,bias=bias,margin=delta,cal_each=cal,n=n,cut=cut,
                     upper=exp(-2*n*delta*delta),false_plus=binom.sf(cut-1,n,t["minus"]+bias),
                     false_minus=binom.cdf(cut-1,n,t["plus"]-bias))])
    rng=np.random.default_rng(4208)
    sim=[]
    for label,sign in [("plus",1),("minus",-1),("random",0),("blank",0)]:
        m=300000
        u=rng.choice([-1,1],size=m)
        v=sign*u if sign else rng.choice([-1,1],size=m)
        mu=t["mu"] if label!="blank" else 0.
        x,z=rng.standard_normal((2,m))
        r=t["rho"]
        y=r*x+sqrt(1-r*r)*z+mu*v
        x+=mu*u
        same=(x*y>0).mean()
        p=t[label if label!="random" else "independent_sign"]
        se=sqrt(p*(1-p)/m)
        sim.append(dict(source=label,n=m,expected=p,observed=same,se=se,
                    first=(x>0).mean(),second=(y>0).mean(),raw=np.mean(x*y),
                    corrected=np.mean(x*y)-r))
    save("twoprobes-sampling",sim)
    # Follow up the original three-standard-error discrepancy with a
    # different stream and an independent sum/difference construction.
    more=[]
    rng=np.random.default_rng(42081)
    for label,sign in [("plus",1),("minus",-1)]:
        x=0
        N=2000000
        for _ in range(N//100000):
            u,v=rng.standard_normal((2,100000))
            a=sqrt(2+2*r)*u+(1+sign)*t["mu"]
            b=sqrt(2-2*r)*v+(1-sign)*t["mu"]
            # Agreement depends only on absolute values. A common global
            # sign reversal leaves this event invariant.
            x+=np.sum(abs(a)>abs(b))
        p=t[label]
        more.append(dict(source=label,n=N,observed=x/N,predicted=p,se=sqrt(p*(1-p)/N)))
    save("twoprobes-followup",more)
    rng=np.random.default_rng(42082)
    tests=[]
    for sign in ("plus","minus"):
        p=t[sign]
        error=rng.binomial(n,p,20000)>=cut
        tests.append(dict(source=sign,launches=n,repetitions=20000,
                          error=np.mean(~error if sign=="plus" else error)))
    save("twoprobes-trials",tests)


if __name__=="__main__":
    window()
    test()
