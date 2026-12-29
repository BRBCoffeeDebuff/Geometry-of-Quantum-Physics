"""42R. Two bounded Weyl scores on the invariant chord process."""
from math import pi,cos,log,log10,exp,sqrt,sin,ceil,atan
from scipy.special import jv,sici
from scipy.integrate import quad
import numpy as np
from common import save

B=1/sqrt(2)
ETA=.96
PHASE=.01
BIAS=.005


def endpoint(a,b,n):
    # Trapezoidal rule on the ordered two-angle torus. Shift the second
    # grid by half a cell to avoid the removable diagonal.
    t=2*pi*np.arange(n)/n
    s=t+pi/n
    diff=np.cos(t[:,None])-np.cos(s[None,:])
    K=np.sin((t[:,None]-s[None,:])/2)
    return exp(-pi/a**2*np.mean((np.sin(a*b*diff/2)/K)**2))


def modes(a,b,n):
    k=np.arange(1,n+1)
    return exp(-2*pi/a**2*(k@jv(k,a*b)**2))


def observed(a,eta):
    return modes(a,B*sqrt(eta),120)*exp(-.5*pi*B**2*(1-eta))


def threshold():
    quantum=sqrt((1+sin(PHASE))/2)
    pair=observed(6.,ETA)
    margin=(pair-quantum)/2-BIAS
    assert margin>0
    n=ceil(2*log(100)/margin**2)
    save("pairweyl-test",[dict(eta=ETA,angle_error=PHASE,systematic=BIAS,quantum_bound=quantum,
                alternative=pair,vacuum=exp(-pi*B**2/2),threshold=(quantum+pair)/2,
                margin=margin,sufficient=n)])
    return n


def grid():
    rows=[]
    for a in (1.,2.,4.,6.,8.,12.):
        for n in (4,8,16,32,64,128,256):
            e=endpoint(a,B,n)
            f=modes(a,B,n)
            rows.append(dict(size=a,n=n,endpoint=e,series=f,delta=e-f,
                          overlap_sum=2*e*e,rms_lower=exp(-pi*B/(a*sqrt(2)))))
        assert abs(e-f)<1.e-6
    save("pairweyl-data",rows)
    rows=[]
    for a in (1.,2.,4.,6.,8.,12.):
        for eta in (0.,.25,.5,.75,.8,.85,.9,.95,.96,.98,1.):
            c=observed(a,eta)
            rows.append(dict(size=a,eta=eta,mean=c,sum_squares=2*c*c,
                            excess=c-sqrt((1+sin(PHASE))/2)-2*BIAS))
    save("pairweyl-loss",rows)


def cap():
    # Energy of a uniform phase turn, its support rescaled to (0,1).
    si,ci=sici(2*pi)
    exact=2/pi*(2*pi*si+np.euler_gamma+log(2*pi)-ci)
    val=4/pi*quad(lambda t:sin(pi*t)**2*(1+t)/t**2,0,1,epsabs=1.e-13)[0]
    assert abs(exact-val)<1.e-12
    rows=[]
    for kappa in (1.,.5,.1):
        for a in (1.,2.,4.,6.,8.,12.):
            # log R = 2*pi*(a/8kappa)^2 * exp(4*energy/a^2) * 1.01.
            lower=exp(-2*exact/a**2)
            logR=1.01*2*pi*(a/(8*kappa))**2/lower**2
            upper=2*pi*(a/(8*kappa))**2/logR
            rows.append(dict(kappa=kappa,a=a,turn=exact,integral=val,lower=lower,
                       log10_R=logR/log(10),max_cost=upper,
                       guaranteed_excess=lower**2-upper))
    save("pairweyl-cap",rows)
    save("pairweyl-gate",[dict(R=R,cosine_error=sqrt(8*B**2*(1+1/sqrt(3)))/R,
                  half_phase_error=4*B**2/(3*R**3)) for R in (8,32,128,512,1024,4096)])


def samples(n):
    rng=np.random.default_rng(4213)
    rows=[]
    for size in (n,150000):
        for law,U in (("quantum_vacuum",0),("pairs",100),("pairs",1000),("pairs",4000)):
            choice=rng.integers(2,size=size)
            if U:
                y=np.zeros(size)
                for j in range(0,size,5000):
                    m=min(size-j,5000)
                    k=rng.poisson(U/36.,m)
                    ids=np.repeat(np.arange(m),k)
                    u=rng.uniform(0,U,len(ids))
                    angle=rng.uniform(0,2*pi,len(ids))
                    amp=12*B*np.cos(angle+choice[j+ids]*pi/2)/np.sqrt(1+u*u)
                    y[j:j+m]=np.bincount(ids,amp,minlength=m)
                z=sqrt(ETA)*y+sqrt(1-ETA)*B*sqrt(pi)*rng.normal(size=size)
                logch=quad(lambda t:(jv(0,12*B*sqrt(ETA)/sqrt(1+t*t))-1)/36,0,U,
                           epsabs=1.e-12,epsrel=1.e-12)[0]
                exact=exp(logch-.5*pi*B**2*(1-ETA))
                full=observed(6.,ETA)
                loss=B**2*ETA*atan(1/U)
            else:
                z=B*sqrt(pi)*rng.normal(size=size)
                exact=full=exp(-pi*B**2/2)
                loss=0.
            x=np.cos(z)
            se=x.std(ddof=1)/sqrt(size)
            rows.append(dict(law=law,U=U,trials=size,observed=x.mean(),se=se,expected=exact,
                        z=(x.mean()-exact)/se,full=full,truncation=exact-full,upper=loss))
    save("pairweyl-sampling",rows)


if __name__=="__main__":
    grid()
    cap()
    samples(threshold())
