"""38E. Energy of an incident unit template and vacuum probability at a clock cut."""
from math import pi,log,exp,sqrt,ceil,atanh
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import roots_legendre,spherical_jn,logsumexp
from common import save


def log_floor(B):
    # y = atanh(r). Work directly with -log((1-tanh(y))/2).
    y=brentq(lambda s: s*np.tanh(s)-pi*B/4,0.,pi*B/4+2)
    return -np.logaddexp(0.,2*y)


def spectral(N,n):
    # Physical Fourier integral through z=omega/2=N*pi, with and without exact tail.
    nodes,w=roots_legendre(n)
    z=pi*(np.arange(N)[:,None]+(nodes+1)/2)
    i=[pi/2*np.sum((spherical_jn(k,z)**2/z)@w) for k in (1,2)]
    j=spherical_jn(np.arange(3),N*pi)
    t1=(j[0]**2+j[1]**2)/4
    t2=(j[1]**2+j[2]**2+2*t1)/6
    return 30/pi*i[0],7.5/pi*i[1],30/pi*(i[0]+t1),7.5/pi*(i[1]+t2)


def primary():
    # Hilbert integral in the clock coordinate, then an independent interval spectrum.
    def value(t):
        return sqrt(30)/pi*(t*(1-t)*log(t/(1-t))+t-.5)
    r2=2*quad(lambda t:value(t)**2,0.,.5,epsabs=1e-13,epsrel=1e-13)[0]
    def rho(z):
        return 15*pi/4*((z*z+.25)/np.cosh(pi*z))**2
    def moment(fun):
        return 2*quad(lambda z:rho(z)*fun(z),0,12,epsabs=1e-13,epsrel=1e-13)[0]
    rlog=moment(lambda z:np.tanh(pi*z)**2)
    gen=moment(lambda z:z*np.tanh(pi*z))
    assert abs(moment(lambda z:1)-1)<1e-10 and abs(r2-rlog)<1e-10
    assert abs(r2-(1/3+2.5/pi**2))<1e-10
    data=[]
    for order in (2,4,8,16,32):
        for N in (2,8,32,128,512):
            a,b,E,F=spectral(N,order)
            data.append(dict(order=order,periods=N,raw_energy=a,raw_center=b,
                       energy=E,center=F,generator=gen,residual=E/4-F-gen,
                       overlap_squared_clock=r2,overlap_squared_interval=rlog))
    assert max(abs(E-7.5/pi),abs(F-.625/pi),abs(E/4-F-gen))<1e-8
    save("budget-grid",data)
    r=sqrt(r2)
    rows=[]
    for L in (.25,1.,5.):
        rows.append(dict(length=L,mean_omega=E/L,budget=E,centered_moment=L*F,
                    generator=gen,best_r=r,unit_dark=(1-r)/2,
                    floor=exp(log_floor(E)),using_center=exp(log_floor(E-4*F)),
                    wrong_full_mode=0.))
    save("budget-data",rows)
    cap=2.5
    p=.97*exp(log_floor(cap))
    h=p-.001
    n=ceil(log(.01)/np.log1p(-h))
    assert E<cap and (1-h)**n<=.01<(1-h)**(n-1)
    save("budget-test",[dict(cap=cap,sensitivity=.97,bound=p,systematic=.001,
          after_bias=h,launches=n,zero_probability=(1-h)**n,
          actual_best_at_sensitivity=.97*(1-r)/2)])


def pair(k,sig,n=500):
    # U: normalized cosine/sine under a Gaussian envelope in logit time.
    # Evaluate the small missing overlap without subtracting two numbers near one.
    nodes,w=roots_legendre(n)
    x=12*nodes-min(pi/sig,sig*k)
    y=k+x/sig
    lm=logsumexp(np.log(w*24/sqrt(pi))-x*x-np.logaddexp(0.,2*pi*y))
    log_d=-2*(sig*k)**2
    a=sqrt(-np.expm1(log_d))
    lp=lm+np.log1p(-exp(log_d-lm)/(1+a))-log(2*a)
    # Exact Fourier transform of the ordinary logit profile 2 cosh(x/2) U(x).
    def freq(z):
        return 2*exp(sig*sig/8)*np.exp(-z*z/2)*np.cos(sig*z/2)
    lo=max(-k*sig,-12.)
    x=lo+(12-lo)*(nodes+1)/2
    y=k+x/sig
    wt=(12-lo)/2*w*y/np.tanh(pi*y)/sqrt(pi)
    g,h=freq(x),freq(x+2*k*sig)
    energies=[wt@(g+side*h)**2/(1+side*exp(log_d/2)) for side in (1,-1)]
    B=max(energies)
    return dict(carrier=k,width=sig,cos_energy=energies[0],sin_energy=energies[1],
                cap=B,log_dark=lp,log_floor=log_floor(B),rate=-lp/B,limit=pi/2)


def clock(k,sig,N,pad):
    # Entirely separate physical Fourier calculation. No interval multipliers.
    t=(np.arange(N)+.5)/N
    x=np.log(t/(1-t))
    env=np.exp(-.5*(x/sig)**2)/np.sqrt(t*(1-t))
    n=N*pad
    u,v=(env*f(k*x) for f in (np.cos,np.sin))
    u=u/np.linalg.norm(u)
    v=v/np.linalg.norm(v)
    w=2*pi*np.fft.fftfreq(n,d=1/N)
    a,b=np.fft.fft(u,n)/sqrt(n),np.fft.fft(v,n)/sqrt(n)
    r=np.vdot(b,-1j*np.sign(w)*a).real
    return np.abs(w)@abs(a)**2,np.abs(w)@abs(b)**2,(1-r)/2


def main():
    primary()
    pairs=[]
    for k in (1.,2.,4.,8.,16.,32.,64.,128.,256.,512.,1024.,2048.,4096.):
        for s in (1.,k**(-.25)):
            a,b=pair(k,s),pair(k,s,900)
            assert abs(a["log_dark"]-b["log_dark"])<1e-8
            assert abs(a["cap"]-b["cap"])<1e-7
            assert a["log_dark"]>=a["log_floor"]
            pairs.append(a)
    save("budget-pairs",pairs)
    grid=[]
    extrapolated=[]
    for k in (1.,2.,4.):
        s=k**(-.25)
        h=pair(k,s)
        for N,pad in ((32,16),(128,16),(512,16),(1024,4),(1024,16),
                      (1024,64),(1024,256),(1024,1024)):
            A,B,d=clock(k,s,N,pad)
            grid.append(dict(k=k,samples=N,padding=pad,cos_energy=A,sin_energy=B,
                        cos_error=A-h["cos_energy"],sin_error=B-h["sin_energy"],
                        dark=d,dark_error=d-exp(h["log_dark"])))
        errors=[(16*grid[-1][key]-grid[-2][key])/15
                for key in ("cos_error","sin_error","dark_error")]
        extrapolated.append(dict(k=k,coarse_pad=256,fine_pad=1024,
                           cos_error=errors[0],sin_error=errors[1],dark_error=errors[2]))
        assert max(abs(x) for x in errors)<1e-8
    save("budget-extrapolated",extrapolated)
    save("budget-clock",grid)
    save("budget-curve",[dict(cap=B,unit_floor=exp(log_floor(B)))
                         for B in np.linspace(2,12,201)])


if __name__=="__main__":
    main()
