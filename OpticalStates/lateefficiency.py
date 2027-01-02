"""One later efficiency, an interval and an exactly rational menu."""
from math import sqrt, log, exp, cosh
import numpy as np
from scipy.special import ndtri_exp,roots_hermitenorm
from scipy.stats import norm,beta,binomtest
from common import save

rng=np.random.default_rng(55620)
rows=[]
c=.99
e=.8
a0=(1-c*c)/(2*e)


def put(tag,u,eta,t,a,b="",d="",m="",L=""):
    rows.append(dict(case=tag,action=u,efficiency=eta,shift=t,value=a,
                     reference=b,extra=d,se=m,trials=L))


def target(u,eta):
    return c*np.exp(-eta*u)


def encode(u,a,b):
    return 2*u/(b+np.sqrt(b*b+4*a*u))


def off(z,a,b,eta):
    r=1-2*eta*a
    h=b/(2*a)
    return c/sqrt(r)*np.exp(eta*a*h*h-eta*a*(z+h)**2/r)


def levels(u,n,emax=e):
    # Common set of equally spaced efficiencies. n copies of the input.
    return sqrt(n)*(ndtri_exp(log(c)/n)-ndtri_exp((log(c)-emax*u)/n))


def verify(tag,u,eta,t,q,L):
    r=q.mean()
    p=target(u,eta)
    v=sqrt(p*(1-p)/L)
    assert binomtest(int(q.sum()),L,p).pvalue>1e-8,(tag,u,eta,r,p,v,L)
    put(tag,u,eta,t,r,target(u,eta),1+t*t/(4*u),v,L)


def main():
    for frac in [1.,.7,.2]:
        a=a0*frac
        b=2*sqrt(a*max(0.,log(sqrt(1-2*e*a)/c))/e)
        for u in [.0001,.04,.25,1.,3.,12.]:
            t=encode(u,a,b)
            for eta in [.2,.4,.8/np.sqrt(2),.8]:
                for n in [8,24,64]:
                    z,w=roots_hermitenorm(n)
                    p=off(z+t,a,b,eta)
                    q=w@p/np.sqrt(2*np.pi)
                    assert max(p)<1+1e-8
                    if n==64:
                        assert abs(q-target(u,eta))<1e-8
                    put("quadratic",u,eta,t,q,target(u,eta),frac,"",n)
                for L in [10000,160000]:
                    x=rng.normal(size=L)+t
                    verify("simulation",u,eta,t,rng.random(L)<off(x,a,b,eta),L)
    for n in [1,2,5,12]:
        for u in [.04,.25,3.,20.]:
            t=levels(u,n)
            L=160000
            x=rng.normal(size=L)+t
            y=rng.normal(size=(L,n))
            v=x[:,None]/sqrt(n)+y-y.mean(axis=1)[:,None]
            for j in sorted(set([1,n//2+1,n])):
                eta=j*e/n
                r=(v[:,:j].max(axis=1)<=ndtri_exp(log(c)/n))
                r&=rng.random(L)<c**(1-j/n)
                verify("lattice",u,eta,t,r,L)
    for u in np.geomspace(1e-5,1000,99):
        for n in [1,2,5,12]:
            t=levels(u,n)
            put("menu_cost",u,n,t,1+t*t/(4*u))
        for f in [.5,1.]:
            a=a0*f
            b=2*sqrt(a*max(0.,log(sqrt(1-2*e*a)/c))/e)
            t=encode(u,a,b)
            put("family_cost",u,f,t,1+t*t/(4*u))
    b=0.
    put("too_steep",0,e,0,off(0.,1.01*a0,b,e))
    for d in [256,1024]:
        M=20000
        delta=beta.ppf(.997,201,M-200)+.002
        eta=.4
        t=levels(.26,1,eta)
        bound=norm.cdf(norm.ppf(delta)+t)+sqrt((cosh(4*.26)-1)/d)/2
        p=beta.ppf(.003,3789,M-3789+1)-.002
        put("late",.26,eta,t,bound,p,delta,"",M)
        assert bound<p
    save("lateefficiency-data",rows)
    print(len(rows),rows[-3:])


if __name__=="__main__":
    main()
