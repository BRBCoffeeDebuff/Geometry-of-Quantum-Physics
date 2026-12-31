"""42S. Shift inequality and independent log-scale kernel quadrature."""
from math import exp,expm1,pi,cos,sin,log,tan,sqrt,ceil
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize
from scipy.special import polygamma
from common import save
from chords import A,analytic,segment


def rate(x,y,k=1.):
    return 2*(k*x*y-2*sin(x/2)**2-y*tan(y/2))/(x*x+y*y)


def kernels(u):
    s=exp(-u)
    return s/expm1(-u)**2,s/(1+s)**2


def plateau(x,L):
    return np.maximum(0,np.minimum(1,np.minimum(x+1,L+1-x)))


def finite(L,x,y,n):
    # Real positive and negative rays mapped to log radii.
    base,weight=np.polynomial.legendre.leggauss(n)
    def panel(a,b):
        return (a+b)/2+(b-a)/2*base,(b-a)/2*weight
    nodes,w=panel(0.,1.)
    def cost(h):
        return np.vstack((2*np.sin(.5*x*h)**2,.5*(x*h)**2))
    outside=L*cost(np.ones(1))[:,0]+2*(cost(nodes)@w)
    def increments(u):
        # Difference of a positive half-line trapezoid and its translate.
        cuts=np.array([-1.,0.,L,L+1.])
        edges=np.unique(np.r_[cuts,cuts-u])
        a,b=edges[:-1],edges[1:]
        z=(a+b)[:,None]/2+(b-a)[:,None]/2*base
        wz=(b-a)[:,None]/2*weight
        diff=plateau(z+u,L)-plateau(z,L)
        return cost(diff.ravel())@wz.ravel()
    def mgf(u):
        # Log cap on both rays. One interior linear region and two ends.
        m=min(u,L)
        t=y/pi*m
        def terms(s):
            return np.array([2*np.sinh(.5*s)**2,.5*s*s])
        return abs(L-u)*terms(t)+2*m*(terms(t*nodes)@w)
    bound=L+max(48.,48./(1-y/pi))
    cuts=sorted(set([0.,1.,L,L+1,L+2,bound]+[2.**k for k in range(1,10) if 2.**k<bound]))
    ev=np.zeros(2)
    mg=np.zeros(2)
    for a,b in zip(cuts,cuts[1:]):
        for u,wt in zip(*panel(a,b)):
            same,opposite=kernels(u)
            ev+=wt*(same*increments(u)+2*opposite*outside)
            mg+=wt*2*(same+opposite)*mgf(u)
    return ev/L,mg/L


def scan():
    rows=[]
    slopes=[]
    for x,y in ((2*pi,1.),(2*pi,1.5),(2*pi,2.),(5.695,1.98)):
        prev=None
        for L in (2.,4.,8.,16.,32.,64.,128.,256.,512.):
            for n in (12,24,40):
                (h,b),(g,d)=finite(L,x,y,n)
                s=(x*y-h-g)/(b+d)
                rows.append(dict(x=x,y=y,L=L,n=n,plateau=h,cap=g,gaussian_h=b,gaussian_g=d,
                            bound=s,limit=rate(x,y),difference=s-rate(x,y),
                            cap_ratio=g/(y*tan(y/2)),h_gaussian_ratio=b/(x*x/2),g_gaussian_ratio=d/(y*y/2)))
            assert abs(rows[-1]["bound"]-rows[-2]["bound"])<1.e-6
            vals=np.array([h,b,g,d])
            if prev is not None:
                H,B,G,D=2*vals-prev
                slopes.append(dict(x=x,y=y,L=L,plateau=H,gaussian_h=B,cap=G,gaussian_g=D,
                                   rate=(x*y-H-G)/(B+D),limit=rate(x,y)))
            prev=vals
    save("noisefloor-data",rows)
    save("noisefloor-slopes",slopes)


def rates():
    rows=[]
    for start in (1.,3.,6.,12.,18.,24.):
        fit=minimize(lambda v:-rate(*v),[start,.9],bounds=((1.e-4,40),(0,pi-1.e-7)),tol=1.e-11)
        rows.append(dict(start=start,x=fit.x[0],y=fit.x[1],bound=-fit.fun,success=fit.success))
    save("noisefloor-opt",rows)
    tests=[]
    for x,y in ((2*pi,1.),(2*pi,1.5),(2*pi,2.),(5.695,1.98)):
        z=y/pi
        integ=quad(lambda u:4*sum(kernels(u))*np.sinh(z*u/2)**2,0,400,
                      epsabs=1.e-11,epsrel=1.e-11,points=(1,8,32))[0]
        for count in (16,256,4096,65536):
            m=2*np.arange(count,dtype=float)+1
            raw=4*np.sum(z*z/(m*m-z*z))
            # Leading missing odd inverse squares by the trigamma tail.
            corrected=raw+z*z*polygamma(1,count+.5)
            tests.append(dict(x=x,y=y,modes=count,series=raw,corrected=corrected,integral=integ,
                    exact=y*tan(y/2),lower=rate(x,y),classical_scale=rate(x,y,0.),
                    check_unit=x*y-2*sin(x/2)**2-integ-(x*x+y*y)/2))
        assert abs(integ-y*tan(y/2))<1.e-10 and abs(corrected-integ)<1.e-10
    save("noisefloor-limits",tests)


def energy():
    rows=[]
    t=sqrt(2/A)
    mu=exp(-1+analytic(1.,t))
    assert abs(mu-exp(-1+segment(1.,t,48)))<1.e-12
    for e in (1.e-5,1.e-4,1.e-3,.005,.01,.05,.1,1.):
        nmax=e*(2/3)/A
        lower=exp(-1)-2*sqrt(nmax)
        margin=(lower-mu)/2-.005
        n=ceil(2*log(100)/margin**2) if margin>0 else "unresolved"
        rows.append(dict(rE_over_hbar=e,number_bound=nmax,vacuum=exp(-1),lower=lower,
                paired=mu,midpoint=(lower+mu)/2,margin=margin,trials=n))
    save("noisefloor-energy",rows)


if __name__=="__main__":
    rates()
    energy()
    scan()
