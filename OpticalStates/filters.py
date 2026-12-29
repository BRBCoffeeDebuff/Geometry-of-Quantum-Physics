"""38D. Two-window geometry, vacuum response, and a held-out phase comparison."""
from math import ceil, exp, log, pi, sqrt
import numpy as np
from scipy.special import roots_legendre, eval_laguerre
from scipy.integrate import quad
from scipy.stats import norm
from common import save


def pulses(t):
    return sqrt(2)*np.sin(pi*t), -sqrt(2)*np.sin(2*pi*t)


def time(n):
    # Exchange t and s to remove the Cauchy singularity. Fill the removable diagonal.
    t, w = roots_legendre(n)
    t = (t+1)/2
    w = w/2
    u, v = pulses(t)
    du, dv = sqrt(2)*pi*np.cos(pi*t), -2*sqrt(2)*pi*np.cos(2*pi*t)
    diff = np.subtract.outer(t,t)
    np.fill_diagonal(diff, 1)
    integrand = (np.outer(v,u)-np.outer(u,v))/diff
    np.fill_diagonal(integrand,dv*u-du*v)
    return w@integrand@w/(2*pi)


def spectrum(omega,k):
    def interval(x):
        return np.exp(-.5j*x)*np.sinc(x/(2*pi))
    return (interval(omega-k*pi)-interval(omega+k*pi))/(1j*sqrt(2))


def frequency(periods,n):
    x, w = roots_legendre(n)
    omega = pi*(2*np.arange(periods)[:,None]+1+x)
    a,b = spectrum(omega,1), -spectrum(omega,2)
    return np.sum((1j*a.conj()*b).real@w)


def best(k):
    # Squared leakage through both edges in a fixed window, via the logit transform.
    def f(x):
        y = exp(-.5*(x-k)**2)+exp(-.5*(x+k)**2)
        return y*y/(np.cosh(pi*x)**2*sqrt(pi)*(1+exp(-k*k)))
    lost = quad(f,0,k+12,epsabs=1e-15,epsrel=1e-13)[0]
    dark = lost/(2*(1+sqrt(1-lost)))
    return dict(carrier=k,missing_norm_squared=lost,best_r=sqrt(1-lost),
                minimum_nonblank=dark)


def law(r,lam,R2):
    return (1-lam*(1-r)/2)*exp(-lam*R2)


def thermal(r,lam,R2,n):
    # Direct displaced thermal number probabilities. No probability renormalization.
    b = (1-r)/(2*r)
    d = R2/r
    j = np.arange(n+1)
    p = (exp(-d/(1+b))/(1+b))*(b/(1+b))**j*eval_laguerre(j,-d/(b*(1+b)))
    s = (2-lam*(1+r))/(2-lam*(1-r))
    return p@(s**j), max(0.,1-p.sum())


def main():
    r = time(64)
    grid = []
    for n in (2,4,8,12,16,24,32,64):
        for k in (2,8,32,128,512):
            a,b = time(n), frequency(k,n)
            grid.append(dict(order=n,periods=k,time=a,frequency=b,difference=b-a))
    assert abs(b-r)<1e-9 and 0<r<1
    save("filters-grid",grid)
    rows=[]
    for lam in (1.,.5,0.):
        for phi in np.linspace(0.,90.,91):
            theta = np.radians(phi)
            R2 = np.cos(theta)**2+r**2*np.sin(theta)**2
            y = law(r,lam,R2)
            rows.append(dict(phase_degrees=phi,sensitivity=lam,overlap=r,
                             projected=R2,blank=y,whole_mode=law(r,lam,1.),
                             vacuum=law(r,lam,0.)))
    save("filters-data",rows)
    check = []
    for angle in (0,45,90):
        for lam in (1.,.5,0.):
            z = np.radians(angle)
            R2 = np.cos(z)**2+r*r*np.sin(z)**2
            for n in (2,4,8,16,32,64):
                p,tail = thermal(r,lam,R2,n)
                y = law(r,lam,R2)
                check.append(dict(angle=angle,sensitivity=lam,cutoff=n,
                                  tail=tail,number_sum=p,analytic=y,error=p-y))
            assert abs(p-y)<1e-9 and tail<1e-9
    save("filters-number",check)
    controls = []
    for lam in (0.,.5,1.):
        for x in (0.,.3,1.,2.):
            y = sqrt(1-lam/2)*exp(-lam*x*x)
            z = quad(lambda t: norm.pdf(t-2*x)*exp(-.5*lam*t*t/(2-lam)),
                     -16,16,epsabs=1e-13,epsrel=1e-13)[0]
            controls.append(dict(sensitivity=lam,amplitude=x,single=y,integrated=z,
                                 two_commuting=y*y,flat_best=law(1/sqrt(3),lam,0.),
                                 full_pair=law(1.,lam,0.),sine_pair=law(r,lam,0.)))
            assert abs(y-z)<1e-9
    # Direct time integral for the flat filter, no use of the logit spectrum.
    flat = quad(lambda x: (log(x/(1-x))/pi)**2,0.,.5,epsabs=1e-12,epsrel=1e-12)[0]*2
    assert abs(flat-1/3)<1e-9
    save("filters-controls",controls)
    save("filters-window",[best(k) for k in np.arange(0.,5.01,.05)])
    contrast = law(r,1.,r*r)-law(r,1.,1.)
    margin = contrast/2-.005
    assert margin>0
    save("filters-test",[dict(overlap=r,blank_vacuum=law(r,1.,0.),direct=law(r,1.,1.),
        turned=law(r,1.,r*r),held_out=law(r,1.,(1+r*r)/2),contrast=contrast,
        midpoint=contrast/2,systematic=.005,one_sided=.005,per_group=ceil(log(200)/margin**2))])


if __name__=="__main__":
    main()
