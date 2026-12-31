"""47Q. Minimum sign error under a fixed excitation budget with noisy position."""
from math import sqrt
import numpy as np
from scipy.integrate import simpson,solve_bvp
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from scipy.special import ndtr
from scipy.stats import binom
from common import save
from wavecall import lowest,risk


def penalty(x,d,s):
    return (ndtr((x-d/2)/s)+ndtr((-x-d/2)/s))/2


def gaussian(n):
    return .5/(sqrt(n+1)+sqrt(n))**2


def mesh(d,s,n,R,N):
    x=np.arange(1-N,N)*(R/N)
    pot=x*x
    loss=penalty(x,d,s)
    off=-np.ones(len(x)-1)*(N/R)**2
    def ground(k):
        _,v=eigh_tridiagonal(pot-2*off[0]+k*loss,off,select='i',select_range=(0,0))
        u=v[:,0]
        H=np.diff(np.r_[0.,u,0.])**2
        return u*u@pot+H.sum()*(N/R)**2,u*u@loss
    k=1.
    while ground(k)[0] < 1+2*n:
        k*=4
        assert k<1.e12
    k=brentq(lambda k:ground(k)[0]-1-2*n,0.,k,rtol=2.e-12)
    return k,ground(k)[1]


def ode(d,s,n,R=7.):
    # Separate half-line collocation from a Gaussian trial state.
    v=gaussian(n)
    t=np.linspace(0,R,601)
    y=(2*np.pi*v)**(-.25)*np.exp(-t*t/(4*v))
    p=-t*y/(2*v)
    def accum(z):
        return np.cumsum(np.r_[0.,(z[:-1]+z[1:])/2])*(t[1]-t[0])
    init=np.stack([y,p,accum(y*y),accum(p*p+t*t*y*y)])
    def f(t,u,m):
        y,p,a,b=u
        return np.stack([p,(t*t+m[0]*penalty(t,d,s)-m[1])*y,y*y,p*p+t*t*y*y])
    def bc(u,w,m):
        return np.array([u[1],u[2],u[3],w[0],w[2]-.5,w[3]-.5-n])
    # Trial multiplier from the Gaussian derivative of risk w.r.t. H.
    r=sqrt(s*s+v)
    g=d/2/r
    m=4*sqrt(n*(1+n))*r*r/(v*g*np.exp(-g*g/2)/sqrt(2*np.pi))
    sol=solve_bvp(f,bc,t,init,p=[m,1+2*n+m*ndtr(-g)],tol=1.e-9,max_nodes=50000)
    assert sol.success,sol.message
    x=np.linspace(0,R,14001)
    y,p=sol.sol(x)[:2]
    rho=y*y
    assert y.min()>-1.e-8 and np.diff(y).max()<1.e-8
    assert abs(2*simpson(rho,x=x)-1)<1.e-8
    assert abs(simpson(p*p+x*x*rho,x=x)-.5-n)<1.e-8
    def score(actual):
        return 2*simpson(rho*penalty(x,d,actual),x=x)
    k,E=sol.p
    assert abs(score(s)-(E-2*n-1)/k)<1.e-8
    return k,score,(x,rho)


def main():
    comp=[]
    grids=[]
    budget=(lowest(2)-1)/2
    for j,(d,s,n) in enumerate([(2.,.2,budget),(2.,.1,budget),(2.,.4,budget),
                                (1.,.2,.4),(3.,.4,.10),(2.,.2,.25)]):
        k,score,(x,rho)=ode(d,s,n)
        opt=score(s)
        v=gaussian(n)
        sq=ndtr(-d/2/sqrt(s*s+v))
        assert opt<sq and opt>ndtr(-d/2/s)
        comp.append(dict(case=j,d=d,sd=s,budget=n,k=k,opt=opt,squeezed=sq,
                         knownposition=ndtr(-d/2/s),gain=sq-opt))
        if j==0:
            w,g=risk(.2)
            assert abs(sq-g)<1.e-12 and opt<w
            save("softmeter-shape",[dict(q=q,wave=r,gaussian=np.exp(-q*q/(2*v))/sqrt(2*np.pi*v),
                                         penalty=penalty(q,d,s))
                                    for q,r in zip(x[:4001:10],rho[:4001:10])])
            save("softmeter-noise",[dict(actual=a,optimized=score(a),confined=f,squeezed=h)
                                    for a in np.arange(1,101)*.005 for f,h in [risk(a)]])
            tests=[]
            for bias in (.002,.0001):
                a=opt+bias
                b=sq-bias
                if a>=b:
                    size=cut=0
                    err1=err2=1.
                else:
                    for size in range(1000,2000001,1000):
                        cut=int(binom.ppf(.99,size,a))+1
                        err1=binom.sf(cut-1,size,a)
                        err2=binom.cdf(cut-1,size,b)
                        if max(err1,err2)<.01:
                            break
                    assert max(err1,err2)<.01
                tests.append(dict(bias=bias,n=size,cut=cut,alpha=err1,beta=err2,resolved=int(size>0)))
            save("softmeter-test",tests)
        for R,N in [(3.,3072),(5.,5120),(7.,448),(7.,1792),(7.,7168)]:
            u,y=mesh(d,s,n,R,N)
            grids.append(dict(case=j,R=R,N=N,k=u,error=y,collocation=opt,deviation=abs(y-opt)))
        assert abs(y-opt)<1.e-6
    save("softmeter-grid",grids)
    save("softmeter-data",comp)


if __name__=="__main__":
    main()
