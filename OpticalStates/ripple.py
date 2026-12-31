"""42W. Compare dilation orbits, log harmonics and normalized receiver windows."""
import numpy as np
from math import log,pi,cosh,cos,exp,ceil
import mpmath as mp
from common import save

SCALES=(2.,4.,1.5,10.)


def weight(n,L):
    q=np.exp(-pi*pi*np.abs(n)/L)
    return 2*q/(1+q*q)


def orbit(x,L,N,shift=0.):
    r=np.arange(-N,N+1)
    # Direct harmonic costs 2*lambda*omega**2/(lambda**2+omega**2)
    # divided by omega. Evaluate in the two directions for stability.
    ratio=np.exp(-np.abs(x[:,None]-L*(r+shift)))
    return L/pi*np.sum(2*ratio/(1+ratio**2),axis=1)


def fourier(x,L,N,shift=0.):
    j=np.arange(1,N+1)
    return 1+2*np.cos(2*pi*np.outer(x/L-shift,j))@weight(j,L)


def maxima():
    shape=[]
    error=[]
    harm=[]
    for b in SCALES:
        L=log(b)
        x=np.arange(512)*L/512
        true=fourier(x,L,30)
        for N in (4,12,24,48,96,128):
            d=orbit(x,L,N)
            p=fourier(x,L,N)
            err=np.max(abs(d-true))
            error.append(dict(scale=b,cut=N,orbit_error=err,series_error=np.max(abs(p-true)),
                       orbit_max=d[0],series_max=p[0]))
        assert err<1.e-10
        half=orbit(x,L,N,.5)
        uniform=sum(orbit(x,L,N,i/24) for i in range(24))/24
        assert np.max(abs(uniform-1))<1.e-10
        assert np.max(abs(half-fourier(x,L,30,.5)))<1.e-10
        for xx,v,h,u in zip(x[::4],d[::4],half[::4],uniform[::4]):
            shape.append(dict(scale=b,position=xx/L,aligned=v,shifted=h,mix=.5*(h+v),uniform=u))
        coeff=np.fft.rfft(d)/len(x)
        # Independent oscillatory integration of the Mellin coefficient
        # on the positive log ray, using reflection for the other half.
        for k in range(1,5):
            z=mp.mpf(k)*2*mp.pi/mp.log(b)
            f=lambda t:2*mp.cos(z*t)/(mp.pi*mp.cosh(t))
            v=mp.quadosc(f,[0,mp.inf],omega=z)
            exact=1/mp.cosh(mp.pi*z/2)
            assert abs(v-exact)<mp.mpf("1e-37")
            assert abs(coeff[k]-float(exact))<1.e-10
            harm.append(dict(scale=b,harmonic=k,fft=coeff[k].real,analytic=float(exact),mp_integral=float(v),
                       absolute_fft_error=abs(coeff[k]-float(exact)),absolute_mp_error=float(abs(v-exact))))
    save("ripple-data",shape)
    save("ripple-convergence",error)
    save("ripple-coeff",harm)


def compare():
    result=[]
    for b in SCALES:
        L=mp.log(b)
        c=lambda n:mp.sech(n*mp.pi**2/L)
        nmax=60
        eps=2*sum(c(n) for n in range(1,nmax+1))
        for d in (0.,.05):
            W=lambda u:1+2*sum(c(n)*mp.cos(2*mp.pi*n*u)*mp.sinc(2*mp.pi*n*d/L)
                              for n in range(1,nmax+1))
            up,lo=W(0),W(.5)
            s0,s1=mp.exp(-up/2),mp.exp(-lo/2)
            for bias in (0.,.005):
                margin=(s1-s0)/2-2*bias
                count=int(mp.ceil(8*mp.log(100)/margin**2)) if margin>0 else "unresolved"
                # unbiased direct sample mean of X^2 for centered Gaussians.
                # Chebyshev on difference at midpoint, variance <=4(1+eps)^2/n
                nvar=int(mp.ceil(1600*(1+eps)**2/(up-lo)**2))
                result.append(dict(scale=b,halfwidth=d,bias=bias,peak_departure=float(eps),
                            harmonic_bound=float(c(1)),up_variance=float(up),lo_variance=float(lo),
                            variance_gap=float(up-lo),first=float(s0),second=float(s1),difference=float(s1-s0),
                            threshold=float((s1-s0)/2),margin=float(margin),n_per_setting=count,
                            ideal_variance_shots=nvar))
    save("ripple-score",result)
    rows=[]
    L=mp.log(2)
    for a in (0,mp.mpf("1e-6"),mp.sech(mp.pi**2/L),mp.mpf("2e-6"),mp.mpf(".3")):
        amp=a*mp.cosh(mp.pi**2/L)
        rows.append(dict(auxiliary_cosine=float(a),physical_cosine=float(amp),density_min=float(1-amp),
                       allowed=bool(amp<=1+mp.mpf("1e-45"))))
    save("ripple-signed",rows)


if __name__=="__main__":
    mp.mp.dps=55
    compare()
    maxima()
