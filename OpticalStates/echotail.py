"""42Y. Finite memory and the visibility of fine spectral structure."""
from math import pi,log,sqrt,sin,ceil,exp
import numpy as np
from scipy.special import loggamma,roots_legendre
from common import save

L=log(2.)
A=.8
HARMONICS=(1,2,4,8,16,32,64,128,256,512,1024)


def factor(u,q):
    # Gamma(u+iq) sin(pi*(u+iq)/2) for u = +/-2, both have negative imaginary sine.
    return -1j*np.exp(loggamma(u+1j*q)+pi*q/2-L+np.log1p(-np.exp(-pi*q)))


def shift(d,q):
    d=np.asarray(d,dtype=float)
    s=-2+1j*q
    z=1.5*d**(-s)-sum((d+i)**(-s) for i in (-1,1))+.25*sum((d+i)**(-s) for i in (-2,2))
    return 2*A/L*factor(-2,q)*z


def timecheck(d,q,grid):
    # Convolution of the two unit tents is a cardinal cubic B-spline.
    x,w=grid
    z=np.concatenate([(x+1)/2+i for i in range(-2,2)])
    t=abs(z)
    corr=np.where(t<=1,2/3-t*t+.5*t**3,(2-t)**3/6)
    integral=np.sum(np.tile(w/2,4)*corr*(d+z)**(-2-1j*q))
    return A/(2*L)*factor(2,q)*integral


def scans():
    data=[]
    check=[]
    stats=[]
    grids={n:roots_legendre(n) for n in (24,96,384,1536,4096)}
    delays=[]
    for n in HARMONICS:
        q=2*pi*n/L
        d=q/pi
        value=shift(d,q)
        phase=np.angle(value)%(2*pi)
        r=exp(phase/q)
        mu=abs(value)
        score=exp(-.5)*sin(mu)
        margin=score/2-.005
        count=ceil(2*log(100)/margin**2) if margin>0 else "unresolved"
        stats.append(dict(n=n,q=q,delay=d,width=r,shift=mu,relative_phase=phase,nominal_score=score,
                          threshold=score/2,margin=margin,per_setting=count,zero_gain_score=0.,
                          width_error_for_001=.001/(q*mu),lag_error_for_001=.001*L/(A*pi)))
        ds=np.geomspace(2.001,4*q,24001)
        v=np.abs(shift(ds,q))
        k=int(np.argmax(v))
        data.append(dict(n=n,q=q,fixed=abs(shift(3.,q)),at_pi=mu,peak=v[k],peak_delay=ds[k],
                  peak_scaled=v[k]*sqrt(q),pi_scaled=mu*sqrt(q),
                  pi_limit=(2*A/L)*sqrt(pi/2)*4/pi**2,late_scaled=abs(shift(3.,q))*q**2.5))
        for x in np.linspace(.3,1.65,180):
            delays.append(dict(n=n,d_over_q=x,scaled=abs(shift(x*q,q))*sqrt(q)))
        if n>128:continue
        for delay in (3.,6.,d):
            ref=shift(delay,q)
            for nodes,grid in grids.items():
                t=timecheck(delay,q,grid)
                check.append(dict(n=n,delay=delay,nodes=nodes,real=ref.real,imag=ref.imag,
                             time_real=t.real,time_imag=t.imag,abs_error=abs(ref-t)))
            assert abs(ref-t)<1.e-6
    save("echotail-data",data)
    save("echotail-checks",check)
    save("echotail-score",stats)
    save("echotail-delay",delays)


if __name__=="__main__":
    scans()
