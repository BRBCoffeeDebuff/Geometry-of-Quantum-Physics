"""38O. Propagate a compiled qubit and test its response against a Fourier limit."""
from math import pi, sqrt, exp, ceil, log
import numpy as np
from scipy.integrate import quad
from scipy.special import erfc, roots_hermitenorm
from numpy.polynomial import polynomial as poly
from common import save

STEP=.4
A,F,M,W=.15,2.12,64.,1.5


def target(m,v=0.):
    return np.exp(-.5*m*m/(1+v))/sqrt(1+v)


def coefficients(n,h):
    """Symmetric Gaussian coefficients. Add an upper bound on the omitted tail."""
    f=np.arange(-n,n+1)*h
    p=np.exp(-.5*f*f)*h/sqrt(2*pi)
    tail=erfc(n*h/sqrt(2))
    p[n]+=tail
    return p/p.sum(),tail


def factor(p,zero=False):
    # Real reciprocal Laurent coefficients for |P|^2. Remove double root at unity.
    center=p[len(p)//2]
    if zero:
        p,left=poly.polydiv(p,[-1.,2.,-1.])
        assert max(abs(left))<2e-12
    roots=poly.polyroots(p)
    r=roots[np.argsort(abs(roots))[:len(roots)//2]]
    q=poly.polyfromroots(r)
    assert np.max(abs(q.imag))<1e-8
    q=q.real
    if zero:
        q=poly.polymul(q,[1.,-1.])
    return q*sqrt(center)/np.linalg.norm(q)


def refine(f,p):
    # Solve autocorrelation constraints in the real polynomial coefficients.
    n=len(f)
    i=np.arange(n)
    for _ in range(4):
        err=p[n-1:]-np.correlate(f,f,'full')[n-1:]
        if np.max(abs(err))<5e-16:
            break
        df=np.pad(f,(n,n))
        jac=df[n+i-i[:,None]]+df[n+i+i[:,None]]
        f=f+np.linalg.solve(jac,err)
    return f


def compile_rotations(p,polish=True):
    n=len(p)//2
    q=-p.copy()
    q[n]+=1.
    col=np.array([factor(p),factor(q,True)])
    if polish:
        col[0]=refine(col[0],p)
    factors=[]
    # For v(z) remove (I-P)+zP from the left, P parallel to the top coefficient.
    defect=0.
    for j in range(n,0,-1):
        end=col[:,-1]
        axis=end/np.linalg.norm(end)
        P=np.outer(axis,axis)
        proj=P@col
        defect=max(defect,np.linalg.norm(proj[:,0]))
        col=col[:,:-1]-proj[:,:-1]+proj[:,1:]
        factors.append(axis)
    return col[:,0]/np.linalg.norm(col[:,0]),np.array(factors[::-1]),defect


def evolve(x,h,start,axes):
    # Explicit two-component state. No calls to the target or a Fourier sum.
    z=np.exp(1j*h*x)
    u,v=start[0]+0*z,start[1]+0*z
    for a,b in axes:
        t=(z-1)*(a*u+b*v)
        u,v=u+a*t,v+b*t
    assert np.max(abs(abs(u)**2+abs(v)**2-1))<1e-12
    return abs(u)**2


def fourier(x,h,p,v=0.):
    n=len(p)//2
    k=h*np.arange(1,n+1)
    return p[n]+np.cos(x[...,None]*k)@(2*p[n+1:]*np.exp(-v*k*k/2))


def synthesis():
    results,trace,recipe,checks=[],[],[],[]
    period=2*pi/STEP
    points=np.array([-5.73,-2.41,-.91,0.,.127,1.03,3.71,period])
    x=np.unique(np.r_[np.linspace(0,period,1201),points])
    for n in (1,2,4,6,8,10,12,14,16,18,20):
        p,tail=coefficients(n,STEP)
        u0,axes0,_=compile_rotations(p,False)
        raw=max(abs(evolve(x,STEP,u0,axes0)-fourier(x,STEP,p)))
        start,axes,defect=compile_rotations(p)
        for j,(c,s) in enumerate(np.vstack([start,axes])):
            recipe.append(dict(pulses=n,step=j,c=c,s=s))
        direct=evolve(x,STEP,start,axes)
        function=fourier(x,STEP,p)
        err=max(abs(direct-function))
        mask=abs(x)<=6
        match=max(abs(direct[mask]-target(x[mask])))
        images=2*exp(-.5*(period-6)**2)/(1-exp(-period**2/2))
        bound=2*tail+images
        results.append(dict(n=n,width=n*STEP,unrefined_error=raw,compiler_error=err,
            orthogonality_defect=defect,interval_error=match,bound=bound,
            zero=direct[x==0][0],return_at_period=direct[-1],min_on_grid=min(direct)))
        if n in [4,8,12,16]:
            ix=np.where(x>=0)[0]
            for k in ix[::5]:
                trace.append(dict(n=n,x=x[k],actual=direct[k],gaussian=target(x[k])))
        if n in [4,8,12,16,20]:
            for order in [8,16,32,64,96]:
                nodes,weights=roots_hermitenorm(order)
                for v in [.25,1.]:
                    out=evolve(points[:,None]+sqrt(v)*nodes,STEP,start,axes)@weights/sqrt(2*pi)
                    ref=fourier(points,STEP,p,v)
                    checks.append(dict(n=n,order=order,variance=v,
                       integration=max(abs(out-ref)),
                       held_out_error=max(abs(out[:-1]-target(points[:-1],v))),
                       at_zero=out[3],at_period=out[-1]))
                    if order==96:
                        assert max(abs(out-ref))<1e-9
        print(n,err,match,bound)
        assert err<1e-9 and match<bound+1e-9
    save('pulses-data',results)
    save('pulses-trace',trace)
    save('pulses-controls',recipe)
    save('pulses-grid',checks)


def certified():
    # Rational lower bound for the full Gaussian score. E[(F+sum U)^k].
    from fractions import Fraction as Q
    from math import comb,factorial
    n=25
    a=Q(3,20)
    moments=[Q(53,25)**j for j in range(2*n+1)]
    for _ in range(4):
        moments=[sum(comb(j,k)*moments[j-k]*a**k/(k+1)
                   for k in range(0,j+1,2)) for j in range(2*n+1)]
    val=sum((-Q(5,8))**j*moments[2*j]/factorial(j) for j in range(n+1))
    fac=Q(3989,10000)
    assert fac*fac*2*Q(355,113)<1
    lower=3*a*fac*val
    assert lower>Q(1175,100000)
    return float(lower)


def score():
    from scipy.special import roots_legendre
    density=lambda x:3*A/(2*pi)*np.sinc(A*x/pi)**4
    mass=2*quad(density,0,M,epsabs=1e-13,epsrel=1e-13)[0]
    missed=1/(pi*(M*A)**3)
    assert 1-missed<mass<1
    # Density for the sum of four standard uniforms on [0,1].
    def law(y):
        return (y**3-4*max(y-1,0.)**3+6*max(y-2,0.)**3-4*max(y-3,0.)**3)/6
    def exact(v):
        f=lambda y:law(y)*exp(-.5*(1+v)*(F+2*A*(y-2))**2)
        return 3*A/sqrt(2*pi)*sum(quad(f,i,i+1)[0] for i in range(4))
    v=.25
    # A noncommuting control at exactly W, and a periodic over-budget control.
    p,_=coefficients(5,W/5)
    spin,axes,_=compile_rotations(p)
    nodes,weights=roots_hermitenorm(32)
    def five(m):
        return evolve(m[:,None]+sqrt(v)*nodes,W/5,spin,axes)@weights/sqrt(2*pi)
    def rabi(w):
        return lambda m:.5*(1+exp(-.5*v*w*w)*np.cos(w*m))
    cases=[('squeezed',lambda x:target(x,v),exact(v)),
           ('coherent',lambda x:target(x,1.),exact(1.)),
           ('pointwise',lambda x:target(x,0.),exact(0.)),
           ('zero',lambda x:np.ones_like(x),0.),
           ('spin',rabi(sqrt(2)),0.),('five',five,0.),
           ('over_budget',rabi(F),exp(-v*F*F/2)/4),
           ('gain_1.02',lambda x:target(1.02*x,v*1.02**2),None)]
    data=[]
    for name,f,full in cases:
        # Integral of finite-aperture score, independent of full-line spectral method.
        adaptive=2*quad(lambda y:density(y)*np.cos(F*y)*f(np.array([y]))[0],
                        0,M,epsabs=1e-12,epsrel=1e-12,limit=250)[0]/mass
        for n in (32,64,128,256,512):
            y,w=roots_legendre(n)
            x=(1+y)*M/2
            est=M*(w@(density(x)*np.cos(F*x)*f(x)))/mass
            data.append(dict(case=name,order=n,score=est,finite_reference=adaptive,
                 absolute_error=abs(est-adaptive),infinite=full if full is not None else ''))
        assert abs(est-adaptive)<1e-9
        if full is not None:
            assert abs(mass*adaptive-full)<=1-mass+1e-11
    save('pulses-scores',data)
    upper=missed/(1-missed)
    lower=(.01175-missed)/(1-missed)
    half=(lower+upper)/2
    margin=(lower-upper)/2-.001
    n=ceil(2*log(100)/margin**2)
    assert margin>0 and W+4*A<F
    save('pulses-test',[dict(gaussian=exact(.25),rational_floor=certified(),
         tail=1-mass,tail_limit=missed,width_limit=W,control_max=upper,
         gaussian_min=lower,midpoint=half,bias=.001,launches=n,
         risk=exp(-n*margin**2/2))])


if __name__=='__main__':
    synthesis()
    score()
