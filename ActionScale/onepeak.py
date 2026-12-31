"""One continuous action coordinate with two evaluation times."""
from math import log,pi,sqrt
import numpy as np
from scipy.integrate import quad
from scipy.linalg import solve_toeplitz,matmul_toeplitz
from common import save
from tent import field,knots,energy,spectral,design,analytic
from overlap import covariance

b=sqrt(1.5)
t=np.array([-1.,0.,1.])
c=b*np.array([1.,-2.,1.])
E=6*log(2)/pi
d=(4*log(2)-1)/pi


def mode(T,length,h):
    n=round(length/h)-1
    x=T-h*np.arange(n,0,-1)
    # Triangle test against the signed field. Twice integrating a square root
    # gives (4/15) times the shifted 5/2 power.
    def F(u):
        return (4/15)*np.maximum(u[:,None]-t,0.)**2.5@c
    r=(2/sqrt(pi))*(F(x+h)-2*F(x)+F(x-h))/h
    k=covariance(n)
    ans=solve_toeplitz(k,r)
    u=matmul_toeplitz(k,ans,workers=1)
    assert max(abs(u-r))<1e-9
    ans=ans/sqrt(ans@u)
    mu=ans@r
    # Its frequency numerator is the integral of the squared slope.
    freq=np.diff(np.r_[0.,ans,0.])@np.diff(np.r_[0.,ans,0.])/h
    scale=sqrt(.5) if T==0 else 1.
    rel=mu/scale
    assert 0<=rel<=1.+1e-9
    return dict(deadline=T,span=length,h=h,n=n,response=rel,
                information=rel**2,finite_frequency=freq,passes=rel>=.993),x,r,ans


def main():
    numeric=3/pi*quad(lambda x:quad(lambda y:(1-x)*(1-y)/(x+y),0.,1.,
                     epsabs=1e-11,epsrel=1e-11,limit=300)[0],0.,1.,
                     epsabs=1e-11,epsrel=1e-11,limit=300)[0]
    played,tail=energy(t,c)
    peak=max(abs(field(t,t,c)))
    assert max(abs(numeric-d),abs(played-E),abs(spectral(t,c)-E))<1e-5
    available=design(d)
    save("onepeak-data",[dict(**available,energy=E,playback=played,peak=peak,
                     tail_after_12=tail/E,d_integral=numeric,source_pass=E<=8 and peak<=6,
                     classical_min=.993,quantum_max_report=available["threshold"])])
    rows=[]
    for m in (2,4,8,16,32,64,128,256,1024,4096):
        a=1/m
        s,j=knots(a)
        e=spectral(s,j)
        val,_=energy(s,j)
        assert abs(val-e)<1e-5
        # q_a = (q-q(. /a))/(1-a). Compute action and energy of the difference.
        dist2=a   # exact squared action distance by the tent identity
        def diff(x):
            r=b*min(x/a,(1-x)/(1-a))
            return 2*(r-b*(1-x))**2
        actual=quad(diff,0,1,points=[a])[0]
        assert abs(actual-dist2)<1e-10
        # Full physical-field mismatch by the same spectral difference norm.
        residual=spectral(np.r_[s,t],np.r_[j,-c])
        rows.append(dict(inverse_a=m,action_diff=actual,exact_distance_squared=dist2,
                         energy=e,playback=val,energy_limit=2*E,
                         energy_diff=residual,peak=max(abs(field(s,s,j))),overlap=analytic(a)))
    save("onepeak-notch",rows)
    table=[]
    weights=[]
    for T in (0.,1.):
        variants=[(L,1/32) for L in (4,8,16,32,64)]
        variants+=[(64,1/r) for r in (4,8,16,64,128)]
        for L,h in variants:
            row,x,r,ans=mode(T,L,h)
            table.append(row)
            if L==64 and h==1/64:
                weights.extend(dict(deadline=T,time=y,response=z,weight=w)
                       for y,z,w in zip(x,r,ans))
    save("onepeak-meter",table)
    save("onepeak-weights",weights)
    # Put the two finite smears on a common time lattice. The covariance is
    # the symmetrized one. The commutator divided by 2i is integral eta_1 eta_2'.
    h=1/64
    f=np.zeros((2,65*64+1))
    for dct in weights:
        f[int(dct["deadline"]),round((dct["time"]+64)/h)]=dct["weight"]
    a,beta=f
    sym=(a[1:]+a[:-1])@np.diff(beta)/2
    corr=a@matmul_toeplitz(covariance(len(a)),beta,workers=1)
    weaker=min(r["response"] for r in table if r["span"]==64 and r["h"]==h)
    save("onepeak-joint",[dict(commutator_over_2i=sym,correlation=corr,
           quantum_threshold=available["threshold"],classical_finite=weaker,
           classical_lower=weaker-.007,separation=weaker-.007-available["threshold"])])
    signal=[]
    for x in np.arange(-1.,4.001,1/512):
        signal.append(dict(time=x,q=b*max(0,1-abs(x)),field=field(x,t,c)))
    save("onepeak-wave",signal)


if __name__=="__main__":
    main()
