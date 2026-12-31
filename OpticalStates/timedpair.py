"""40W. Finite-window two-counter guarantees after a passive high-pass cascade."""
from fractions import Fraction as F
from math import pi,sqrt,ceil,exp,log
import numpy as np
from scipy.integrate import quad
from octaves import partitions,quadrature
from common import save

KAPPA=.004
THETA=pi/12
LOW=.999
WIDTH=.002
W=200000


def transfer(k):
    return (k/(k+1j*KAPPA))**2


def arch(E):
    t=(E-LOW)/WIDTH
    return sqrt(2/WIDTH)*np.sin(pi*t),sqrt(2/WIDTH)*pi/WIDTH*np.cos(pi*t)


def mask_derivatives(u,v,K):
    factor=np.ones(np.broadcast(u,v).shape,complex)
    dp=np.zeros_like(u)
    dq=np.zeros_like(v)
    for j in range(-K,K+1):
        b=2.**j*np.exp(1j*THETA)
        m=(u-b)*(v+b.conjugate())
        factor*=m/m.conj()
        dp+=2*b.imag/abs(u-b)**2
        dq+=2*b.imag/abs(v+b)**2
    return factor,dp,dq


def inelastic(E,k,p,q,K):
    # Derivative as k changes with the two spectator momenta p,q held fixed.
    f,df=arch(E)
    u,dx,_=mask_derivatives(p+k,q,K)
    v,_,dy=mask_derivatives(p,q+k,K)
    w=transfer(k)/np.sqrt(k*E)
    amplitude=w*(u-v)*f
    derivative=w*((df+f*(1.5/k-2/(k+1j*KAPPA)-.5/E))*(u-v)+1j*f*(dx*u-dy*v))
    return amplitude,derivative


def resolved(m,J,h,K):
    # E, z=k/E, r=p/(E-k). The joint volume is E^2(1-z).
    r,a=partitions(m,J)
    z=r[:,None]
    x,b=quadrature(h)
    total=0.
    mean=0.
    elastic=0.
    mass=0.
    for E,wt in zip(LOW+WIDTH*x,b*WIDTH):
        k=z*E
        p=(E-k)*r
        q=(E-k)*(1-r)
        B,dB=inelastic(E,k,p,q,K)
        jac=E**2*(1-z)
        total+=wt*(a@(abs(dB)**2*jac)@a)
        mean+=wt*(a@(abs(B)**2*jac)@a)
        A,U,V=mask_derivatives(E*r,E*(1-r),K)
        da=a@(1j*A*(r*U+(1-r)*V))
        av=a@A
        f,df=arch(E)
        dv=transfer(E)*(df*av+f*(da+av*(2/E-2/(E+1j*KAPPA))))
        elastic+=wt*abs(dv)**2
        mass+=wt*abs(transfer(E)*av*f)**2
    return dict(nodes=m,depth=J,totals=h,resonances=K,one=mass,pair_mean=mean,
                one_time2=elastic,pair_time2=total,clip=(total+elastic)/W**2)


def window_estimates():
    rows=[]
    for m,J,h,K in [(4,10,6,22),(6,10,6,22),(8,10,6,22),(6,6,6,22),
                       (6,14,6,22),(6,10,2,22),(6,10,10,22),(6,10,6,32),
                       (9,15,8,36)]:
        rows.append(resolved(m,J,h,K))
    save("timedpair-data",rows)


def fft_check():
    rows=[]
    for name,p,q in [("whole",0.,0.),("middle",.2,.25),("red",.61,.38)]:
        u,w=quadrature(120)
        E=LOW+u*WIDTH
        k=E-p-q
        if name=="whole":
            f,df=arch(E)
            base=f*transfer(E)
            der=transfer(E)*(df+f*(2/k-2/(k+1j*KAPPA)))
        else:
            base,der=inelastic(E,k,np.full_like(E,p),np.full_like(E,q),48)
        norm=WIDTH*w@abs(base)**2
        moment=WIDTH*w@abs(der)**2
        for n,pad in [(64,8),(512,8),(4096,8),(16384,4),(16384,12),(65536,4)]:
            x=LOW+WIDTH*np.arange(n)/n
            if name=="whole":
                A=arch(x)[0]*transfer(x)
            else:
                A=inelastic(x,x-p-q,np.full_like(x,p),np.full_like(x,q),48)[0]
            dx=WIDTH/n
            times=np.fft.fftfreq(n*pad,dx)*2*pi
            intensity=abs(np.fft.fft(A,n*pad))**2*dx/(n*pad)
            second=times**2@intensity
            rows.append(dict(case=name,p=p,q=q,n=n,pad=pad,mass=norm,fft_mass=intensity.sum(),
                derivative=moment,time=second,error=abs(second/moment-1),
                clipped=intensity[abs(times)>W].sum(),clipped_double=intensity[abs(times)>2*W].sum()))
    save("timedpair-grid",rows)
    return rows


def impulse():
    rows=[]
    for k in [0.,.001,.004,.02,.07]:
        def kernel(t):
            return (t-2)*exp(-t)
        real=1+quad(kernel,0,np.inf,weight="cos",wvar=k/KAPPA,epsabs=1.e-12)[0]
        imag=quad(kernel,0,np.inf,weight="sin",wvar=k/KAPPA,epsabs=1.e-12)[0]
        expected=transfer(k)
        assert abs(real+1j*imag-expected)<1.e-9
        rows.append(dict(k=k,real=real,imag=imag,power=abs(expected)**2,
                    error=abs(real+1j*imag-expected),wrong_sign=abs(real-1j*imag-expected)))
    save("timedpair-impulse",rows)


def controls():
    # Whole excitation, including a change of input phase origin.
    rows=[]
    for kind in ["sine","square"]:
        n=32768
        pad=16
        E=LOW+WIDTH*np.arange(n)/n
        dx=WIDTH/n
        a=transfer(E)*(arch(E)[0] if kind=="sine" else np.ones(n)/sqrt(WIDTH))
        time=np.fft.fftfreq(n*pad,dx)*2*pi
        for delay in [0,2*W]:
            intensity=abs(np.fft.fft(a*np.exp(1j*delay*E),n*pad))**2*dx/(n*pad)
            for half in [W/2,W,W*2,4*W,8*W]:
                inside=abs(time)<=half
                rows.append(dict(shape=kind,delay=delay,half=half,seen=intensity[inside].sum(),
                     missed=intensity[~inside].sum(),partial_time2=time[inside]**2@intensity[inside]))
    save("timedpair-controls",rows)


def decision():
    assert F(1571)*F(236,100)*2+58*177<17800
    assert 17800**2+1600**2<18000**2
    p=F(667778,10**6)*(F(4,5)*F(25,26)**2)**2/2
    rows=[]
    for half in range(20000,500001,2000):
        clip=F(18000**2,half**2)
        rows.append(dict(half=half,infinite=float(p),clipping=float(clip),floor=float(max(0,p-clip))))
    save("timedpair-curve",rows)
    target=((p-F(18000**2,W**2))*10**6).__floor__()/1.e6
    assert target>.15
    h=target/2
    bias=.005
    slack=h-bias
    n=ceil(log(100)/(2*slack**2))
    save("timedpair-test",[dict(W=W,threshold=h,rate=target,n=n,bias=bias,count=int(n*h)+1,
             error=exp(-2*n*slack**2),previous=exp(-2*(n-1)*slack**2))])


if __name__=="__main__":
    decision()
    impulse()
    controls()
    checks=fft_check()
    window_estimates()
    assert max(r['error'] for r in checks if r['n']==65536)<1.e-5
