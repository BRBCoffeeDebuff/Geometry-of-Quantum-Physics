"""Common shifts of a translating pulse with a unique energy ground."""
from math import pi,exp,sqrt,ceil,log
import numpy as np
from scipy.integrate import quad
from common import save


def lift(x):
    return np.array([x,np.sin(pi*x)/pi,-2*np.sin(pi*x/2)**2/pi])/sqrt(2.)


def tent(x):
    return np.maximum(1-abs(x),0.)


def analytic(a):
    return a*a/3.+2*(1-np.sinc(a))/pi**2


def compare():
    rows=[]
    for a in (.125,.25,.375,.5,.625,.75,.875,1.,1.125,1.25,1.375,1.5,1.625,1.75,1.875,2.,2.25,2.5,2.75,3.):
        F=analytic(a)
        def cost(s):
            z=.53*np.cos(s*1.7)+.2*s
            return np.sum((lift(z+a*tent(s))-lift(z))**2)
        numeric=quad(cost,-1,1,points=[0],epsabs=1e-12,epsrel=1e-12)[0]
        assert abs(numeric-F)<1e-8
        rows.append(dict(a=a,ordinary=exp(-2*a*a/3),nonlinear=exp(-F),
                  four=exp(-4*analytic(a/2)),F=F,quadrature=numeric,error=abs(numeric-F)))
    save("pulse-data",rows)
    g=exp(-analytic(2))-exp(-4*analytic(1))
    tol=g/4-.005
    assert tol>0
    n=ceil(2*log(400)/tol**2)
    save("pulse-test",[dict(gap=g,threshold=g/2,bias=.005,tol=tol,n=n,
                             swaps=5*n,risk=4*exp(-n*tol**2/2))])


def squeeze():
    rows=[]
    for k in range(12):
        w=2.**(-k)
        for name,a,d in (("fixed_shape",sqrt(w),1.),("compressed",1.,w)):
            standard=2*a*a*d/3
            actual=d*analytic(a)
            # Relative squared distance of feature lift from its directional derivative.
            err=2*quad(lambda s:np.sum((lift(a*s)-np.array([a*s,a*s,0.])/sqrt(2.))**2),0,1)[0]*d
            rows.append(dict(kind=name,w=w,a=a,duration=d,norm=sqrt(standard),
                             F=actual,ratio=actual/standard,relative=sqrt(err/standard)))
    save("pulse-squeeze",rows)


def clock():
    rows=[]
    for B,n in [(8,k) for k in (16,32,64,128,256,512,1024)]+[
            (k,512) for k in (16,32,64,128,256,512)]:
        # Even FFT grid. Treat zero and Nyquist separately, projecting only negative frequencies.
        size=B*n
        s=(np.arange(size)-size//2)/n
        dt=.375
        x=lift(tent(s))
        y=lift(tent(s+dt))
        freq=2*pi*np.fft.fftfreq(size,d=1./n)
        def spectrum(x):
            return np.fft.fft(x,axis=-1)/sqrt(size*n)
        X,Y=spectrum(x),spectrum(y)
        active=(freq<0)&(freq>-pi*n)
        Z=sqrt(2.)*X[:,active]
        move=sqrt(2.)*Y[:,active]
        spec=np.sum(abs(Z)**2,axis=0)
        overlap=np.vdot(Z,move)
        wrong=Z*np.exp(-1j*freq[active]*dt)
        good=Z*np.exp(1j*freq[active]*dt)
        dc=np.linalg.norm(X[:,0])**2
        nyq=np.linalg.norm(X[:,size//2])**2
        real=np.sum(x*x)/n
        shift=np.sum((y-x)**2)/n
        err=abs(real-dc-nyq-spec.sum())
        assert err<1e-10 and np.linalg.norm(good-move)<1e-10
        assert abs(np.linalg.norm(Z-move)**2-shift)<1e-10
        rows.append(dict(box=B,n=n,real=real,mesh_error=abs(real-analytic(1.)),
                   moving=spec.sum(),dc=dc,nyquist=nyq,parseval=err,
                   clock=np.linalg.norm(good-move),reversed=np.linalg.norm(wrong-move),
                   phase=overlap.imag,energy=np.dot(-freq[active],spec),shift_cost=shift))
    save("pulse-clock",rows)


if __name__=="__main__":
    compare()
    squeeze()
    clock()
