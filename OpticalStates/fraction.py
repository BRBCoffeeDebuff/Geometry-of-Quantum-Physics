"""40O. Two separate continua and the resolution of a fraction measurement."""
from math import log, exp, pi, sqrt
import numpy as np
from scipy.special import ndtr, roots_legendre
from scipy.stats import binom
from common import save

target=.4
sigma=.02


def density(r,a,s):
    return np.exp(-.5*((r-a)/s)**2)/(s*sqrt(2*pi)*(ndtr((1-a)/s)-ndtr(-a/s)))


def inside(a,s,b,l):
    return (ndtr((b+l-a)/s)-ndtr((b-l-a)/s))/(ndtr((1-a)/s)-ndtr(-a/s))


def quad(x,y,m):
    z,w=roots_legendre(m)
    return x+(z+1)*(y-x)/2,w*(y-x)/2


def cartesian(m,lo=1,a=.4,b=.4,l=.01,broken=False,s=sigma):
    # x is escaping energy. Integrate only the actual intersection of the
    # measured wedge with the prepared strip, split at every change of bounds.
    u=b-l
    v=b+l
    cuts=np.unique([lo*(1-v),lo*(1-u),2*lo*(1-v),2*lo*(1-u)])
    t,w=quad(0,1,m)
    result=0.
    for left,right in zip(cuts,cuts[1:]):
        x=left+(right-left)*t[:,None]
        A=np.maximum(lo-x,u*x/(1-u))
        B=2*lo-x if v==1 else np.minimum(2*lo-x,v*x/(1-v))
        h=np.maximum(0,B-A)
        y=A+h*t
        E=x+y
        center=a+.1*np.log(E) if broken else a
        psi=np.sqrt(density(y/E,center,s)/(lo*E))
        result+=(right-left)*np.sum(w[:,None]*w*h*abs(psi)**2)
    return result


def comparisons():
    rows=[]
    for a in [.4,.63]:
        for s in [.08,.02,.005,.001]:
            for width in [.0005,.002,.01,.04,.08]:
                x=inside(a,s,a,width)
                p=cartesian(320 if width/s>=60 else 160,a=a,b=a,l=width,s=s)
                assert abs(p-x)<1.e-8
                rows.append(dict(a=a,s=s,half_width=width,inside=x,xy=p,error=abs(p-x)))
    save("fraction-data",rows)
    grid=[]
    for lo,a,s,b,l in [(1,.4,.02,.4,.01),(1.7,.4,.02,.4,.01),(1.7,.63,.02,.63,.01),
                       (1,.4,.001,.4,.08),(1,.4,.002,.4,.04),(1,.4,.02,.5,.5)]:
        expected=inside(a,s,b,l)
        for m in [4,8,16,32,64,128,160,320]:
            z=cartesian(m,lo,a,b,l,s=s)
            if m==320:
                assert abs(z-expected)<1.e-8
            grid.append(dict(lo=lo,a=a,s=s,center=b,width=l,m=m,expected=expected,xy=z,error=abs(z-expected)))
    save("fraction-grid",grid)


def controls():
    rows=[]
    for lo in [1.,1.7]:
        for tag,a,b,bad in [("correct",.4,.4,False),("energy_dependent",.4,.4,True),
                            ("reversed_unadjusted",.6,.4,False),("reversed",.6,.6,False)]:
            X,W=quad(lo,2*lo,96)
            c=a+.1*np.log(X) if bad else a
            prob=np.sum(W*inside(c,sigma,b,.01))/lo
            direct=cartesian(96,lo,a,b,broken=bad)
            assert abs(prob-direct)<1.e-10
            rows.append(dict(lo=lo,case=tag,P=prob,xy=direct))
    save("fraction-controls",rows)
    # On a grid, count exact integer coincidences. Compare the independent
    # two-label density with a model constrained to a single joint label.
    rows=[]
    for m in [50,100,200,400,800,1600,3200]:
        total=equal=window=0.
        for k in range(m,2*m):
            j=np.arange(1,k)
            r=j/k
            p=density(r,.4,.02)/(k*m)
            total+=p.sum()
            equal+=p[5*j==2*k].sum()
            window+=p[abs(100*j-40*k)<=k].sum()
        rows.append(dict(m=m,mass=total,exact=equal,inside=window,
                         exact_shared=1.,exact_ready=0.,exact_full=0.))
    save("fraction-lattice",rows)


def design():
    n=200
    bias=.02
    cut=int(binom.isf(.01,n,bias))+1
    minimum=1-inside(.4,.02,.4,.012)
    save("fraction-test",[dict(n=n,bias=bias,cut=cut,alternative_min=minimum,
                              size=binom.sf(cut-1,n,bias),miss=binom.cdf(cut-1,n,minimum-bias))])
    rows=[]
    for s in [.02,.005,.001]:
        for l in np.geomspace(1.e-4,.1,121):
            rows.append(dict(s=s,width=l,inside=inside(.4,s,.4,l)))
    save("fraction-curve",rows)


if __name__=="__main__":
    comparisons()
    controls()
    design()
