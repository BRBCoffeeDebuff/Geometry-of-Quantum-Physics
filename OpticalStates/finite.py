"""Two bounded readout averages versus the latent squared loss."""
from math import log,ceil
from itertools import product
import numpy as np
from scipy.stats import poisson,binom
from common import save


def transform(lam,x,tag):
    # One-mode expectation of the reported label raised into x**label.
    if tag=="round":
        return np.exp(-lam)*(np.cosh(lam*x)+(1+x*x)*np.sinh(lam*x)/(2*x))
    if tag=="loss":
        return np.exp(.8*lam*(x-1))
    if tag=="scale":
        return np.exp(lam*(x**1.1-1))
    k=np.exp(lam*(x-1))
    if tag=="dark":
        return k*(.99+.01*x)
    if tag=="jitter":
        return k*np.expm1(.05*np.log(x))/(.05*np.log(x))
    return k


def analytic(lam,t,tag):
    a=transform(lam,t*t,tag)
    b=transform(lam*t,t,tag)
    if tag=="missing":
        a=.98*a+.02
        b=.98*b-.02
    if tag=="leak":
        a=t**8
        b=1.
    return a,b


def conditional(n,t,tag):
    x=np.array([t,t*t])
    if tag=="missing":
        return .98*x**n+np.array([-.02,.02])
    if tag=="round" and n%2==1:
        return (x**(n-1)+x**(n+1))/2
    if tag=="dark":
        return x**n*(.99+.01*x)
    if tag=="loss":
        k=np.arange(n+1)
        return (x[:,None]**k)@binom.pmf(k,n,.8)
    if tag=="jitter":
        y,w=np.polynomial.legendre.leggauss(8)
        return (x[:,None]**(n+.025*(y+1)))@(w/2)
    if tag=="scale":
        return x**(1.1*n)
    return x**n


def run():
    rows=[]
    for t in [.25,.6]:
        Z=np.exp(2*(t-1))
        Z2=np.exp(2*(t*t-1))
        for tag in ["ideal","round","loss","dark","jitter","missing","scale","leak"]:
            a,b=analytic(2.,t,tag)
            exact=a-2*Z*b+Z2
            for N in [4,8,12,20,32]:
                n=np.arange(N)
                p=poisson.pmf(n,2.)
                q=poisson.pmf(n,2*t)
                u,u2=np.array([conditional(int(i),t,tag) for i in n]).T
                direct=p@(u2-2*u*t**n+t**(2*n))
                if tag=="leak":
                    u2=np.full_like(n,t**8,dtype=float)
                    u=np.ones_like(n)
                empirical=p@u2-2*Z*(q@u)+Z2
                error=abs(empirical-exact)
                rows.append(dict(power=t,rule=tag,cutoff=N,first=p@u2,second=q@u,
                                 from_readings=empirical,formula=exact,
                                 conditional=direct if tag!="leak" else "undefined",
                                 error=error,tail=poisson.sf(N-1,2.)))
            assert error<1e-9
            if tag!="leak":
                assert abs(direct-exact)<1e-9
    save("finite-data",rows)


def test():
    t=.25
    Z=np.exp(2*(t-1))
    Z2=np.exp(2*(t*t-1))
    a,b=analytic(2.,t,"round")
    gap=a-2*Z*b+Z2
    margin=gap/2-.002
    assert margin>0
    N=ceil(log(100)*(1+16*Z*Z)/(2*margin**2))
    save("finite-test",[dict(power=t,Z=Z,Z2=Z2,ideal=0.,round=gap,midpoint=gap/2,
                             total_bias=.002,risk=.01,per_setting=N,total=2*N)])
    rows=[]
    rng=np.random.default_rng(3706)
    for tag in ["ideal","round"]:
        for n in [100,N,10*N,100*N]:
            readings=[]
            for mean,power in [(2.,2),(.5,1)]:
                k=rng.poisson(mean,n)
                if tag=="round":
                    k+=k%2*rng.choice([-1,1],size=n)
                readings.append(t**(power*k))
            x,y=readings
            D=x.mean()-2*Z*y.mean()+Z2
            se=np.sqrt((x.var(ddof=1)+4*Z**2*y.var(ddof=1))/n)
            rows.append(dict(seed=3706,rule=tag,n=n,estimate=D,standard_error=se,
                             truth=0. if tag=="ideal" else gap,selected="round" if D>gap/2 else "ideal"))
    save("finite-samples",rows)


def colors():
    lam=np.array([.7,.4])
    w=np.array([1,2])
    rows=[]
    for t in [.25,.6]:
        Z=np.exp(lam@(t**w-1))
        Z2=np.exp(lam@(t**(2*w)-1))
        for tag in ["ideal","doubled","shifted","zero"]:
            # zero illustrates blindness of a detector with no access to energy.
            out=np.array({"ideal":[1,2],"doubled":[1,4],"shifted":[2,1],"zero":[0,0]}[tag])
            theo=np.exp(lam@(t**(2*out)-1))-2*np.exp(lam@(t**(out+w)-1))+Z2
            for L in [4,8,16,32]:
                n=np.array(list(product(range(L),repeat=2)))
                p=np.prod(poisson.pmf(n,lam),axis=1)
                q=np.prod(poisson.pmf(n,lam*t**w),axis=1)
                score=t**(n@out)
                D=p@(score**2)-2*Z*(q@score)+Z2
                direct=p@((score-t**(n@w))**2)
                rows.append(dict(rule=tag,power=t,cutoff=L,measured=D,conditional=direct,
                                 formula=theo,error=max(abs(theo-D),abs(theo-direct))))
            assert max(abs(theo-D),abs(theo-direct))<1e-9
    save("finite-colors",rows)


def superpositions():
    t=.25
    Z=np.exp(2*(t-1))
    p=poisson.pmf(np.arange(3),2.)
    q=poisson.pmf(np.arange(3),.5)
    v=t**np.arange(3)
    rows=[]
    for angle in [0.,.01,.1,.25,.5,.9]:
        c,s=np.cos(angle),np.sin(angle)
        U=np.array([[1.,0.,0.],[0.,c,-s],[0.,s,c]])
        # Level rotation only on 1,2. Higher occupations are measured exactly.
        meas=(U**2)@(v*v)-v*v
        m=(U**2)@v-v
        D=p@meas-2*Z*(q@m)
        assert abs(D-(p[1]+p[2])*s*s*(v[1]-v[2])**2)<1e-11
        E=np.outer(U[:,1],U[:,1])-np.diag([0.,1.,0.])
        bad=np.linalg.eigvalsh(E)[-1]
        off=np.linalg.norm((U**2)-np.eye(3),ord=np.inf)/2
        bound=np.sqrt(max(0,D)/min(p))/(t**2*(1-t**.2))
        rows.append(dict(angle=angle,discrepancy=D,level_error=off,superposition=bad,
                         binned_bound=min(1.,bound)))
    save("finite-rotation",rows)
    rare=[]
    for n in range(16):
        rare.append(dict(n=n,weight=poisson.pmf(n,2),wrong_by_one=poisson.pmf(n,2)*(t**n-t**(n+1))**2))
    save("finite-tail",rare)


if __name__=="__main__":
    run()
    test()
    colors()
    superpositions()
