"""Conditional mean, probability of silence, finite ambiguity and filter errors."""
from math import ceil,exp,log,factorial
from scipy.stats import poisson,gamma
from scipy.integrate import quad,solve_ivp
import numpy as np
from common import save

# Coefficients from low to high for a fourth-order repair to the distribution.
repair=-.07*np.polynomial.polynomial.polymul([1.,-2.,1.],[.25,-1.,1.])


def sums(T,changed,k=42,eta=1.,dark=0.):
    n=np.arange(k+1)
    p=poisson.pmf(n,2.)
    if changed:
        p[:5]+=repair
    assert min(p)>=0.
    v=T+(1-T)*(1-eta)
    mass=(1-dark)*p*(v**n)
    S=sum(mass)
    # Condition each surviving input independently on transmission, missed, or seen.
    C=0. if v==0 else T/v*(n@mass)
    return S,C,C/S


def ideal(T,changed):
    d=(T-1)*(T-.5)
    S=exp(2*(T-1))-.07*changed*d**2
    J=T*(2*exp(2*(T-1))-.14*changed*d*(2*T-1.5))
    return S,J,J/S


def single():
    p=poisson.pmf(np.arange(12),2.)
    q=p.copy()
    q[:5]+=repair
    save("quiet-bins",[dict(n=i,ordinary=p[i],alternative=q[i],change=q[i]-p[i])
                       for i in range(12)])
    rows=[]
    cut=[]
    for T in np.linspace(0,1,101):
        vals=[]
        for alt in (0,1):
            for k in (4,6,8,12,16,22,32,42):
                out=sums(T,alt,k)
                err=max(abs(np.array(out)-ideal(T,alt)))
                if T in (0.,.1,.5,1.):
                    cut.append(dict(T=T,alternative=alt,k=k,tail=poisson.sf(k,2),err=err))
            assert err<1e-10
            vals.extend(out)
        rows.append(dict(T=T,S=vals[0],J=vals[1],mean=vals[2],
                   S_alt=vals[3],J_alt=vals[4],mean_alt=vals[5]))
    save("quiet-data",rows)
    save("quiet-cutoff",cut)
    loss=[]
    for T in (.1,.5,1.):
        for eta in (.8,.95,.99,.999,1.):
            for dark in (0.,.001):
                for alt in (0,1):
                    S,J,m=sums(T,alt,eta=eta,dark=dark)
                    loss.append(dict(T=T,eta=eta,dark=dark,alternative=alt,S=S,J=J,
                                 mean=m,shift=S-ideal(T,alt)[0]))
    save("quiet-loss",loss)
    p,q=ideal(.1,0)[0],ideal(.1,1)[0]
    h=(p-q)/2-.001
    n=ceil(log(100)/(2*h*h))
    save("quiet-test",[dict(T=.1,p=p,q=q,bias=.001,cut=(p+q)/2,n=n,
                           risk=exp(-2*n*h*h))])


def laplace(u,k):
    # Direct energy density in the continuous part. Include zero separately.
    def density(E):
        return sum(exp(-1)/factorial(j)*2**(2*j)*E**(2*j-1)/factorial(2*j-1)
                   for j in range(1,k+1))
    def integral(power):
        return quad(lambda E:E**power*exp(-2*(u+1)*E)*density(E),
                    0,100,epsabs=2e-13,epsrel=2e-13,limit=250)[0]
    return exp(-1)+integral(0),integral(1)


def pulse():
    rows=[]
    for u in (0.,.1,.5,1.,2.,5.):
        m=(1+u)**-3
        ref=exp(-1+(1+u)**-2)
        for k in (1,2,4,6,8,12,16):
            prob,first=laplace(u,k)
            missing=poisson.sf(k,1.)
            far=gamma.sf(100,2*k,scale=.5)
            rows.append(dict(u=u,k=k,silent=prob,energy_and_silent=first,
                      mean=first/prob,reference=ref,expected_mean=m,
                      tail_prob=missing,tail_first=poisson.sf(k-1,1.),far_prob=far,
                      error=max(abs(prob-ref),abs(first/prob-m))))
        assert rows[-1]["error"]<1e-8
    save("quiet-pulse",rows)
    grid=[]
    for U in (.5,1.,2.):
        ref=exp(-1+(1+U)**-2)
        ode=solve_ivp(lambda u,p:-2*p/(1+u)**3,(0,U),[1.],method="DOP853",
                      rtol=1e-12,atol=1e-14)
        assert ode.success and abs(ode.y[0,-1]-ref)<1e-10
        for n in (1,2,4,8,16,32,64,256,1024,4096,16384):
            u=np.linspace(0,U,n+1)
            m=(1+u)**-3
            lower=exp(-2*U/n*sum(m[:-1]))
            upper=exp(-2*U/n*sum(m[1:]))
            estimate=exp(-2*np.trapezoid(m,u))
            assert lower<=ref<=upper
            grid.append(dict(U=U,n=n,lower=lower,upper=upper,mid=estimate,
                             probability=ref,ode=ode.y[0,-1],err=abs(ref-estimate)))
        assert abs(ref-estimate)<1e-8
    save("quiet-grid",grid)
    rows=[]
    for u in np.linspace(0.,3.,121):
        rows.append(dict(u=u,silent=exp(-1+(1+u)**-2),conditional=(1+u)**-3,
                  fixed=exp(-2*u),fixed_mean=1.,exponential=1/(1+2*u),
                  exponential_mean=1/(1+2*u)))
    save("quiet-compare",rows)


if __name__=="__main__":
    single()
    pulse()
