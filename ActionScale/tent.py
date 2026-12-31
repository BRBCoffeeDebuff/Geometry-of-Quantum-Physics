"""Time-domain source reconstruction and independent action and energy checks."""
from math import pi,sqrt,asin,cos,log,ceil
import numpy as np
from scipy.integrate import quad
from scipy.special import ndtri
from common import save
from retain import constants


def knots(a):
    t=np.array([-1.,-a,0.,a,1.])
    c=sqrt(1.5)*np.array([1/(1-a),-1/(a*(1-a)),2/a,-1/(a*(1-a)),1/(1-a)])
    return t,c


def field(times,t,c):
    return 2/sqrt(pi)*np.sqrt(np.maximum(0.,np.asarray(times)[...,None]-t))@c


def spectral(t,c):
    diff=np.abs(t[:,None]-t)
    K=diff**2*np.log(np.where(diff>0,diff,1.))/(2*pi)
    return c@K@c


def energy(t,c):
    def local(x):
        return field(x,t,c)**2
    def tail(z):
        # z = 1/time. Use the explicit inversion near the endpoint, and
        # a stable moment expansion of (1-z*t)^(-3/2) near z = 0.
        if z>.18:
            return local(1/z)/(z*z)
        co=1.
        total=0.
        for k in range(0,23):
            moment=(c@(t**(k+2)))/((k+1)*(k+2))
            total+=co*(z**k)*moment
            co*=(1.5+k)/(k+1)
        return z*total**2/(4*pi)
    def integ(f,x,y):
        return quad(f,x,y,epsabs=4e-11,epsrel=4e-11,limit=300)[0]
    past=sum(integ(local,x,y) for x,y in zip(t,t[1:]))
    return past+integ(tail,0.,1.),integ(tail,0.,1/12)


def analytic(a):
    t=np.array([0.,a,1.])
    c=sqrt(3)*np.array([1/a,-1/(a*(1-a)),1/(1-a)])
    z=t[:,None]+t
    return c@(z**3*np.log(np.where(z>0,z,1.)))@c/(6*pi)


def hilbert(a):
    def g(x):
        return sqrt(3)*min(x/a,(1-x)/(1-a))
    def inner(y):
        return quad(lambda x:g(x)/(y+x),0.,1.,points=[a],epsabs=1e-11,epsrel=1e-11)[0]
    return quad(lambda y:g(y)*inner(y),0.,1.,points=[a],epsabs=1e-11,epsrel=1e-11)[0]/pi


def design(d):
    r=cos(.5*asin(d/sqrt(2)))
    n=ceil((ndtri(.9975)/.005)**2)
    return dict(d=d,c=d/sqrt(2),response=r,threshold=r+.007,
                robust_margin=1-r-.014,precision_pass=1-r>.014,
                planned_per_sign=n)


def simulate():
    rows=[]
    grid=[]
    wave=[]
    for m in (2,4,8,16,32,64,128):
        a=1/m
        t,c=knots(a)
        E=spectral(t,c)
        peak=max(abs(field(t,t,c)))
        actual,tail=energy(t,c)
        d=analytic(a)
        numeric=hilbert(a)
        assert abs(d-numeric)<1e-5 and abs(actual-E)<1e-5
        bounds=design(d)
        source=E<=8 and peak<=6
        rows.append(dict(inverse_a=m,energy=E,playback=actual,peak=peak,tail=tail/E,
                d_check=numeric,**bounds,source_pass=source,passes=source and bounds["precision_pass"]))
        for n in (16,32,64,128,256,512,1024,2048):
            x=(np.arange(n)+.5)/n
            g=sqrt(3)*np.minimum(x/a,(1-x)/(1-a))
            dstep=g@(1/(x[:,None]+x[None,:]))@g/(pi*n*n)
            grid.append(dict(inverse_a=m,n=n,action=g@g/n,d=dstep,error=dstep-d))
        if m in (16,32):
            for x in np.linspace(-1.,2.,3073):
                q=sqrt(1.5)*max(0,min(abs(x)/a,(1-abs(x))/(1-a)))
                wave.append(dict(inverse_a=m,time=x,q=q,v=field(x,t,c)))
    save("tent-data",rows)
    save("tent-grid",grid)
    save("tent-wave",wave)
    save("tent-reference",[design(constants()[0])])


if __name__=="__main__":
    simulate()
