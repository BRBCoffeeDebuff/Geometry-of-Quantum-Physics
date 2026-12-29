"""42N. A marked hyperbolic noise field and a reflection test on centered squares."""
from functools import lru_cache
from math import pi,log,ceil,exp,sqrt
import numpy as np
from scipy.special import roots_jacobi, j0
from common import save

WIDTHS=(.5,1,2,4,8,16,24,32)
VAR=8/(3*pi)


@lru_cache(None)
def nodes(n):
    x,w=np.polynomial.legendre.leggauss(n)
    return (1+x)/2,w/2


def panel(n,length):
    t,w=nodes(n)
    return length*t*t,2*length*t*w


def boundary(L,n):
    x,w=roots_jacobi(n,1.5,1.5)
    w=w/(3*pi/8)
    return w@((1-exp(-L)*np.outer(x,x))**-2)@w/pi


@lru_cache(None)
def bulk(L,n,pad):
    # log radius x relative to the inner scale. Resolve corners at x=0,L.
    a,w=panel(n,pad)
    b,v=panel(n,L/2)
    angle,wt=panel(n,pi/2)
    theta=np.r_[angle,pi-angle][None,:]
    x=np.r_[-a,b,L-b,L+a][:,None]
    weight=np.outer(np.r_[w,v,v,w],np.tile(wt,2))
    u=4/pi*np.exp(-2j*theta)/(1+np.sqrt(1-np.exp(-2*x-2j*theta)))**2
    v=4/pi/(1+np.sqrt(1-np.exp(2*(x-L)+2j*theta)))**2
    dot=(u*v.conj()).real
    fourth=np.sin(theta)**2*(abs(u*v)**2+2*dot**2)
    return -np.sum(weight*dot),np.sum(weight*fourth)


def witness(L,coeff):
    return 2*boundary(L,32)**2+coeff*bulk(L,80,20)[1]


def squares():
    grid,data,limits=[],[],[]
    for u in WIDTHS:
        for L in sorted({u+.5,2*u}):
            K=boundary(L,32)
            for n,pad in ((12,8),(24,8),(40,14),(60,20),(80,20)):
                b,j=bulk(L,n,pad)
                grid.append(dict(L=L,n=n,pad=pad,boundary=K,bulk=b,error=b-K,
                                 integral=j,subtracted=j-L/pi**3))
            assert abs(b-K)<1.e-6 and abs(j-bulk(L,60,20)[1])<1.e-5
        for name,c in (("gaussian",0.),("rate_1",.5),("rate_point2",2.5),
                       ("rate_10",.05),("one_percent_variance",.00005)):
            aa,ab,bb=[witness(L,c) for L in (1,u+.5,2*u)]
            det=aa*bb-ab**2
            data.append(dict(u=u,model=name,coefficient=c,aa=aa,ab=ab,bb=bb,
                             determinant=det,normalized=ab/sqrt(aa*bb),
                             minimum=np.linalg.eigvalsh([[aa,ab],[ab,bb]])[0]))
        if u>=1:
            deriv=(bulk(2*u,80,20)[1]-bulk(u,80,20)[1])/u
            limits.append(dict(u=u,slope=deriv,expected=1/pi**3,ratio=pi**3*deriv))
            if u>=24:
                assert abs(pi**3*deriv-1)<.01
    save("bulknoise-data",data)
    save("bulknoise-refinement",grid)
    save("bulknoise-limit",limits)


def one(n,rate):
    # Inverse Joukowski coordinates on the lower half disk.
    t,w=nodes(n)
    r=t[:,None]
    z=r*np.exp(-1j*pi*t[None,:])
    mass=4/pi*abs(1-z**2)**2*r*np.outer(w,w)
    H=2/pi*r*(1-r*r)*np.sin(pi*t[None,:])
    arg2=8*H**2/(rate*VAR)
    rem=np.divide(j0(np.sqrt(arg2))-1,arg2)
    rem=np.where(arg2<1.e-4,-.25+arg2/64-arg2**2/2304,rem)
    logcos=8*np.sum(mass*rem)/VAR
    cumulant=3*np.sum(mass*H**2)/(2*rate*VAR**2)
    # Compare direct angle average to Bessel evaluation.
    direct=0.
    for theta,weight in zip(pi*t,w):
        direct+=weight*np.sum(
            mass*(-2)*np.sin(.5*np.sqrt(arg2)*np.cos(theta))**2/arg2)
    return mass.sum(),cumulant,exp(logcos),exp(8*direct/VAR)


def probes():
    rows=[]
    for rate in (.2,1.,10.,100.):
        for n in (8,16,32,64,96):
            v,k,c,d=one(n,rate)
            margin=(c-exp(-2))/2-.005
            rows.append(dict(rate=rate,n=n,variance=v,excess=k,cosine=c,direct=d,
                         gaussian=exp(-2),margin=margin,threshold=(c+exp(-2))/2,
                         sufficient=ceil(2*log(100)/margin**2) if margin>0 else "ambiguous"))
        assert abs(v-VAR)<1.e-10 and abs(c-d)<1.e-10
    save("bulknoise-probe",rows)


if __name__=="__main__":
    squares()
    probes()
