"""Pulse comparison with stationary effects. Preserve the vacuum atom explicitly."""
from math import exp,log,sqrt,ceil,factorial
import numpy as np
from scipy.stats import poisson
from scipy.special import roots_legendre
from scipy.integrate import quad_vec
from common import save

P0=exp(-1.)
CUT=32.
K=17


def kernel(t):
    return np.exp(-1+4/(2+1j*t)**2)


def floor(t):
    return P0+abs(kernel(t)-P0)**2/(1-P0)


def density(x):
    # Excludes the vacuum. Gamma(2j,2) mixed with Poisson(1).
    z=2*x
    a=2*z*np.exp(-1-z)
    p=a.copy()
    for j in range(1,K):
        a=a*z*z/((j+1)*2*j*(2*j+1))
        p+=a
    return p


def cdf(x,t):
    # Cumulative continuous cross-measure. The singular mass is omitted.
    x=np.asarray(x)
    z=(2+1j*t)*x
    term=np.exp(-z)
    tail=term.copy()
    result=np.zeros_like(term)
    for j in range(1,K+1):
        term=term*z/(2*j-1)
        tail+=term
        result+=P0/factorial(j)*(2/(2+1j*t))**(2*j)*(1-tail)
        term=term*z/(2*j)
        tail+=term
    return result


def score(p,a):
    return abs(a)**2/np.maximum(p,1e-14)


def leg(n,width):
    s,w=roots_legendre(n)
    return .5*width*(s+1),.5*width*w


def continuous(W,t,n):
    s,w=leg(n,W)
    h=P0+cdf(s,0.).real
    a=P0+cdf(s,t)
    # Split at W, since the density of shifted vacuum ends there.
    out=w@score(h,a)
    s,w=leg(n,CUT)
    h=(cdf(s+W,0.)-cdf(s,0.)).real
    a=cdf(s+W,t)-cdf(s,t)
    return (out+w@score(h,a))/W


def comb(W,t,m,n):
    # m+1 point masses, including both ends. Integrate separately in each cell.
    step=W/m
    s,w=leg(n,step)
    v=int(np.ceil(CUT/step))
    x=s[:,None]+step*np.arange(v)
    F=density(x)
    def add(A):
        a=np.cumsum(np.pad(A,((0,0),(0,m))),axis=1)
        a[:,m+1:]-=a[:,:-m-1].copy()
        return a
    p=add(F)
    a=add(F*np.exp(-1j*t*x))
    total=w@p.sum(axis=1)/(m+1)
    return P0+w@score(p,a).sum(axis=1)/(m+1),P0+total


def binned(W,t,m,bins):
    # Deliberately relax invariance. Combine distinct total energies inside each bin.
    step=W/m/bins
    x=np.arange(1+int(np.ceil(CUT/step)))*step
    p=np.diff(cdf(x,0.).real)
    a=np.diff(cdf(x,t))
    p[0]+=P0
    a[0]+=P0
    def add(A):
        out=np.zeros(len(A)+bins*m,dtype=A.dtype)
        for k in range(m+1):
            out[k*bins:k*bins+len(A)]+=A
        return out/(m+1)
    return sum(score(add(p),add(a)))


def independent(W,t,n):
    # Directly integrate f(E) and f(E) exp(-itE) in each moving window.
    # Adaptive outer integration with fixed-order inner quadrature, no CDF.
    y,w=leg(n,1.)
    def integrand(s):
        lo=max(0.,s-W)
        hi=min(CUT,s)
        x=lo+(hi-lo)*y
        p=w*density(x)*(hi-lo)
        atom=P0*int(s<W)
        a=np.sum(p*np.exp(-1j*t*x))+atom
        return score(np.sum(p)+atom,a)/W
    val,err=quad_vec(integrand,0.,W+CUT,points=[W,CUT],epsabs=1e-11,epsrel=1e-11)
    return float(val),err


def study():
    rows=[]
    grids=[]
    for W in (2.,8.,32.,128.):
        for t in (0.,1.):
            for n in (8,16,32,64,128):
                a=continuous(W,t,n)
                grids.append(dict(W=W,t=t,n=n,continuous=a))
            for div in (1,2,4,8,16,32,64):
                m=int(W*div)
                coarse=comb(W,t,m,8)[0]
                small=comb(W,t,m,16)[0]
                b,norm=comb(W,t,m,32)
                assert abs(norm-1)<1e-9 and abs(small-b)<1e-8
                assert b>=floor(t)-1e-9 and a>=abs(kernel(t))**2-1e-9
                if t==0:
                    assert max(abs(a-1),abs(b-1))<1e-8
                rows.append(dict(W=W,t=t,mean=W/2,step=1/div,teeth=m+1,continuous=a,
                           comb=b,ideal=abs(kernel(t))**2,singular_floor=floor(t),
                           coarse_err=abs(coarse-b),comb_step_err=abs(small-b),normalization=norm))
    save("energyref-data",rows)
    save("energyref-grid",grids)
    rows=[]
    for W in (2.,8.,32.,128.):
        ref=continuous(W,1.,128)
        for n in (24,48,96):
            val,err=independent(W,1.,n)
            rows.append(dict(W=W,n=n,window=val,outer_est=err,reference=ref,err=abs(ref-val)))
        assert abs(val-ref)<1e-6
    save("energyref-check",rows)
    rows=[]
    for step in (1.,.25,.0625):
        m=int(32/step)
        for n in (1,2,4,8,16,32,64):
            rows.append(dict(spacing=step,bins=n,width=step/n,
                      grouped=binned(32.,1.,m,n),exact=comb(32.,1.,m,32)[0]))
    save("energyref-bin",rows)
    rows=[]
    for W in (8.,32.,128.):
        for j in range(513):
            s=W*j/512
            h=P0+cdf(s,0.).real
            a=P0+cdf(s,1.)
            rows.append(dict(W=W,s=s,x=j/512,mass=h/W,
                             conditional=abs(a/h)**2))
    save("energyref-window",rows)


def widths():
    rows=[]
    k=kernel(1.)
    M=2*P0*(1-P0)
    for loss in (0.,.01,.05):
        for width in (0.,.001,.005,.01,.02,.05,.1,.2,.5,1.):
            weight=min(.5,P0+M*width)
            top=max(0.,P0*(1-loss)*abs(1-k)-(1+abs(k))*M*width)
            p=abs(k)**2+top**2/(weight*(1-weight))
            tolerant=(sqrt(p)-sqrt(.001))**2
            rows.append(dict(missing=loss,width=width,perfect=p,
                             tolerant=tolerant,cut=tolerant-.02))
            if loss==width==0:
                assert abs(p-floor(1.))<1e-12
    save("energyref-width",rows)


def design():
    delta=.001
    limit=(sqrt(floor(1.))-sqrt(delta))**2
    margin=.015
    n=ceil(log(200)/(2*margin**2))
    nc=ceil(log(.005)/log(1-delta))
    save("energyref-test",[dict(ideal=abs(kernel(1.))**2,atom=P0,floor=floor(1.),
          delta=delta,limit=limit,systematic=.005,cut=limit-margin-.005,shifted=n,true=nc,
          risk=exp(-2*n*margin**2)+(1-delta)**nc,signal_tail=exp(3-CUT),mix_tail=poisson.sf(K,1.))])


if __name__=="__main__":
    study()
    widths()
    design()
