"""38G. Binary recovery from a finite field record. All times are in gate units."""
from math import sqrt, pi, exp, tanh, cosh, sinh, ceil, log
import numpy as np
from scipy.special import roots_hermitenorm
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar
from scipy.fft import dst, dct
from memory import loss, earlier
from common import save


def fit(e,M,lam,alpha):
    """Return the classical radius, worst visible square, prefactor and sensitivity."""
    if e==0:
        return 0.,0.,alpha,lam
    if e>=.5:
        R=-alpha*np.expm1(-lam*M)/2
        return R,(1-e)*M,alpha-R,0.
    c=1-2*e
    b=sqrt(e*(1-e))
    w=lambda x:2*b*sqrt(x*(M-x))
    def station(x):
        return b*(M-2*x)/sqrt(x*(M-x))-c*tanh(lam*w(x))
    x=brentq(station,e*M,M/2,xtol=1.e-15)
    z=lam*w(x)
    center=alpha*exp(-lam*(e*M+c*x))
    tau=lam*c/(cosh(z)**2)
    return center*sinh(z),x,center*cosh(z)*exp(tau*x),tau


def endpoints(e,M,lam,alpha,x):
    """Actual one-template fiber, including cancellation and endpoints."""
    p=np.sqrt((1-e)*x)
    w=np.sqrt(e*np.maximum(0.,M-x))
    return alpha*np.exp(-lam*(p+w)**2),alpha*np.exp(-lam*np.maximum(0.,p-w)**2)


def scan(e,M,lam,alpha):
    # Independent constrained maximization of the two distances from the answer.
    R,x,beta,tau=fit(e,M,lam,alpha)
    def error(t,side):
        low,high=endpoints(e,M,lam,alpha,t)
        ans=beta*np.exp(-tau*t)
        return (ans-low,high-ans,(high-low)/2)[side]
    def best(side):
        if e in (0.,1.):
            return error(0.,side)
        # A single bounded search can stick on another extremum. Keep that control.
        grid=np.linspace(0,M,4097)
        k=int(np.argmax(error(grid,side)))
        opt=minimize_scalar(lambda t:-error(t,side),
                            bounds=(grid[max(0,k-1)],grid[min(4096,k+1)]),
                            method="bounded",options=dict(xatol=1e-14))
        return max(-opt.fun,error(0.,side),error(M,side))
    up,down,half=map(best,range(3))
    blind=minimize_scalar(lambda t:-error(t,1),bounds=(0.,M),method="bounded",
                          options=dict(xatol=1e-14))
    blind=max(-blind.fun,error(0.,1),error(M,1))
    # Integrate a physical acceptance function on noisy, normalized quadrature X.
    err=0.
    amplitude=beta/sqrt(1-tau/2)
    for t in (0.,M*.17,x,M*.81,M):
        def weighted(z):
            return amplitude*exp(-.5*(z*z+tau*(z+2*sqrt(t))**2/(2-tau)))/sqrt(2*pi)
        val=quad(weighted,-13.,13.,epsabs=2.e-13,epsrel=2.e-13)[0]
        err=max(err,abs(val-beta*exp(-tau*t)))
    assert max(abs(up-R),abs(down-R),abs(half-R),err)<1e-8,(e,M,lam,alpha,up,down,half,R,err)
    assert -1e-14<=tau<=lam+1e-13 and amplitude<=1+1e-12 and beta<=alpha+1e-13
    return dict(missing=e,budget=M,sensitivity=lam,vacuum=alpha,radius=R,
                visible_square=x,prefactor=beta,rate=tau,peak_acceptance=amplitude,
                upper_error=up,lower_error=down,half_range=half,unbracketed=blind,integral_error=err)


def grid_errors(e,n,k):
    alpha=sqrt(.5)
    R,x,beta,tau=fit(e,1.,1.,alpha)
    v=np.linspace(0,1,n+1)
    d=np.linspace(-1,1,k+1)
    truth=alpha*np.exp(-(sqrt(1-e)*v[:,None]+
                sqrt(e)*np.sqrt(1-v*v)[:,None]*d[None,:])**2)
    estimator=beta*np.exp(-tau*v*v)
    radius=np.max(np.ptp(truth,axis=1))/2
    # Broken: discard the invisible match without retuning either parameter.
    naive=alpha*np.exp(-(1-e)*v*v)
    return dict(missing=e,visible_steps=n,hidden_steps=k,exact=R,grid_radius=radius,
                max_error=np.max(abs(truth-estimator[:,None])),
                naive_error=np.max(abs(truth-naive[:,None])),
                with_external_label=0.,zero_visible=alpha*(-np.expm1(-e))/2)


def integrate_noise(e,n):
    R,x,beta,tau=fit(e,1.,1.,sqrt(.5))
    z,w=roots_hermitenorm(n)
    est=(w@np.exp(-.5*tau*(z+2*sqrt(x))**2/(2-tau))*
         beta/sqrt((1-tau/2)*2*pi))
    ans=beta*exp(-tau*x)
    return dict(missing=e,nodes=n,integrated=est,exact=ans,error=est-ans)


