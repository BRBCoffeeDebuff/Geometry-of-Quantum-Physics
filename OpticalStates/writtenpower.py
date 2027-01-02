"""Nonlinear hidden signals and the best common binary response at one power."""
from math import sqrt, cosh, exp, log
import numpy as np
from scipy.stats import norm,beta
from scipy.special import hyp0f1, roots_genlaguerre, ndtri_exp
from scipy.optimize import brentq
from common import save

rng=np.random.default_rng(55619)
rows=[]
eta=.8
delta=.01
u=.25
p=1-(1-delta)*exp(-eta*u)


def shift(r):
    return norm.isf(delta)-ndtri_exp(np.log1p(-delta)-eta*r)


def edge(d,x):
    return np.log(hyp0f1(d/2,u*x))-2*u


def put(case,d,t,a,b="",c="",se="",N=""):
    rows.append(dict(case=case,size=d,shift=t,value=a,second=b,third=c,se=se,trials=N))


def solve(d,n):
    x,w=roots_genlaguerre(n,d/2-1)
    w/=w.sum()
    v=edge(d,2*x)
    assert abs(w@np.exp(v)-1)<1e-8
    def cutoff(t):
        return brentq(lambda b:w@norm.sf((b-v)/t)-delta,-3,20)
    def hit(t):
        return (w*np.exp(v))@norm.sf((cutoff(t)-v)/t-t)
    t=brentq(lambda r:hit(r)-p,.2,2.5)
    return t,cutoff(t),hit(t)


def verify(d,t,b,L):
    # Use a particular direction (invariance), independent Gaussian samples.
    for signal in [0,1]:
        a=[]
        for i in range(0,L,5000):
            m=min(L-i,5000)
            z=rng.normal(size=(m,d))
            z[:,0]+=signal*2*sqrt(u)
            w=rng.normal(size=m)+signal*t
            a.extend(edge(d,(z*z).sum(axis=1))+t*w>b)
        rate=np.mean(a)
        se=np.sqrt(rate*(1-rate)/L)
        target=p if signal else delta
        assert abs(rate-target)<6*se
        put("hit" if signal else "blank",d,t,rate,target,b,se,L)


def main():
    for d in [2,4,8,16,32,64,128]:
        for n in [16,48,96,160]:
            t,b,r=solve(d,n)
            put("sphere",d,t,1+t*t/(4*u),n,b)
            if n==96:
                old=np.array([t,b])
            if n==160:
                assert np.max(abs(old-[t,b]))<1e-8
        if d in [2,4,16,128]:
            for L in [10000,160000]:
                verify(d,t,b,L)
    for j in [1,2,4,8,16,32,64,128,256,1024,4096,16384]:
        tv=sqrt((cosh(4*u)-1)/j)/2
        b=max(0.,norm.ppf(max(p-tv,delta))-norm.ppf(delta))
        put("menu",j,b,1+b*b/(4*u),tv,1+shift(u)**2/(4*u))
    for x in np.geomspace(1e-5,1e4,181):
        t=shift(x)
        put("unlimited",x,t,1+t*t/(4*x),1-(1-delta)*exp(-eta*x))
    for x in [.001,.04,.25,.75,5.]:
        t=shift(x)
        L=250000
        r=np.mean(rng.normal(size=L)+t>norm.isf(delta))
        se=sqrt(r*(1-r)/L)
        q=1-(1-delta)*exp(-eta*x)
        assert abs(r-q)<6*se
        put("universal_reader",x,t,r,q,1+t*t/(4*x),se,L)
    for m in [1,2,4,16,64]:
        put("linear",m,0,eta/(2*(1-(1-delta)**(1/m))))
    put("tagged",1,0,norm.sf(norm.isf(delta)-2*sqrt(u)))
    N=20000
    e=beta.ppf(.997,201,N-200)+.002
    h=beta.ppf(.003,3789,N-3789+1)-.002
    tv=sqrt((cosh(4*.26)-1)/256)/2
    t=norm.ppf(h-tv)-norm.ppf(e)
    put("design",256,t,1+t*t/(4*.26),h,e,"",N)
    save("writtenpower-data",rows)
    print(len(rows),rows[-1],shift(.25))


if __name__=="__main__":
    main()
