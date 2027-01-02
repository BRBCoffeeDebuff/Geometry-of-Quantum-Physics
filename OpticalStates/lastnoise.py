"""Least Brownian feedback action for an event with a final uncontrolled interval."""
import numpy as np
from scipy.stats import norm,beta
from scipy.special import ndtr,ndtri,logit,rel_entr
from scipy.integrate import quad
from scipy.optimize import brentq
from common import save

rng=np.random.default_rng(55624)
rows=[]
root2pi=np.sqrt(2*np.pi)


def add(case,x,y,e,cost,alpha="",check="",freq="",se="",m=""):
    rows.append(dict(case=case,x=x,y=y,epsilon=e,cost=cost,alpha=alpha,
                     check=check,frequency=freq,se=se,trials=m))


def phi(z):
    return np.exp(-.5*z*z)/root2pi


def kl(x,y):
    return rel_entr(y,x)+rel_entr(1-y,1-x)


def moment(x,e,step,two=False):
    # Midpoint normal quadrature in standardized stopping position.
    z=np.arange(-10+step/2,10.,step)
    a=ndtri(x/(1+two))
    f=ndtr((np.sqrt(1-e)*z+a)/np.sqrt(e))
    if two:
        f+=ndtr((-np.sqrt(1-e)*z+a)/np.sqrt(e))
    w=phi(z)*step
    def pair(t):
        v=np.exp(t*f)*w
        return v.sum(),f@v
    return pair


def solve(x,y,e,step=.005,two=False):
    M=moment(x,e,step,two)
    def fun(t):
        a,b=M(t)
        return b/a-y
    t=brentq(fun,0.,48.,xtol=1e-13)
    a,b=M(t)
    return t*y-np.log(a),t


def integral(f):
    return quad(f,-12.,12.,epsabs=1e-11,epsrel=1e-11,points=[0.],limit=160)[0]


def layer(x,y,e,t):
    # Layer cake integral over threshold in conditional probability.
    def g(r):
        h=ndtr(r)
        return phi(r)*np.exp(t*h)*ndtr((ndtri(x)-np.sqrt(e)*r)/np.sqrt(1-e))
    M=1+t*integral(g)
    d=integral(lambda r:g(r)*(1+t*ndtr(r)))
    assert abs(d/M-y)<1e-7
    return t*y-np.log(M)


def coefficient(x,y):
    a=logit(y)-logit(x)
    J=integral(lambda r:1+np.expm1(a)*ndtr(r)-np.exp(a*ndtr(r)))
    return phi(ndtri(x))*J/(1+np.expm1(a)*x)


def trial(x,y,e,t,case):
    for m in (10000,100000):
        f=[]
        left=m
        while left>0:
            z=rng.normal(size=max(left,5000))
            p=ndtr((ndtri(x)+np.sqrt(1-e)*z)/np.sqrt(e))
            sel=z[rng.random(len(z))<np.exp(t*(p-1))]
            f.append(sel[:left])
            left-=len(sel[:left])
        z=np.concatenate(f)
        w=np.sqrt(1-e)*z+np.sqrt(e)*rng.normal(size=m)
        a=(w>-ndtri(x)).mean()
        se=np.sqrt(y*(1-y)/m)
        if case=="terminal":
            assert abs(a-y)<6*se
        elif m==100000:
            assert a<y-6*se
        add(case,x,y,e,"",t,y,a,se,m)


def euler(x,y):
    # Simulate the causal drift for the endpoint test without final disturbance.
    factor=np.expm1(logit(y)-logit(x))
    m=30000
    for k in [16,64,256,1024]:
        g=1-(1-np.arange(k+1)/k)**2
        z=np.zeros(m)
        action=np.zeros(m)
        for s,h in zip(g,np.diff(g)):
            r=(z+ndtri(x))/np.sqrt(1-s)
            drift=factor*phi(r)/(np.sqrt(1-s)*(1+factor*ndtr(r)))
            action+=.5*drift**2*h
            z+=h*drift+np.sqrt(h)*rng.normal(size=m)
        freq=(z>-ndtri(x)).mean()
        add("Euler",x,y,0,action.mean(),k,kl(x,y),freq,action.std(ddof=1)/np.sqrt(m),m)
        if k==1024:
            assert abs(freq-y)<.015 and abs(action.mean()-kl(x,y))<.04


def main():
    pairs=[(-np.expm1(-.04),-np.expm1(-.84)),(.2,.65),(.65,.88)]
    for x,y in pairs:
        a=kl(x,y)
        h=coefficient(x,y)
        add("zero",x,y,0,a,logit(y)-logit(x),h)
        for e in np.geomspace(.0001,.6,41):
            c,t=solve(x,y,e)
            old,_=solve(x,y,e,.01)
            ref=layer(x,y,e,t)
            assert abs(ref-c)<1e-7 and c>a
            add("curve",x,y,e,c,t,ref,a+h*np.sqrt(e),abs(old-c))
        for e in [.01,.1,.25,.5]:
            c,t=solve(x,y,e)
            alt,_=solve(x,y,e,two=True)
            fixed=(ndtri(y)-ndtri(x))**2/(2*(1-e))
            assert c<alt and c<fixed
            add("compare",x,y,e,c,t,alt,fixed)
            if e==.25:
                trial(x,y,e,t,"terminal")
                trial(x,y,e,logit(y)-logit(x),"mistuned")
    euler(*pairs[0])
    m=50000
    x=beta.ppf(.997,1962,m-1961)+.0005
    y=beta.ppf(.003,28414,m-28414+1)-.003
    c,t=solve(x,y,.25)
    # A fixed dual evaluation and right endpoints upper bound the integral.
    n=100000
    knots=ndtri(np.arange(1,n+1)/n)
    a=5.9
    g=ndtr((ndtri(x)+np.sqrt(.75)*knots)/.5)
    lower=a*y-np.log(np.exp(a*g).mean())
    assert 2.03<lower<=c
    add("design",x,y,.25,c,t,kl(x,y),lower,"",m)
    save("lastnoise-data",rows)
    print(len(rows),rows[-1])


if __name__=="__main__":
    main()
