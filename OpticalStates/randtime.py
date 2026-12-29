"""42B. Exact lists, continuously varying storage time, and count precision."""
from math import sqrt,pi,log,ceil,exp
import numpy as np
from numpy.polynomial import Polynomial as Poly
from numpy.polynomial.legendre import legvander
from scipy.special import roots_legendre,spherical_jn
from scipy.integrate import solve_ivp
from common import save


def common(listed):
    s=Poly([0,1])
    if listed:
        phi=(1-s*s)**6
        return -(phi.deriv(6)+2*phi.deriv(4)+phi.deriv(2))
    return (3*s*s-1)/2


def matrix(listed):
    t,w=roots_legendre(32)
    h=common(listed)(t)
    E=legvander(t,12)*np.sqrt(.5+np.arange(13))
    M=(w*h)[:,None]*E
    K=M.T@((t[:,None]-t)**2)@M
    C=np.linalg.norm(K)
    assert np.count_nonzero(abs(np.linalg.eigvalsh(K/C))>1.e-10)==3
    return K/C,C


def direct(listed,a,b,t,n):
    K,C=matrix(listed)
    x,w=roots_legendre(n)
    v=np.exp(-1j*np.array(t)[:,None]*(x+2))*w*sqrt(b/pi)/(2+x-a+1j*b)
    f=common(listed)(x)
    psi=(x[:,None]-x)**2*f[:,None]*f/C
    two=.5*abs(np.sum((v@psi)*v,axis=1))**2
    mean=(abs(v@psi)**2)@w
    return mean,two


def evolve(a,b,t,begin,tol):
    j=np.arange(13)
    def rhs(s,A):
        wave=np.sqrt((2*j+1)/pi)*(-1j)**j*spherical_jn(j,abs(s))*np.exp(-2j*s)
        if s<0:
            wave*=(-1.)**j
        return -(b+1j*a)*A+sqrt(2*b)*wave
    r=solve_ivp(rhs,(-begin,max(t)),np.zeros(13,complex),t_eval=t,method="DOP853",
                rtol=tol,atol=tol*.01)
    assert r.success
    return r.y.T


def trials():
    rows=[]
    steps=[]
    t=np.array([-1.,-.5,0.,.5,1.,2.,4.])
    for a,b in [(1.5,.2),(2.,.6),(2.5,.2)]:
        for begin,tol in [(20,1.e-11),(80,1.e-11),(160,1.e-5),(160,1.e-8),(160,1.e-11)]:
            U=evolve(a,b,t,begin,tol)
            for listed in [0,1]:
                m,d=direct(listed,a,b,t,192)
                K,C=matrix(listed)
                md=np.sum(abs(U@K)**2,axis=1)
                dd=abs(np.sum((U@K)*U,axis=1))**2/2
                error=max(max(abs(m-md)),max(abs(d-dd)))
                steps.append(dict(a=a,b=b,three=listed,start=begin,tol=tol,error=error,omitted_modes=""))
                if begin==160 and tol==1.e-11:
                    # Preserve the truncated basis that failed the first check.
                    short=np.sum(abs(U[:,:9]@K[:9,:9])**2,axis=1)
                    steps[-1]["omitted_modes"]=max(abs(m-short))
                    assert error<1.e-8
                    for j,x in enumerate(t):
                        if x==0 or (listed and abs(x)==1):
                            assert d[j]<1.e-20
                        rows.append(dict(a=a,b=b,three=listed,t=x,direct=d[j],ode=dd[j],
                                     mean=m[j],ode_mean=md[j]))
    save("randtime-data",rows)
    save("randtime-ode",steps)
    rows=[]
    t=np.linspace(-3.,5.,321)
    for listed in [0,1]:
        m,d=direct(listed,1.5,.2,t,192)
        for x,u,q in zip(t,m,d):
            rows.append(dict(three=listed,t=x,mean=u,two=q))
    save("randtime-time",rows)


def coincidence(mean,two):
    # Singles-only, plus the exact increment at fixed mean from doubles.
    a,b,d=.35,.30,.001
    return d*d+d*(1-d)*(a+b)*mean+2*(1-d)**2*a*b*two


def average(width,n,k):
    t,w=roots_legendre(k)
    m,d=direct(False,1.5,.2,t*width,n)
    return w@m/2,w@d/2


def gate():
    rows=[]
    for width in [0.,.001,.01,.025,.05,.1,.25,.5,1.,2.,4.,8.]:
        mean,two=average(width,192,144)
        l=coincidence(mean,0.)
        h=coincidence(mean,two)
        rows.append(dict(width=width,mean=mean,two=two,low=l,high=h,gap=h-l,
                         normalized=two/width**2 if width else ""))
    save("randtime-window",rows)
    m,q=average(.25,256,192)
    sims=[]
    for k,n in [(96,12),(96,24),(96,48),(96,96),(2,192),(4,192),(8,192),(16,192),(64,192)]:
        v,w=average(.25,n,k)
        err=max(abs(v-m),abs(w-q))
        if n>=96 and k>=16:
            assert err<1.e-8
        sims.append(dict(nodes=k,band=n,mean=v,two=w,error=err))
    save("randtime-grid",sims)
    lo,hi=coincidence(m,0.),coincidence(m,q)
    mid=(lo+hi)/2
    rng=np.random.default_rng(4202)
    test=[]
    def kl(x,y):
        return x*log(x/y)+(1-x)*log((1-x)/(1-y))
    for bias in [1.e-5,0.]:
        margin=(hi-lo)/2-bias
        if margin<=0:
            test.append(dict(low=lo,high=hi,bias=bias,margin=margin,n="",cut="",
                             bound="",runs="",wrongA="",wrongB=""))
            continue
        e=min(kl(mid,lo+bias),kl(mid,hi-bias))
        n=ceil(log(100)/e)
        cut=int(n*mid)+1
        test.append(dict(low=lo,high=hi,bias=bias,margin=margin,n=n,cut=cut,
                  bound=exp(-n*e),runs=100000,
                  wrongA=np.mean(rng.binomial(n,lo+bias,100000)>=cut),
                  wrongB=np.mean(rng.binomial(n,hi-bias,100000)<cut)))
    save("randtime-test",test)


if __name__=="__main__":
    trials()
    gate()