def local_geometry(L,n):
    """Project both real templates on the physical interval modes then compute skew."""
    # theta in (0,pi), t=1-L(1-cos theta)/2. Cell loads as in 38F.
    z=np.maximum(0.,1-L*np.sin(pi*(np.arange(n)+.5)/(2*n))**2)
    prim=np.array([sqrt(30/pi)*(4/3-16*z/15),
                   sqrt(840/pi)*(-2/3+8*z/5-32*z*z/35)])*z**1.5
    load=-np.diff(prim,axis=1)
    j=np.arange(1,n)
    coef=dst(load,type=1,axis=1)/(pi*j)
    gram=(coef*(pi*j/2))@coef.T
    # Endpoint-zero voltage weights, evaluated with their angular derivatives.
    value=np.pad(dst(coef,type=1,axis=1)/2,((0,0),(1,1)))
    slope=dct(np.pad(coef*j,((0,0),(1,1))),type=1,axis=1)/2
    skew=(-pi/n)*(value@slope.T)
    r=(skew[0,1]-skew[1,0])/(2*sqrt(np.linalg.det(gram)))
    return gram,r


def example():
    def before(t):
        return earlier(t)
    def inside(t):
        if t>1:
            return earlier(2*(t-1))/sqrt(2)
        return 2/sqrt(pi)*(sqrt(t)-2*sqrt(max(t-.5,0.)))
    def arch(t):
        return sqrt(30)*t*(1-t)
    def integral(f,tail=False):
        cuts=[0.,.5,1.]+([np.inf] if tail else [])
        return sum(quad(f,a,b,epsabs=1e-12,epsrel=1e-12)[0] for a,b in zip(cuts,cuts[1:]))
    cross=integral(lambda t:before(t)*inside(t),True)
    # Fourier integral of the two tents, by the K_ell identity from 33K.
    F=lambda t:0. if t==0 else t*t*log(abs(t))
    points=[(1.,0.),(-2.,1.),(1.,2.)]
    other=[(1.,-1.),(-2.,-.5),(1.,0.)]
    alt=sum(i*j*F(s-t) for i,s in points for j,t in other)/(2*pi)
    assert abs(alt-cross)<1e-9
    A=4*log(2)/pi
    c=1/sqrt(1.25*A+2*abs(cross))
    a=c*integral(lambda t:arch(t)*before(t))
    b=c*integral(lambda t:arch(t)*inside(t))
    alpha=sqrt(.5)
    p,m=alpha*exp(-(b+a)**2),alpha*exp(-(b-a)**2)
    d=abs(p-m)
    h=d/2-.003
    n=ceil(log(200)/h**2) if h>0 else -1
    save("binary-test",[dict(cross=cross,independent=alt,factor=c,earlier=a,inside=b,
              action_plus=c*c*(1.25*A+2*cross),action_minus=c*c*(1.25*A-2*cross),
              blank_plus=p,blank_minus=m,contrast=d,fresh=0.,threshold=d/2,
              bias=.003,per_sign=n,error_bound=exp(-n*h*h) if n>0 else 1.)])


def main():
    a=sqrt(.5)
    tests=[scan(e,M,lam,p*sqrt(1-lam/2)) for e in
           (0.,1e-6,.001,.03,.15,.404,.49,.5,.625,.9,1.) for M in
           (.1,1.,4.,16.) for lam in (.25,1.) for p in (.7,1.)]
    save("binary-sweep",tests)
    data,skews=[],[]
    r0=5*sqrt(7)/(6*pi)
    # maximize derivative times available invisible length, M=lambda=1
    t0=1-1/sqrt(2)
    coeff=2*sqrt(t0*(1-t0))*exp(-t0)
    for L in (1.,1.5,2.,4.,8.,16.,32.,64.,128.,256.,512.,1024.):
        H=loss(L,256,512)
        for n in (1024,4096,16384,65536):
            G,r=local_geometry(L,n)
            skews.append(dict(length=L,order=n,gram_error=np.max(abs(np.eye(2)-H-G)),
                              overlap=r,full=r0))
        for name,e,alpha in (("arch",H[0,0],a),("odd",H[1,1],a),
                             ("pair",np.linalg.eigvalsh(H)[-1],(1+r0)/2)):
            R,x,beta,tau=fit(e,1.,1.,alpha)
            ceiling=(1-tau*(1-abs(r))/2 if name=="pair" else sqrt(1-tau/2))
            data.append(dict(shape=name,length=L,missing=e,alpha=alpha,
                radius=R,worst_visible_square=x,prefactor=beta,rate=tau,
                local_ceiling=ceiling,ceiling_slack=ceiling-beta,
                projected_upper=R+max(0.,beta-ceiling),
                ratio=R/sqrt(e),limit=alpha*coeff,
                zero_field=alpha*(-np.expm1(-e))/2))
    save("binary-data",data)
    save("binary-skew",skews)
    grid=[]
    for e in (data[0]["missing"],data[1]["missing"],.7):
        for n,k in ((8,32),(32,32),(128,32),(512,32),(2048,32),(512,4),(512,16),(512,256)):
            grid.append(grid_errors(e,n,k))
    save("binary-grid",grid)
    save("binary-noise",[integrate_noise(e,n) for e in (data[0]["missing"],data[1]["missing"])
                         for n in (2,4,8,16,32,64,128)])
    # Nonphysical full slope with a vacuum factor set to one.
    overshoot=[]
    for lam in (.25,1.):
        f=lambda x:exp(-.5*lam*x*x/(2-lam))/sqrt(1-lam/2)
        value=quad(lambda x:min(1.,f(x))*exp(-x*x/2)/sqrt(2*pi),-12,12,
                   points=[-sqrt(-log(1-lam/2)*(2-lam)/lam),
                           sqrt(-log(1-lam/2)*(2-lam)/lam)])[0]
        assert f(0.)>1 and value<1
        overshoot.append(dict(sensitivity=lam,target=1.,peak=f(0.),clipped_vacuum=value))
    save("binary-broken",overshoot)
    example()


if __name__=="__main__":
    main()
