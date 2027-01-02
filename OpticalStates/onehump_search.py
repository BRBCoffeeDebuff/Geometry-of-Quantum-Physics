"""53M. Floating point search for the witnesses. The certificate is independent."""
import numpy as np
from scipy.optimize import root


def wave(z,N):
    n=len(z)
    freq=np.zeros(N//2+1)
    freq[0]=-sum(z)
    freq[1:n+1]=z/2
    return np.fft.irfft(freq,n=N,norm="forward")


def quantities(z,N):
    u=wave(z,N)
    k=np.fft.fftfreq(N,1/N)
    x=np.exp(1j*u)
    h=np.fft.ifft(abs(k)*np.fft.fft(x))*x.conj()
    d=np.fft.ifft(1j*k*np.fft.fft(u)).real
    return x,h,d


def optimize(n,init=None):
    N=n*16
    k=np.arange(1,n+1)
    if init is None:
        z=-1/(k+.3*k*k)
        z*=.8/abs(z.sum())
        init=np.r_[.25,.6,.5*k*k*z]
    else:
        init=np.r_[init,np.full(n+2-len(init),init[-1])]
    def eq(y):
        lam,nu=y[:2]
        z=2*y[2:]/k**2
        x,h,_=quantities(z,N)
        r=np.fft.rfft(h.imag-nu*x.real*x.imag,norm="forward").real
        return np.r_[np.mean(x.imag**2)-.50001,.5*sum((k*z)**2)-.249995,
                     lam*y[2:]+r[1:n+1]-r[0]]
    res=root(eq,init,method="krylov",options=dict(fatol=1e-11,maxiter=120))
    y=res.x
    lam,nu=y[:2]
    z=2*y[2:]/k**2
    x,h,d=quantities(z,N)
    V=np.fft.rfft(h.real+lam*d*d-nu*x.imag**2,norm="forward").real
    assert res.success and max(abs(eq(y)))<1e-10
    return y,z,V


if __name__=="__main__":
    a=None
    for n in (32,64,128,256,512,1024,2048):
        a,z,V=optimize(n,a)
