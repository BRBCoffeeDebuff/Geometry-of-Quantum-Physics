"""Recover a positive-frequency boundary value and test what separated pulses miss."""
import numpy as np
from math import pi,log,sqrt,ceil,exp,sin
from scipy.integrate import quad
from common import save

A=4*log(2)/pi
shifts=np.arange(-2,3)
weights=np.array([1,-4,6,-4,1])


def continued(d,eps):
    z=eps+1j*(d+shifts)
    ell=np.log(np.where(z==0,1,z))
    return -sum(weights*z*z*ell)/(2*pi),sum(weights*z*ell)/pi


def current(d):
    # Analytic overlap of two piecewise constant fields and of the tent with
    # the other field. No continuation or positive-frequency formulas.
    prim=lambda x:max(0,1-abs(x))
    field=lambda x:1. if -1<x<0 else -1. if 0<x<1 else 0.
    points=sorted(set([-1.,0.,1.,d-1,d,d+1]))
    energy=sigma=0.
    for x,y in zip(points,points[1:]):
        u=.5*(x+y)
        energy+=(y-x)*field(u)*field(u-d)
        sigma+=(y-x)*prim(u)*field(u-d)
    return sigma,energy


def freq(d,power):
    # Direct Fourier quadrature plus separate oscillatory tails.
    low=quad(lambda k:k**power*np.sinc(k/(2*pi))**4*np.cos(d*k),0,1,
             epsabs=1e-12)[0]-1j*quad(lambda k:k**power*np.sinc(k/(2*pi))**4*np.sin(d*k),0,1,
             epsabs=1e-12)[0]
    v=low
    for j,b in zip(shifts,weights):
        x=d+j
        if x==0:
            v+=b/(3-power)
            continue
        def tail(kind):
            return quad(lambda u:u**(power-4),1.,np.inf,weight=kind,wvar=abs(x),
                        epsabs=1e-12,limlst=300)[0]
        v+=b*(tail('cos')-1j*np.sign(x)*tail('sin'))
    return v/pi


def cutoff(d,power,kmax):
    def gauss(n):
        x,w=np.polynomial.legendre.leggauss(n)
        m=max(1,kmax//2)
        k=kmax/(2*m)*(1+x[None,:]+2*np.arange(m)[:,None])
        return (kmax/(2*m)*w*(k**power*np.sinc(k/(2*pi))**4/np.pi)*np.exp(-1j*d*k)).sum()
    z=gauss(40)
    assert abs(z-gauss(24))<1e-9
    return z


def prob(imag):
    return .5*(1+sin(-2*imag/A))


def tests():
    main,reg,grid=[],[],[]
    for d in [-3.,-1.,-.5,0.,.25,.5,.75,1.,1.5,2.,2.25,2.5,3.,4.,6.]:
        H,E=continued(d,0.)
        f,g=freq(d,1),freq(d,2)
        sigma,e=current(d)
        err=max(abs(f-H),abs(g-E),abs(E.real-e),abs(H.imag+sigma))
        assert err<1e-9
        main.append(dict(delay=d,action_cross=H.real,imag=H.imag,local=sigma,
             energy_cross=E.real,extra_imag=E.imag,baseline=prob(H.imag),
             modified=prob(H.imag+E.imag),reverse=prob(-H.imag-E.imag),
             commutator=-2*H.imag/A,modified_angle=-2*(H.imag+E.imag)/A,
             kernel_check=err))
        for eps in [.5,.1,.01,.001,.0001,.00001,.000001,.0000001,.00000001]:
            h,u=continued(d,eps)
            reg.append(dict(delay=d,epsilon=eps,real=h.real,imag=h.imag,extra=u.imag,
                    pairing_error=abs(h-H),energy_error=abs(u-E)))
        if d in [0.,.5,2.,3.]:
            for kmax in [1,2,4,8,16,32,64,128,256,512,1024]:
                h,u=cutoff(d,1,kmax),cutoff(d,2,kmax)
                grid.append(dict(delay=d,cutoff=kmax,imag=h.imag,
                       extra=u.imag,baseline=prob(h.imag),modified=prob(h.imag+u.imag),
                       pairing_error=abs(h-H),energy_error=abs(u-E)))
    save('turning-data',main)
    save('turning-limit',reg)
    save('turning-band',grid)
    v=next(x for x in main if x['delay']==3.)
    d=abs(v['modified']-v['baseline'])
    assert d>2*.002
    save('turning-test',[dict(base=v['baseline'],energy=v['modified'],
        cut=(v['baseline']+v['modified'])/2,
        bias=.002,risk=.01,launches=ceil(log(100)/(2*(d/2-.002)**2)),
        simple_base=exp(-1),simple_energy=exp(-1-2/A))])


def failures():
    rows=[]
    for ell in [1.,.5,.25,.1,.05,.01,.001,.0001]:
        for width in [ell,1.,2.]:
            # Independent positive-frequency check for f=exp(-x^2/(2w^2)).
            H=quad(lambda u:2*u*np.exp(-u*u),0,12,epsabs=1e-12)[0]
            perturb=quad(lambda u:2*u**3*(ell/width)**2*np.exp(-u*u),0,12,epsabs=1e-12)[0]
            assert abs(H-1)+abs(perturb-(ell/width)**2)<1e-9
            rows.append(dict(length=ell,width=width,separated_error=6*ell**2/pi,
                             reference=H,alternative=H+perturb,
                             blank=exp(-H),other=exp(-H-perturb)))
    save('turning-stability',rows)
    rows=[]
    for center in [1.25,1.5,2.,3.,4.,6.]:
        for r in [0.,.25,1.,2.]:
            # Shift only the gap of two Euclidean labels; their Laplace profiles
            # remain, even at a purely imaginary translation.
            def base(k):
                return exp(-2*(center-1)*k)*np.expm1(-k)**4/k**3/pi
            real=quad(lambda k:base(k)*np.cos(k*r),0,np.inf,epsabs=1e-12)[0]
            imag=-quad(lambda k:base(k)*np.sin(k*r),0,np.inf,epsabs=1e-12)[0]
            v=continued(r,0.)[0]
            rows.append(dict(center=center,delay=r,shift_real=real,shift_imag=imag,
                             wave_real=v.real,wave_imag=v.imag))
    save('turning-shift',rows)


if __name__=='__main__':
    tests()
    failures()
