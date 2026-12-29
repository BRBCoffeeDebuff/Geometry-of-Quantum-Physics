"""37W. A deadline inequality and an asymptotically accurate causal family."""
from math import comb,ceil,log,pi,sqrt
import numpy as np
from scipy.integrate import quad
from scipy.special import loggamma, gammainc
from common import save

A=4*log(2)/pi
tol=dict(epsabs=3e-13,epsrel=3e-13)


def prefix(x):
    """Magnitude on negative time -x of the Hilbert turn of a future polynomial."""
    if x>8:
        h=sum((-1)**j/x**(j+1)/((j+2)*(j+3)) for j in range(18))
    else:
        h=.5+x-x*(1+x)*np.log1p(1/x)
    return sqrt(30)/pi*h


def spectrum(w):
    return 15/pi/((w*w+2.25)*(w*w+6.25)*np.cosh(pi*w)**2)


def loss(n,M):
    """Negative Mellin mass, via log gamma on the lower tail."""
    def value(t):
        z=2*(loggamma(n-.5+1j*t).real-loggamma(n-.5))
        return 4*M*np.exp(z)/(1+np.exp(2*pi*t))
    return quad(value,0,12,**tol)[0]


def sampled(n,M,dx,L):
    """Independent normalized log-rate response, zero-extended discrete rotation."""
    from scipy.signal import fftconvolve
    # Restrict high orders to the converged time test. Moderate orders compare FFT.
    x=np.arange(-L,L+dx/2,dx)
    k=np.exp(x)
    h=np.sqrt(2*dx*k/(pi*M))/(k+1j)*(k/(k+1j))**(n-1)
    j=np.arange(1-len(h),len(h))
    d=np.zeros_like(j,dtype=float)
    odd=j%2!=0
    d[odd]=2/(pi*j[odd])
    return -np.vdot(h,fftconvolve(h,d,"same")).imag


def step(n,M):
    """Integrate the squared response to a step over the full rate range."""
    # z = n/k. Split the narrow transition around z=1 for high order.
    f=lambda z:gammainc(n,n/z)**2
    x=6/sqrt(n)
    points=sorted(set([0.,max(0.,1-x),1.,1+x,10.]))
    v=sum(quad(f,a,b,**tol)[0] for a,b in zip(points,points[1:]))
    return (v+quad(f,points[-1],np.inf,**tol)[0])/(pi*M*n)


def tilted(c,r):
    return 1. if r>=c*c else (c*np.sqrt(r)+np.sqrt((1-r)*(1-c*c)))**2


def main():
    direct=quad(lambda x:prefix(x)**2,0,np.inf,**tol)[0]
    alt=2*quad(spectrum,0,15,**tol)[0]
    assert abs(direct-alt)<1e-9
    rows=[]
    for limit in (.5,1,2,4,16,64,256,1024,4096):
        # Integrate from the far end to infinity instead of dropping the long tail.
        tail=quad(lambda x:prefix(x)**2,limit,np.inf,**tol)[0]
        rows.append(dict(horizon=limit,full=direct,via_mellin=alt,
                         past_omitted=tail,omitted_norm=sqrt(tail),retained=direct-tail))
    save("deadline-tail",rows)
    rows,grid=[],[]
    for n in (1,2,4,7,16,32,64,100,128,256,512,1024,4096):
        M=comb(2*n-2,n-1)/4**(n-1)
        s=loss(n,M)
        c=1-s
        exact=(2*log(2) if n==1 else (1-M)/(n-1))/(pi*M)
        via=step(n,M)
        assert abs(exact-via)<1e-9
        rows.append(dict(stages=n,phase=c,deficit=s,step=exact,step_integral=via,
                         first_fraction=exact/A,scaled_deficit=s*sqrt(n),
                         scaled_step=exact*sqrt(n),example_cap=1-c*c))
        if n<=256:
            for dx,L in ((.05,12),(.05,32),(.05,64),(.025,64),(.0125,64),(.00625,64)):
                test=sampled(n,M,dx,L)
                grid.append(dict(stages=n,step=dx,log_range=L,grid=test,error=test-c))
            assert abs(test-c)<1e-9
    save("deadline-data",rows)
    save("deadline-grid",grid)
    cap=tilted(.99,0.)
    ref=direct/2
    gap=(ref-cap)/2-.005
    save("deadline-test",[dict(min_score=.99,upper_bound=cap,analytic_reference=ref,
                               midpoint=(cap+ref)/2,bias=.005,risk=.01,
                               launches=ceil(log(100)/(2*gap*gap)) if gap>0 else "unresolved")])
    rows=[]
    for c in (.9,.95,.98,.99,.995,1.):
        for r in (0.,1e-6,1e-4,.001,.005,.01,.05):
            ub=tilted(c,r)
            rows.append(dict(certified_score=c,future_past_fraction=r,upper_bound=ub,
                             analytic_reference=ref,margin=(ref-ub)/2-.005))
    save("deadline-leak",rows)


if __name__=="__main__":
    main()
