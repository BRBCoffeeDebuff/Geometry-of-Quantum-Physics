"""38H. Uniform binary error when the vacuum calibration is fixed."""
from math import exp,log,sqrt,ceil,pi,sinh
import numpy as np
from scipy.special import ndtr,ndtri
from scipy.optimize import minimize_scalar,brentq
from scipy.integrate import quad
from scipy.stats import poisson
from binary import fit,endpoints
from memory import loss
from common import save

ALPHA=1/sqrt(2)
PROBE=.04


def lower(x,gamma):
    # Minimum achievable blank on the sign mixture of accessible representatives.
    return np.exp(-x)*np.maximum(0.,sqrt(gamma)-sqrt(2*(1-gamma))*np.sinh(x/2))**2


def classical(e,delta):
    d,*_=fit(e,1.,1.,ALPHA)
    anchored=ALPHA*(-np.expm1(-e))-delta
    return max(d,anchored)


def sweep(e,delta):
    gamma=ALPHA-delta
    def gap(x):
        return lower(x,gamma)-endpoints(e,1.,1.,ALPHA,x)[0]
    xs=np.linspace(0,1,1025)
    i=np.argmax(gap(xs))
    opt=minimize_scalar(lambda x:-gap(x),bounds=(xs[max(i-1,0)],xs[min(i+1,1024)]),
                        method="bounded",options=dict(xatol=1e-14))
    x=max([0.,opt.x,1.],key=gap)
    p,q=endpoints(e,1.,1.,ALPHA,PROBE)
    return dict(missing=e,tolerance=delta,unconstrained=fit(e,1.,1.,ALPHA)[0],
                invisible=ALPHA*(-np.expm1(-e))-delta,classical=classical(e,delta),
                target_at_probe=p,minimum_at_probe=lower(PROBE,gamma),
                probe_error_bound=gap(PROBE),scan_x=x,scan_bound=gap(x),
                quantum_lower=max(gap(x),classical(e,delta)))


def fock(x,gamma,n):
    # No renormalization. Optimize the Lagrange multiplier of the vacuum constraint.
    z=sqrt(x)
    kets=[exp(-x/2)*np.cumprod(np.r_[1.,s*z/np.sqrt(np.arange(1,n+1))]) for s in (-1.,1.)]
    rho=sum(np.outer(v,v) for v in kets)/2
    def dual(t):
        f=rho.copy()
        f[0,0]-=t
        return t*gamma+np.minimum(0.,np.linalg.eigvalsh(f)).sum()
    opt=minimize_scalar(lambda t:-dual(t),bounds=(0.,3.),method="bounded",
                        options=dict(xatol=1e-13))
    tail=poisson.sf(n,x)
    return dict(x=x,vacuum=gamma,cutoff=n,tail=tail,tail_allowance=2*sqrt(tail),
                penalty=opt.x,minimum=-opt.fun,analytic=lower(x,gamma),
                error=-opt.fun-lower(x,gamma))


def homodyne(x,c,C):
    z=2*np.sqrt(x)
    return ndtr(c-z)-ndtr(-c-z)+ndtr(z-C)+ndtr(-z-C)


def thresholds(C,gamma):
    return ndtri((1+gamma)/2-ndtr(-C)),C


def halo(e,gamma):
    # Two active alternatives. Check both globally on a separate mesh later.
    def peaks(C):
        c,_=thresholds(C,gamma)
        def diff(x,j):
            lo,hi=endpoints(e,1.,1.,ALPHA,x)
            val=homodyne(x,c,C)
            return (val-lo,hi-val)[j]
        def peak(j):
            opt=minimize_scalar(lambda t:-diff(t,j),bounds=((0,.25),(.25,1.))[j],
                                method="bounded",options=dict(xatol=1.e-14))
            return opt.x,-opt.fun
        return peak(0),peak(1)
    def eq(C):
        a,b=peaks(C)
        return a[1]-b[1]
    c,C=thresholds(brentq(eq,2.5,3.25,xtol=1e-14),gamma)
    (u,r),(v,s)=peaks(C)
    def lr(x,y):
        return exp(-2*x)*np.cosh(2*sqrt(x)*y)
    k=(lr(u,C)-lr(u,c))/(lr(v,C)-lr(v,c))
    eta=lr(u,c)-k*lr(v,c)
    assert 0<u<v<1 and k>0 and eta>0 and 1-k<eta
    dual=(r+k*s)/(1+k)
    return dict(vacuum=gamma,inner=c,outer=C,first=u,second=v,
                weight=k,constant=eta,dual_lower=dual,positive=r,negative=s)


