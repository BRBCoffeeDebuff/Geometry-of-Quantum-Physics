"""Positive-frequency spectra with a common finite stretch of clock distances."""
from math import pi, exp, sin, atanh, ceil, log
import numpy as np
from scipy.integrate import quad
from scipy.interpolate import BSpline
from scipy.special import roots_legendre
from common import save

SPL = BSpline.basis_element(np.arange(7))
Z = 33*pi/20
PRIMARY = .85


def bell(t):
    return float(SPL(3*t+3)/.55) if abs(t)<1. else 0.


def knots(f):
    return sum(quad(f, i/3,(i+1)/3,epsabs=1e-13,epsrel=1e-13)[0] for i in range(-3,3))


def moment(a,t=0):
    return knots(lambda u:bell(u)/((a+u)**2-t*t))


B = moment(2)/moment(3)


def phase(t,coeff):
    return -2*t/pi*(moment(2,t)-coeff*moment(3,t))/(1+coeff)


def pv(t):
    if abs(t)>1.0001:
        return knots(lambda u:bell(u)/(t-u))/pi
    # Subtract the value at the pole. Also handles the exact knots by splitting.
    at = bell(t)
    extra = at*log(abs((1+t)/(1-t))) if abs(t)<1 else 0.
    def integrand(u):
        return (bell(u)-at)/(t-u) if t!=u else -3*SPL.derivative()(3*t+3)/.55
    return (knots(integrand)+extra)/pi


def analytic(t,coeff=B):
    def shift(f):
        return ((f(t+2)+f(t-2))-coeff*(f(t+3)+f(t-3)))/(2*(1+coeff))
    c,s = bell(t),pv(t)
    dc,ds = shift(bell),shift(pv)
    if abs(t)<1:
        assert abs(2*ds-phase(t,coeff))<1e-11
    return np.array([c+dc,c-dc,s+ds,s-ds])


def spectra(omega,coeff):
    g = np.sinc(omega/(6*pi))**6/Z
    h = (np.cos(2*omega)-coeff*np.cos(3*omega))/(1+coeff)
    return np.stack([g*(1+h),g*(1-h)])


def quadrature(N,points,ts,coeff=B):
    nodes,ws = roots_legendre(points)
    w = (np.arange(N)[:,None]+(nodes+1)/2).ravel()
    mass = spectra(w,coeff)*np.tile(ws/2,N)
    assert np.min(mass)>=0
    p = mass@np.stack([np.ones_like(w),w,w**2]).T
    z = mass@np.exp(1j*np.outer(w,ts))
    return p,np.vstack((z.real,z.imag)).T


def outcomes(t,v):
    c,d,s,r = v
    p,q = .5+.5*exp(c-1)*sin(s),.5+.5*exp(d-1)*sin(r)
    return dict(t=t,first_sq=2*(1-c),second_sq=2*(1-d),first_phase=s,second_phase=r,
                phase_gap=r-s,plus_first=p,plus_second=q,contrast=q-p)


def main():
    test = np.array([0.,.1,.25,.5,.75,PRIMARY,.95,1.,1.25,1.5,2.,2.5,3.,4.,5.])
    data,check,bounds,controls = [],[],[],[]
    exact = np.array([analytic(t) for t in test])
    for t,v in zip(test,exact):
        data.append(outcomes(t,v))
    save("span-data",data)
    for N in (12,24,48,96,192,384,768,1536):
        for k in (4,8,16):
            p,v = quadrature(N,k,test)
            j = list(test).index(PRIMARY)
            check.append(dict(cut=N,order=k,first_mass=p[0,0],second_mass=p[1,0],
                              first_energy=p[0,1],second_energy=p[1,1],
                              first_second_moment=p[0,2],second_second_moment=p[1,2],
                              max_square_gap_inside=2*max(abs(v[test<=1,0]-v[test<=1,1])),
                              max_complex_component_error=np.max(abs(v-exact)),
                              gap_error=abs(v[j,3]-v[j,2]-exact[j,3]+exact[j,2]),
                              tail_mass_bound=2*6**6/(5*Z*N**5),
                              tail_energy_bound=2*6**6/(4*Z*N**4)))
    assert max(abs(p[:,0]-1))<1e-10 and abs(p[0,1]-p[1,1])<1e-9
    assert np.max(abs(v-exact))<1e-10
    save("span-grid",check)
    for b in (0.,B,B+.01):
        p,v = quadrature(768,12,[PRIMARY],b)
        slope = 2/pi*(moment(2)-b*moment(3))/(1+b)
        assert abs(p[1,1]-p[0,1]-slope)<1e-9
        controls.append(dict(coefficient=b,first_energy=p[0,1],second_energy=p[1,1],
                             gap_slope=slope,**outcomes(PRIMARY,v[0])))
        for t in (.001,.01,.025,.05,.1,.25,.5,.75,.85,.95):
            gap = -phase(t,b)
            bound = 4/pi*(atanh(t)-t)
            assert abs(gap-t*slope)<=bound+1e-14
            bounds.append(dict(coefficient=b,delay=t,gap=gap,linear_term=t*slope,
                               residual_per_cube=(gap-t*slope)/t**3,bound=bound))
    save("span-controls",controls)
    save("span-bounds",bounds)
    save("span-spectrum",[dict(omega=w,first=a,second=b) for w,(a,b) in
                          ((w,spectra(w,B)) for w in np.arange(1501)/100)])
    times = np.arange(501)/100
    _,v = quadrature(384,10,times)
    save("span-curve",[outcomes(t,z) for t,z in zip(times,v)])
    gap = next(r['contrast'] for r in data if r['t']==PRIMARY)
    margin = abs(gap)/2-.0001
    assert margin>0
    save("span-test",[dict(t=PRIMARY,contrast=gap,threshold=abs(gap)/2,bias=.0001,
                           two_sided_risk=.01,miss_risk=.01,per_wave=ceil(log(200)/margin**2))])


if __name__=="__main__":
    main()
