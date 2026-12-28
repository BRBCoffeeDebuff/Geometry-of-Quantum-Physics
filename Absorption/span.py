"""30E. Relative time from a flat band. Piecewise exact energy integration."""
from math import pi,cos,sin,sqrt,log,ceil,exp
import numpy as np
from scipy.integrate import quad
from common import save
from bands import readout

SEED=3000501
TOL=1.e-9
SPANS=(0.,.10,.25,.5,.17,.39,.51,.6,.75,1.)


def atoms(a,p,mixed=False):
    # Shift to the eligible total x above carrier 5. Endpoints have zero measure.
    e=np.unique(np.r_[a,1+a])
    good=bad=blank=analytic=0.
    for l,r in zip(e[:-1],e[1:]):
        x=(l+r)/2
        eligible=(a<x)&(x<1+a)
        b=a[eligible]
        w=p[eligible]
        if not len(w):
            continue
        X=np.sqrt(w[:,None])*np.exp(-2j*pi*np.outer(5+x-b,[0.,1.]))
        analytic+=(r-l)*(w.sum()-abs(w@np.exp(2j*pi*b)))
        if len(w)<2:
            blank+=(r-l)*w.sum()
            continue
        U=readout(X,True)
        for j in (0,1):
            rho=np.diag(w) if mixed else np.outer(X[:,j],X[:,j].conj())
            A=U[:,:len(w)]
            out=np.diag(A@rho@A.conj().T).real*(r-l)/2
            good+=out[-2+j]
            bad+=out[-1-j]
            blank+=out[:-2].sum()
    err=abs(analytic-good)
    assert abs(good+bad+blank-1)<TOL
    if mixed:
        assert abs(good-bad)<TOL
    else:
        assert max(err,bad)<TOL
    return good,bad,blank,err if not mixed else ""


def two(W):
    return (1-W)*(1-abs(cos(pi*W)))


def uniform(W):
    if W==0:
        return 0.
    edge=2*(1-cos(pi*W))/(pi**2*W)
    mid=(1-W)*sin(pi*W)/(pi*W)
    return 1-edge-mid


def dual(W,a):
    return ((W-a)*np.cos(2*pi*a)+a*np.cos(2*pi*(W-a))+
            (1-W)*np.cos(2*pi*(a-W/2)))


def grid():
    for W in SPANS:
        for tag in ("ends","unequal","erased","three","interior","cancel"):
            if tag=="cancel" and W<=.5:
                continue
            if W==0:
                a,p=np.zeros(1),np.ones(1)
            elif tag in ("three","cancel"):
                a=np.array([0,W/2,W])
                q=1/3 if tag=="three" else 1/(2*(1-cos(pi*W)))
                p=np.array([q,1-2*q,q])
            else:
                a=np.array([0,W if tag!="interior" else W*.6])
                p=np.array([.5,.5]) if tag!="unequal" else np.array([.2,.8])
            g,h,b,err=atoms(a,p,tag=="erased")
            if tag=="ends":
                assert abs(g-two(W))<TOL
            if tag=="cancel":
                assert abs(g-(1-W/(1-cos(pi*W))))<TOL
                if W<1:
                    assert g>.5
            if W<=.5 and tag!="erased":
                assert g<=two(W)+TOL
            yield dict(W=W,clock=tag,correct=g,wrong=h,blank=b,formula_error=err,
                       endpoint_success=two(W),continuous_uniform=uniform(W))


def audit():
    rng=np.random.default_rng(SEED)
    for W in SPANS[1:]:
        if W>.5:
            continue
        for i in range(30):
            a=np.sort(np.r_[0.,W,W*rng.random(i%11)])
            p=rng.dirichlet(np.ones(len(a)))
            g,_,_,err=atoms(a,p)
            bound=1-p@dual(W,a)
            assert g<=bound+TOL and bound<=two(W)+TOL
            yield dict(W=W,trial=i,count=len(a),correct=g,pointwise_bound=bound,
                       ceiling=two(W),check=err)


def continuous():
    for W in SPANS[1:]:
        # Continuous uniform initial clock. Integrate the conditional phasor sum by quadrature.
        def length(x):
            return min(x,W)-max(0.,x-1)
        def loss(x):
            return sin(pi*length(x))/(pi*W)
        ref=1-quad(loss,0,1+W,points=[W,1],epsabs=1.e-13)[0]
        assert abs(ref-uniform(W))<TOL
        for n in (4,8,16,32,64,128,256,512):
            a=W*(np.arange(n)+.5)/n
            e=np.unique(np.r_[a,a+1])
            x=(e[1:]+e[:-1])/2
            M=(x[:,None]>a)&(x[:,None]<a+1)
            approx=1-np.diff(e)@abs(M@np.exp(2j*pi*a))/n
            yield dict(W=W,n=n,uniform=ref,approx=approx,abs_error=abs(ref-approx))


def sample():
    # Independent score Y in [-4,1]. Hoeffding bounds on false positives and misses.
    p=4*two(.25)/3+.005
    q=two(.5)-.005
    n=ceil(25*(sqrt(log(100)/2)+sqrt(log(20)/2))**2/(q-p)**2)
    k=ceil(n*p+5*sqrt(n*log(100)/2))
    size=exp(-2*(k-n*p)**2/(25*n))
    miss=exp(-2*(n*q-k+1)**2/(25*n))
    assert size<=.01 and miss<=.05
    rng=np.random.default_rng(SEED+1)
    for name,W in (("quarter",.25),("half",.5)):
        # Example only. Ideal endpoint devices, no wrong reports. Not least favorable laws.
        obs=rng.binomial(n,two(W),50000)
        yield dict(case=name,n=n,cutoff=k,adverse_null=p,adverse_design=q,size_bound=size,
                   power_floor=1-miss,ideal_mean=two(W),replications=len(obs),
                   simulated_ideal_rejection=np.mean(obs>=k))


if __name__=="__main__":
    save("span-data",list(grid()))
    save("span-check",list(audit()))
    save("span-smooth",list(continuous()))
    save("span-cost",list(sample()))
