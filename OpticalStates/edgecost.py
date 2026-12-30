"""47W. Finite input excitation near one transparent frequency."""
from math import pi,sqrt,atan,cos,exp,log
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.special import log_ndtr,ndtr
from numpy.polynomial.legendre import leggauss
from common import save


def soft(n):
    return (1+n)*((1+1/n)*atan(sqrt(n))/sqrt(n)-1/n)


def J(lam,x):
    # x and lambda are positive, x <= 1.
    return (1-x*x)/(1+(lam-1)*x*x)


def shape(lam):
    # Change variables x=tan(t)/sqrt(lam), keeping the narrow region resolved.
    a=sqrt(lam)
    def integrand(t):
        x=np.tan(t)/a
        v=1-x*x
        b=lam*x*x
        return np.array([v*v,lam*b*v])*(1+b)/(v+b)**2/a
    return [quad(lambda t:integrand(t)[j],0.,atan(a),epsabs=1.e-13,epsrel=1.e-11)[0]
            for j in (0,1)]


def match(s):
    root=brentq(lambda t:shape(exp(t))[0]/s**2-1,-15.,-4*log(s)+6,xtol=1.e-12)
    lam=exp(root)
    return lam,shape(lam)[1]


def compact(s,lam,F):
    # Full error integral in a rescaled positive tail coordinate; avoid underflow.
    a=sqrt(F)
    b=lam*s*s
    ref=log_ndtr(-a)
    def fun(y):
        return np.sin(pi*y/(2*b))**2*exp(log_ndtr(-a-y/a)-ref)
    z=quad(fun,0.,min(2*b,90.),epsabs=1.e-28,epsrel=1.e-10)[0]
    return ref+log(z/b)


def main():
    rows=[]
    checks=[]
    for n in [2**j for j in range(2,19)]:
        s=pi/(2*sqrt(n))
        B=(sqrt(n+1)+sqrt(n))**2
        r=(pi/2-1/sqrt(n))/sqrt(B)
        _,floor=match(r)
        lam,F=match(s)
        price=pi**2/(4*s*s)-.5+s*s*(1/3-2/pi**2)/4
        assert price<=n
        conf=compact(s,lam,F)
        partner=-soft(n)-log(2*(1+sqrt(1-exp(-soft(n)))))
        gauss=-soft(B-1)-log(4.)
        squeeze=log_ndtr(-sqrt(soft(B-1)))
        universal=-floor+2*log(cos(sqrt(B)*r))-log(4.)
        assert universal<=min(conf,partner,squeeze)+1.e-9
        assert gauss<=min(squeeze,partner)+1.e-9
        rows.append(dict(n=n,used=price,s=s,lam=lam,F=F,compact=conf,partner=partner,
                         squeezed=squeeze,gaussian_bound=gauss,all_bound=universal,
                         nrate=-conf/n,grate=-squeeze/sqrt(n)))
        if n in (4,16,64,1024):
            # Independent solve via Gauss quadrature directly in frequency.
            for M in (32,128,512):
                x,v=leggauss(M)
                x=(x+1)/2
                v=v/2
                L=brentq(lambda t:v@(J(t,x)**2)-s*s,1.e-5,1.e9)
                w=L*np.sqrt(1-x*x)/(1+(L-1)*x*x)
                w/=sqrt(v@(w*w))
                proj=v@(w*np.sqrt(1-x*x))
                noise=v@(x*x*w*w)
                ini=s*sqrt(1-noise)
                def pdf(z):
                    return cos(pi*z/2)**2*ndtr(-(proj+z*ini)/sqrt(noise))
                raw=quad(pdf,-1,1,epsabs=1.e-190,epsrel=1.e-10)[0]
                checks.append(dict(n=n,M=M,lambda_mesh=L,lambda_ref=lam,noise=noise,
                                   approx=raw,error=exp(conf),diff=abs(raw-exp(conf)),
                                   margin=(proj-ini)**2/noise,reference=F))
            assert checks[-1]["diff"]<1.e-6 and abs(L/lam-1)<1.e-5 and abs(raw/exp(conf)-1)<1.e-6
    save("edgecost-data",rows)
    save("edgecost-check",checks)
    p=next(r for r in rows if r["n"]==16)
    lo,hi=sorted([exp(p["compact"]),exp(p["partner"])])
    save("edgecost-test",[dict(n=16,compact=exp(p["compact"]),partner=exp(p["partner"]),
                               bias=.002,separated=int(hi-lo>.004))])
    assert hi-lo<=.004
    cuts=[]
    for c in (.1,.01,.001):
        R=1/c+c-2
        for n in (16,256,4096,65536,1048576,16777216):
            y=quad(lambda x:(1+n)*J(n+1,x),c,1.,epsabs=1.e-11)[0]
            cuts.append(dict(cut=c,n=n,partner_cost=y,ceiling=R,
                             log_floor=-R-log(2*(1+sqrt(1-exp(-R))))))
    save("edgecost-cut",cuts)


if __name__=="__main__":
    main()
