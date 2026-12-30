"""48C. Reference-sensitive error on an entire additive measurement."""
from math import pi,sqrt,log,ceil,exp
from itertools import combinations_with_replacement
import numpy as np
from scipy.special import ndtr
from scipy.integrate import quad
from scipy.optimize import minimize
from scipy.stats import binom
from common import save


def allocations(M,K):
    return np.array([np.bincount(row,minlength=M) for j in range(K+1)
                     for row in combinations_with_replacement(range(M),j)],float)


def protocol(M,K,e):
    # h=1. Reserve e^(3/2) for labeling the total.
    g=e*(1-sqrt(e))
    V=K*K/(-2*log(1-g))
    r=ceil(4*log(2/e**3))
    S=M+2*r/3+1/(3*r)
    t=1-1/(2*r*S)
    d=sqrt(2/S)
    w=d/2
    n=(pi**2/w**2+w*w*(1/3-2/pi**2)/4-1)/2
    ds=(V+1/(4*V)-1)/2
    noise=sqrt((1-t)/2)
    def tail(z):
        return np.cos(pi*z/2)**2*ndtr((-d/2+sqrt(t)*w*z/2)/noise)
    err=2*quad(tail,-1,1,epsabs=1.e-25)[0]
    bound=exp(-r/4)
    assert err<=bound and g+sqrt(2*bound)<=e
    return dict(M=M,K=K,eps=e,g=g,V=V,r=r,margin=d/4,sigma=noise,innererr=err,estimate=bound,
                collective=n,difference=(M-1)*ds,scaled=(n+(M-1)*ds)*e/M,
                limit=K*K/4,upper=g+sqrt(2*bound))


def direct(K,p,rng):
    # Attach a different, generally nonorthogonal reference qubit state to each configuration.
    N=len(p)
    v=rng.normal(size=(N,2))+1j*rng.normal(size=(N,2))
    v/=np.linalg.norm(v,axis=1)[:,None]
    psi=(np.sqrt(p)[:,None]*v).ravel()
    rho=np.outer(psi,psi.conj())
    out=rho*np.kron(K,np.ones((2,2)))
    return np.abs(np.linalg.eigvalsh(rho-out)).sum()/2


def checks():
    rng=np.random.default_rng(4803)
    rows=[]
    for M,k in [(8,2),(3,3),(5,1),(5,3)]:
        q=allocations(M,k)
        for s in range(1,k+1):
            x=q[q.sum(axis=1)==s]
            B=((x[:,None,:]-x[None,:,:])**2).sum(axis=2)
            N=len(x)
            extreme=np.max(x,axis=1)==s
            p=extreme/M
            for g in [protocol(M,k,.05)["g"],.999]:
                G=np.exp(B*log(1-g)/(2*k*k))
                extremal=(1-1/M)*(1-exp((s/k)**2*log(1-g)))
                ans=minimize(lambda z:z@G@z,np.full(N,1/N),jac=lambda z:2*G@z,
                             bounds=[(0.,1.)]*N,
                             constraints=[dict(type="eq",fun=lambda z:z.sum()-1,
                                               jac=lambda z:np.ones(N))],
                             method="SLSQP",options={"ftol":1.e-13,"maxiter":1000})
                assert ans.success
                worst=1-ans.fun
                ref=direct(G,ans.x,rng)
                scalar=direct(G,p,rng)
                pair=direct(G,np.eye(N)[[0,-1]].mean(axis=0),rng)
                assert max(abs(worst-ref),abs(scalar-extremal))<1.e-7
                if g<.1:
                    assert abs(worst-extremal)<1.e-7
                rows.append(dict(M=M,K=k,s=s,states=N,g=g,worst=worst,reference=ref,
                                 extremes=scalar,pair=pair,hidden=1-1/M))
    save("sumchannel-data",rows)


def failures():
    rng=np.random.default_rng(73)
    q=allocations(8,2)
    x=q[q.sum(axis=1)==2]
    N=len(x)
    p=(np.max(x,axis=1)==2)/8
    u=np.zeros(N)
    u[np.where(p>0)[0][:4]]=pi
    phase=np.exp(1j*u)
    rows=[]
    for name,K,bad in [("ideal",np.ones((N,N)),0.),("phase",np.outer(phase,phase.conj()),0.),
                       ("stored",np.eye(N),0.),("wrong",np.ones((N,N)),1.)]:
        td=direct(K,p,rng) if not bad else 1.
        ret=float(np.real(p@K@p))
        assert abs(td-max(bad,1-ret))<1.e-8
        rows.append(dict(model=name,label_error=bad,visibility=abs(K[0,-1]),
                         source_return=ret,trace_distance=td))
    save("sumchannel-fault",rows)


def trial():
    a=.05+.002
    b=1-1/8-.002
    for n in range(1,1000):
        cut=int(binom.ppf(.99,n,a))+1
        e1=binom.sf(cut-1,n,a)
        e2=binom.cdf(cut-1,n,b)
        if max(e1,e2)<.01:
            break
    assert max(e1,e2)<.01
    save("sumchannel-test",[dict(n=n,cut=cut,alpha=e1,beta=e2,good=a,hidden=b)])


if __name__=="__main__":
    checks()
    failures()
    trial()
    save("sumchannel-cost",[protocol(M,2,e) for M in (8,128,8192)
                           for e in (.1,.05,.01,.001,1.e-4,1.e-6)])
