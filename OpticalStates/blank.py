"""38C. Can the minimum over continuations be a universal coherent blank law?"""
import numpy as np
from math import atanh, pi, sqrt, log, exp, ceil
from scipy.integrate import quad
from scipy.signal import fftconvolve
from scipy.special import gamma
from scipy.stats import norm, binom
from common import save

MU=.15
ALPHA=.998
tol=dict(epsabs=3e-13,epsrel=3e-13)


def early(w,c):
    """Mellin prediction for the quarter turn of a unit future test."""
    return 2*w/sqrt(pi)*quad(lambda x:exp(-(w*x)**2)/(np.cosh(pi*x)**2+c*c/(1-c*c)),
                             0,12,**tol)[0]


def time_check(w,c,L,h):
    """Different calculation via Hilbert transform of a causal filter in physical time."""
    e=atanh(c)/pi
    r=np.arange(-round(L/h),round(L/h)+1)*h
    drive=np.exp(-.5*(r/w)**2)/sqrt(w*sqrt(pi))
    v=np.arange(-2*round(L/h),2*round(L/h)+1)*h
    kernel=(2*np.cosh(v/2))**(-1+1j*e)
    factor=-gamma(.5+1j*e)*gamma(1-1j*e)/(pi*sqrt(pi))
    out=factor*h*fftconvolve(drive*np.exp(.5j*e*r),kernel,mode="valid")
    return h*np.vdot(out,out).real


def weights(mu):
    # Exact Poisson probabilities in the four residue classes of occupation.
    y=exp(-mu)
    return np.array([(1+(-1)**k*y*y+2*y*np.cos(mu-k*pi/2))/4 for k in range(4)])


def bound(mu,alpha):
    p=weights(mu)
    v=exp(-mu)
    return (4*sqrt(v*p[2]*alpha*(1-alpha))+
            2*sqrt(max(0.,p[0]-v)*p[2])+2*sqrt(p[1]*p[3]))


def finite(mu,maximum,alpha):
    """Direct density matrices. Independent upper bound using a vacuum penalty."""
    def state(z):
        return exp(-mu/2)*np.cumprod(np.r_[1.+0j,z/np.sqrt(np.arange(1,maximum+1))])
    z=sqrt(mu)
    rho=[np.outer(a,a.conj()) for a in (state(z*ph) for ph in (1,-1,1j,-1j))]
    d=(rho[0]+rho[1]-rho[2]-rho[3])/2
    tail=1-np.trace(rho[0]).real
    d0=d.copy()
    d0[0,:]=0
    d0[:,0]=0
    no_dark=np.maximum(np.linalg.eigvalsh(d0),0).sum()
    C=np.linalg.norm(d[1:,0])
    penalty=C*sqrt(alpha/(1-alpha))
    d[0,0]+=penalty
    upper=np.maximum(np.linalg.eigvalsh(d),0).sum()-penalty*alpha
    return max(0.,tail),no_dark,C,upper


def homodyne(w,alpha,mu):
    # Blank if the individual past quadrature result lies within the vacuum window.
    mean=2*sqrt(mu*early(w,0.))
    cut=norm.ppf((1+alpha)/2)
    return alpha-(norm.cdf(cut-mean)-norm.cdf(-cut-mean))


def main():
    grid=[]
    for w,c in ((2.,.5),(1.,.5),(2.,.95),(2.,0.)):
        d=early(w,c)
        for L,h in ((8.,.1),(16.,.1),(32.,.1),(48.,.5),(48.,.25),(48.,.1),(48.,.05)):
            y=time_check(w,c,L,h)
            grid.append(dict(width=w,c=c,extent=L,log_step=h,mellin=d,time=y,error=y-d))
        assert abs(y-d)<1e-9
    save("blank-grid",grid)
    fock=[]
    for n in (2,3,4,6,8,12,20,32):
        tail,q0,C,u=finite(MU,n,ALPHA)
        fock.append(dict(max_photons=n,tail=tail,exact_zero_dark_limit=q0,
                         vacuum_column=C,penalized_upper=u,analytic_bound=bound(MU,ALPHA)))
    assert abs(q0-bound(MU,1.))<1e-9
    assert abs(q0+2*C*sqrt(ALPHA*(1-ALPHA))-bound(MU,ALPHA))<1e-9
    assert u<bound(MU,ALPHA)
    save("blank-fock",fock)
    data=[]
    for w,c in ((2.,.5),(1.,.5),(2.,.95),(2.,0.)):
        d=early(w,c)
        for a in (.998,.999,1.,.99,.95):
            for efficiency in (1.,.8,.5,.25,0.):
                law=a*(1-exp(-efficiency*MU*d))
                top=bound(MU,a)
                data.append(dict(width=w,c=c,alpha=a,efficiency=efficiency,
                                 phase_action=d,blank_first=a,blank_second=a-law,
                                 geometric_gap=law,quantum_upper=top,margin=(law-top)/2-.002))
    save("blank-data",data)
    rows=[]
    for score in np.linspace(0,.999,101):
        d=early(2.,score)
        rows.append(dict(score=score,predicted=ALPHA*(1-exp(-MU*d)),upper=bound(MU,ALPHA)))
    save("blank-score",rows)
    q=bound(MU,ALPHA)
    g=ALPHA*(1-exp(-MU*early(2.,.5)))
    m=(g-q)/2-.002
    # One-sided vacuum calibration with reserve for a .0001 absolute undercount.
    n0=50000
    k=max(j for j in range(110) if binom.cdf(j,n0,.0019)<=.002)
    test=dict(geometric_floor=g,quantum_ceiling=q,midpoint=(g+q)/2,
              systematic=.002,risk=.008,per_mixture=ceil(log(1/.008)/m**2),
              vacuum_launches=n0,max_nonblanks=k,vacuum_risk=binom.cdf(k,n0,.0019),
              pass_probability_at_nominal=binom.cdf(k,n0,.001))
    save("blank-test",[test])
    save("blank-controls",[dict(alpha=.999,homodyne_gap=homodyne(2.,.999,MU),
                                whole_mode_gap=0.,setting_dependent_gap=.999*(1-exp(-MU)),
                                proposed_gap=.999*(1-exp(-MU*early(2.,.5))))])


if __name__=="__main__":
    main()
