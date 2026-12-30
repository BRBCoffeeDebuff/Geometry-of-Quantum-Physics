"""47P. Thermal labels, compact waves and optimal noiseless position readout."""
from math import sqrt,exp,pi
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad
from scipy.optimize import brentq,minimize_scalar
from scipy.special import hyp1f1,ndtr,eval_hermite
from scipy.stats import binom
from common import save


def lowest(d):
    # Even Dirichlet state. Poincare and the centered cosine bracket the first root.
    a=d/2
    low=max(1.,(pi/d)**2)
    high=(pi/d)**2+a*a*(1/3-2/pi**2)
    return brentq(lambda z:hyp1f1((1-z)/4,.5,a*a),low,high+1.e-11,xtol=2.e-14)


def finite(d,n):
    h=d/n
    x=np.arange(1,n)*h-d/2
    diag=2/h**2+x*x
    off=-np.ones(n-2)/h**2
    z,v=eigh_tridiagonal(diag,off,select='i',select_range=(0,0))
    return z[0],x,v[:,0]**2


def density(d):
    z=lowest(d)
    def raw(x):
        return exp(-x*x)*hyp1f1((1-z)/4,.5,x*x)**2
    norm=quad(raw,-d/2,d/2,epsabs=1.e-13)[0]
    return lambda x:raw(x)/norm


def risk(s,d=2.):
    f=density(d)
    def adapt(x):
        return f(x)*ndtr(-(x+d/2)/s)
    n=(lowest(d)-1)/2
    variance=.5/(sqrt(n+1)+sqrt(n))**2
    wave=quad(adapt,-d/2,d/2,epsabs=1.e-13)[0] if s else 0.
    gaussian=ndtr(-d/(2*sqrt(s*s+variance)))
    return wave,gaussian


def energy():
    def cost(d):
        return (lowest(d)-1)/2+d*d/8
    # Any d with no higher cost is confined to this interval from the elementary bound.
    result=minimize_scalar(cost,method="bounded",bounds=(1.,4.),options=dict(xatol=1.e-11))
    assert result.success
    rows=[]
    for d in np.r_[np.linspace(1.,4.,151),result.x]:
        e=lowest(d)
        rows.append(dict(d=d,eig=e,base=(e-1)/2,move=d*d/8,price=cost(d),
                         basic=(pi/d)**2/2-.5+d*d/8))
    save("wavecall-data",rows)
    rows=[]
    for d in [1.5,2.,result.x,3.5]:
        for n in (128,512,2048,8192):
            e,x,v=finite(d,n)
            noise=v@ndtr(-(x+d/2)/.2)
            ref=risk(.2,d)[0]
            rows.append(dict(d=d,n=n,E=e,exact=lowest(d),error=abs(e-lowest(d)),
                             noise=noise,integral=ref,riskerror=abs(noise-ref)))
        assert abs(e-lowest(d))+abs(noise-ref)<1.e-6
    save("wavecall-grid",rows)


def noisy():
    rows=[]
    for s in np.linspace(0.,.8,161):
        w,h=risk(s)
        rows.append(dict(sd=s,wave=w,gaussian=h,difference=w-h))
    save("wavecall-noise",rows)
    w,h=risk(.2)
    # Primary systematic budget first. Tighter calibration shown for planning only.
    for bias in (.002,.0001):
        a=h+bias
        b=w-bias
        if a>=b:
            n=cut=0
            err1=err2=1.
        else:
            for n in range(1000,2000001,1000):
                cut=int(binom.ppf(.99,n,a))+1
                err1=binom.sf(cut-1,n,a)
                err2=binom.cdf(cut-1,n,b)
                if max(err1,err2)<.01:
                    break
            assert max(err1,err2)<.01
        rowspec=dict(bias=bias,gaussian=h,compact=w,n=n,cut=cut,alpha=err1,beta=err2,
                     resolved=int(n>0))
        if bias==.002:
            tests=[rowspec]
        else:
            tests.append(rowspec)
    save("wavecall-test",tests)


def labels():
    # Best position decision for the exact threshold label. Density of each subensemble.
    q=exp(-1.)
    x=(1+q)/(1-q)
    def low(u):
        return (1-q)*exp(-u*u)/sqrt(pi)*sum(
            (q/2)**j*eval_hermite(j,u)**2/np.prod(np.arange(1,j+1)) for j in range(4))
    def high(u):
        return exp(-u*u/x)/sqrt(pi*x)-low(u)
    rows=[]
    for tag,f in [('low',low),('high',high)]:
        m=quad(f,-15,15,epsabs=1.e-12)[0]
        er=quad(lambda z:min(f(z+1/sqrt(2)),f(z-1/sqrt(2))),-15,15,
                points=np.linspace(-5,5,41),limit=500,epsabs=1.e-10)[0]/2
        assert abs(m-(1-q**4 if tag=='low' else q**4))<1.e-10
        rows.append(dict(tag=tag,mass=m,wrong=er,conditional=er/m))
    save("wavecall-label",rows)


if __name__=="__main__":
    energy()
    noisy()
    labels()
