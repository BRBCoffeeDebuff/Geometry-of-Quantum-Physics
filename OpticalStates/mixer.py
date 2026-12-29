"""37V. Compare log-rate rotations to one-tone optima and finite average bounds."""
import math
import numpy as np
from scipy.integrate import quad
from scipy.linalg import qr, svdvals
from scipy.signal import fftconvolve
from common import save

pi=np.pi


def tone(n,omega,x,dx):
    """Real-time steady response of first-order filters to unit drive, then normalize."""
    k=np.exp(x)
    h=1/(k+1j*omega)
    for _ in range(n-1):
        h*=k/(k+1j*omega)
    return np.sqrt(2*n*dx*k*omega/pi)*h  # n=1,2 only


def rotate(y):
    """Compress the unitary discrete Hilbert transform to a finite grid, zero outside."""
    j=np.arange(1-len(y),len(y))
    d=np.zeros_like(j,dtype=float)
    odd=j%2!=0
    d[odd]=2/(pi*j[odd])
    return fftconvolve(y,d,mode="same")


def score(y,ky):
    return -np.vdot(y,ky).imag


def tuned(y,h):
    u,v=h.real,h.imag
    area=np.sqrt((u@u)*(v@v)-(v@u)**2)
    return (v*(u@y)-u*(v@y))/area


def finite(n,span,step,dx=.25,pad=36):
    """Optimize *mean* score by trace duality on the sampled responses."""
    logs=np.arange(-span,span+step/2,step)
    x=np.arange(-span-pad,span+pad+dx/2,dx)
    h=tone(n,np.exp(logs)[None,:],x[:,None],dx)
    m=len(logs)
    R=qr(np.hstack([h.real,h.imag]),mode="r",check_finite=False)[0][:2*m]
    half=R[:,m:]@R[:,:m].T/m
    a=half-half.T
    return m,svdvals(a,check_finite=False).sum()


def moments(n):
    def density(t):
        return np.exp(pi*t)/np.cosh(pi*t)**2*(1 if n==1 else 2*(.25+t*t))
    lo=quad(density,-35,0,epsabs=1e-13,epsrel=1e-13)[0]
    hi=quad(density,0,35,epsabs=1e-13,epsrel=1e-13)[0]
    return lo,hi


def main():
    # Catalan's constant by an independent integral.
    G=quad(lambda z: np.arctan(z)/z,0,1,epsabs=1e-13)[0]
    results,grid,bounds=[],[],[]
    for n in (1,2):
        c=2/pi if n==1 else 1/pi+16*G/pi**3
        opt=np.sqrt(1-(2*n/((2*n-1)*pi))**2)
        lo,hi=moments(n)
        assert abs(hi-lo-c)<1e-9 and abs(lo+hi-1)<1e-9
        for dx,L in [(1,64),(.5,64),(.25,64),(.125,64),
                     (.125,4),(.125,8),(.125,16),(.125,32)]:
            x=np.arange(-L,L+dx/2,dx)
            f=tone(n,1.,x,dx)
            for w in (1/16,1,16):
                h=tone(n,w,x,dx)
                y=rotate(h)
                result=score(h,y)
                ideal=score(h,tuned(h,h))
                fixed=score(h,tuned(h,f))
                grid.append(dict(stages=n,dx=dx,half_extent=L,omega=w,
                                 norm2=np.vdot(h,h).real,log_rotation=result,error=result-c,
                                 tuned_here=ideal,tuned_at_one=fixed))
                if dx==.125 and L==64:
                    assert max(abs(result-c),abs(ideal-opt),abs(score(h,-y)+c),
                               abs(score(h,-1j*h)-1),abs(score(h,0*h)))<1e-9
                    results.append(dict(stages=n,omega=w,negative=lo,positive=hi,
                                        uniform=c,grid=result,single=opt,fixed=fixed,
                                        zero=score(h,0*h),reversed=score(h,-y),
                                        temporal=score(h,-1j*h)))
        for L in (0,1,2,4,8,16,32,64):
            for step in (1.,.5):
                m,avg=finite(n,L,step)
                assert c-1e-8<=avg<=opt+1e-8
                bounds.append(dict(stages=n,log_half_interval=L,spacing=step,
                                   tones=m,optimum_mean=avg,excess_over_uniform=avg-c))
    save("mixer-data",results)
    save("mixer-grid",grid)
    save("mixer-prior",bounds)
    p=(1+results[1]["uniform"])/2
    margin=(1-p)/2-.005
    save("mixer-test",[dict(bank=p,temporal=1.,midpoint=(1+p)/2,bias=.005,risk=.01,
                            launches=math.ceil(math.log(100)/(2*margin**2)))])


if __name__=="__main__":
    main()
