"""38B. Explicit real test pair, inverse filter and finite-duration closure."""
from math import atanh, pi, sqrt, cosh, ceil, log
import numpy as np
from scipy.integrate import quad
from scipy.signal import fftconvolve
from common import save

A=4*log(2)/pi
tol=dict(epsrel=3e-12,epsabs=3e-13)


def shape(p,t):
    return 1-4*t+(.25*25+p.imag**2)*t*t/2


def pre(p,t):
    return t**p/(sqrt(pi)*p)*(1-4*t/(p+1)+(6.25+p.imag**2)*t*t/((p+1)*(p+2)))


def rule(count):
    x,w=np.polynomial.legendre.leggauss(count)
    return (x+1)/2,w/2


def future(p,x,offset=0.,nodes=12):
    """Inverse continuation on t=1+x. Integrate on a log scale in lag u."""
    x=np.asarray(x,float)
    assert np.all(x>0)
    q,w=rule(nodes)
    s=(4*(np.arange(24)[:,None]+q)).ravel()
    u=np.exp(-s)
    w=4*np.tile(w,24)*np.exp(-p*s)
    offset_weight=u*w
    w=w*shape(p,1-u)
    c=cosh(pi*p.imag)/pi
    out=np.empty(x.size,complex)
    for i in range(0,x.size,1024):
        d=x.ravel()[i:i+1024]
        # For short lags use the vanishing moment instead of subtracting it numerically.
        r=1/(u[None,:]+d[:,None])
        z=np.where(d<1,-d*(r@w),r@(w*u))
        if offset:
            z+=offset*(r@offset_weight)
        out[i:i+d.size]=-c*d**(-p)*z
    return out.reshape(x.shape)


def inverse_check(p,x):
    # Integrate the known trajectory and the inverse drive independently on both sides.
    q,w=rule(192)
    earlier=(w*shape(p,q))@((1+x-q)**(p-1))
    a,b=q**8,(1-q)**8
    y=x*a/(a+b)
    dy=8*x*q**7*(1-q)**7/(a+b)**2
    later=(w*dy*(x*b/(a+b))**(p-1))@future(p,y,nodes=24)
    return abs(earlier+later)/sqrt(pi)


def energy(p):
    # x=e^s on future. End tails vanish as exp(s) on the left and exp(-2s) on the right.
    q,w=rule(12)
    x=np.exp((np.arange(-34,20)[:,None]+q).ravel())
    ahead=(np.tile(w,54)*x)@(abs(future(p,x,nodes=24))**2)
    past=quad(lambda t:shape(p,t)**2,0,1,**tol)[0]
    return past,ahead


def experiment(p,R,n):
    # Cell-average the complete drives on [0,R], then force exact zero DC on [R,2R].
    q,w=rule(4)
    t=(np.arange(n)[:,None]+q)/n
    x=(np.arange((R-1)*n)[:,None]+q)/n
    v=np.r_[shape(p,t)@w,future(p,x)@w]
    missing=-v.sum()/n
    z=np.r_[v,np.full(R*n,missing/R)]
    assert abs(z.sum()/n)<1e-12
    # Direct retarded convolution on a time grid. Each kernel bin integrated exactly.
    ages=np.arange(8*R*n+1)/n
    h=np.zeros_like(ages,dtype=complex)
    h[1:]=ages[1:]**p/(sqrt(pi)*p)
    out=fftconvolve(z,np.diff(h))[:len(ages)-1]
    solo=fftconvolve(z.real,np.diff(h))[:len(ages)-1]
    solo_excess=(abs(solo[n:])**2).sum()/n
    step=abs(out)**2/n
    first=step[:n].sum()
    residual=step[n:R*n].sum()
    extra=step[R*n:].sum()
    moment=(abs(z)@(ages[:len(z)]+.5/n))/n
    tail=abs(p-1)**2*moment**2/(2*pi*(6*R)**2)
    return dict(R=R,samples_per_unit=n,prefix=first,preclosure_residual=residual,
                measured_excess=extra,late_tail_bound=tail,closure_real=missing.real/R,
                closure_imag=missing.imag/R,unbalanced_DC=abs(missing),
                energy=(abs(z)**2).sum()/n,without_companion=solo_excess)


def main():
    rows,checks=[],[]
    for c in (0.,.5,.95,-.95,.99):
        p=.5+1j*atanh(c)/pi
        end=quad(lambda u: (8*u**(8*p-1)*shape(p,1-u**8)).real,0,1,**tol)[0]
        imag=quad(lambda u: (8*u**(8*p-1)*shape(p,1-u**8)).imag,0,1,**tol)[0]
        assert abs(end+1j*imag)<1e-9 and abs(pre(p,1))<1e-9
        early=quad(lambda t:abs(pre(p,t))**2,0,1,**tol)[0]
        delay=quad(lambda t:abs(pre(p,t))**2,0,.5,**tol)[0]
        past,after=energy(p)
        rows.append(dict(c=c,eta=p.imag,quadratic=(6.25+p.imag**2)/2,
                         end_magnitude=abs(end+1j*imag)/sqrt(pi),action=early,
                         delay_action=delay,past_energy=past,future_energy=after))
        for x in (.01,.1,1.,3.,7.):
            err=inverse_check(p,x)
            checks.append(dict(c=c,age=x,remaining=err))
            assert err<1e-9
    save("partner-data",rows)
    save("partner-inverse",checks)
    q=rows[2]
    p=.5+1j*q["eta"]
    signal=[]
    for t in np.linspace(0,4,401):
        y=complex(shape(p,t)) if t<=1 else future(p,t-1,nodes=24).item()
        signal.append(dict(time=t,first=y.real,second=y.imag,
                           paired_magnitude=abs(pre(p,t)) if t<=1 else 0.))
    save("partner-drives",signal)
    costs=[]
    for offset in (0.,.01,1.):
        # Offset of 1 has the same leading endpoint coefficient as a flat unit first lobe.
        theory=abs(cosh(pi*p.imag)/(pi*p)*offset)**2
        for e in range(1,19):
            x=10.**(-e)
            val=future(p,x,offset,nodes=24).item()
            costs.append(dict(offset=offset,lag=x,scaled_power=x*abs(val)**2,
                              asymptotic=theory))
        assert abs(costs[-1]["scaled_power"]-theory)<1e-8
    save("partner-edge",costs)
    grid=[experiment(p,r,n) for r in (2,4,8,16,32) for n in (32,128,512)]
    save("partner-grid",grid)
    a,b=q["action"]/A,q["delay_action"]/A
    margin=(a-b)/2-.005
    save("partner-test",[dict(first=a,delay=b,midpoint=(a+b)/2,bias=.005,risk=.01,
                              launches=ceil(log(100)/(2*margin*margin)) if margin>0 and a<=1
                              else "unresolved")])


if __name__=="__main__":
    main()