def checks(e,row):
    c,C=row["inner"],row["outer"]
    gamma=row["vacuum"]
    grid=[]
    for n in (32,128,512,2048,8192,32768,65536):
        x=np.sin(np.linspace(0,pi/2,n+1))**2
        lo,hi=endpoints(e,1.,1.,ALPHA,x)
        def worst(pred):
            return max(np.max(pred-lo),np.max(hi-pred))
        val=worst(homodyne(x,c,C))
        central=worst(homodyne(x,ndtri((1+gamma)/2),np.inf))
        unmodified=worst(gamma*np.exp(-x))
        # Interpolation error using a bound on the second angular derivative.
        extra=(10+3*ALPHA)*(pi/(2*n))**2/8
        grid.append(dict(vacuum=gamma,steps=n,lower=row["dual_lower"],
                     grid_worst=val,allowance=extra,upper=val+extra,
                     central_only=central,visible_gaussian=unmodified))
    assert -1e-12<val+extra-row["dual_lower"]<1e-8
    for t in (0.,PROBE,row["first"],row["second"],1.):
        pdf=lambda y:exp(-.5*(y-2*sqrt(t))**2)/sqrt(2*pi)
        check=1-quad(pdf,-C,-c)[0]-quad(pdf,c,C)[0]
        assert abs(check-homodyne(t,c,C))<1.e-10
    return grid


def calibration(e):
    # Fixed probe only. Keep vacuum certification separate.
    delta=.002
    gamma=ALPHA-delta
    p=endpoints(e,1.,1.,ALPHA,PROBE)[0]
    floor=lower(PROBE,gamma)
    ceiling=p+classical(e,0.)
    margin=(floor-ceiling)/2-.002
    assert margin>0
    n=ceil(log(1/.008)/(2*margin**2))
    # Acceptance .0006, systematic .0002, remaining concentration margin .0012.
    r=delta-.0002-.0006
    n0=ceil(log(2/.002)/(2*r*r))
    save("anchor-test",[dict(probe=PROBE,target=p,classical_error=classical(e,0.),
             ceiling=ceiling,quantum_floor=floor,threshold=(floor+ceiling)/2,
             signal_bias=.002,launches=n,signal_risk=exp(-2*n*margin**2),
             calibration_half_width=.0006,vacuum_bias=.0002,vacuum_launches=n0,
             certification_risk=2*exp(-2*n0*r*r))])


def main():
    data=[]
    for L in (1.,1.5,2.,4.,8.,16.,32.,64.):
        H=loss(L,256,512)
        for shape,e in zip(("arch","odd"),H.diagonal()):
            for delta in (0.,.002,.01,.04):
                data.append(dict(length=L,shape=shape,**sweep(e,delta)))
    save("anchor-data",data)
    e=data[0]["missing"]
    # Independent exact sine-series evaluation at unit length.
    assert abs(e-(1-3968/(675*pi*pi)))<1.e-10
    f=[]
    for gamma in (ALPHA,ALPHA-.002):
        for x in (PROBE,.15,.45):
            for n in (1,2,3,4,6,8,12,16,24):
                f.append(fock(x,gamma,n))
            assert abs(f[-1]["error"])<1e-8 and f[-1]["tail_allowance"]<1e-8
    save("anchor-fock",f)
    rows=[halo(e,gamma) for gamma in (ALPHA,ALPHA-.002)]
    save("anchor-accept",rows)
    save("anchor-grid",sum([checks(e,r) for r in rows],[]))
    x=np.linspace(0.,1.,501)
    lo,hi=endpoints(e,1.,1.,ALPHA,x)
    g=ALPHA
    q=lower(x,g)
    one=np.maximum(0.,np.sqrt(g*np.exp(-x))-np.sqrt((1-g)*(-np.expm1(-x))))**2
    phase=g*np.exp(-x)
    c,C=rows[0]["inner"],rows[0]["outer"]
    f=homodyne(x,c,C)
    save("anchor-curve",[dict(x=t,low=a,high=b,sign_limit=s,signed_only=u,
           uniform_phase=d,homodyne=y) for t,a,b,s,u,d,y in zip(x,lo,hi,q,one,phase,f)])
    calibration(e)


if __name__=="__main__":
    main()
