"""51P. Moving clock alphabet via a one-sided boundary eigenvalue."""
from math import pi,sqrt
from functools import lru_cache
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.special import roots_legendre,zeta
from common import save


@lru_cache(None)
def problem(m,n,repeat=1):
    j=np.arange(n)
    d=j[:,None]-j
    W=np.eye(n)-np.sinc(d/(repeat*m))*(d%repeat==0)/m
    return j,W


def pair(m,n,t,repeat=1):
    j,W=problem(m,n,repeat)
    v,F=eigh(np.diag(j)+t*W,subset_by_index=[0,1])
    c=F[:,0]
    B=(c*c)@j
    return B,c@W@c,v,c


@lru_cache(None)
def gauss(n):
    return roots_legendre(2*n+32)


def check(m,n,t,target=None):
    B,e,v,c=pair(m,n,t)
    assert abs(B+t*e-v[0])<1.e-9 and v[1]-v[0]>=1-1.e-9
    u,w=gauss(n)
    z=np.exp(1j*pi*(1+(1-1/m)*u))
    direct=(1-1/m)*w@(abs(np.polynomial.polynomial.polyval(z,c))**2)/2
    assert abs(direct-e)<1.e-8
    D=n-np.arange(n)
    q=np.sum(abs(c)*np.sqrt(1/D+1/D**2))/pi
    denom=n-v[0]-t*t/4
    assert denom>0
    lo=v[0]-t*t*q*q/denom
    j,W=problem(m,n)
    shift=max(abs((np.diag(j)+t*W)[1:,1:]-(np.diag(j[:-1]+1)+t*W[:-1,:-1])).ravel())
    assert shift<1.e-9
    if target is None:
        target=B
    assert B<=target+1.e-11
    lower=max(0.,(lo-target)/t)
    assert lower<=e+1.e-10
    return dict(m=m,n=n,penalty=t,target=target,mean=B,upper=e,lower=lower,
                width=e-lower,integral=direct,low_eigenvalue=lo,ritz=v[0],
                spectral_gap=v[1]-v[0],q_cap=q)


def main():
    main=[]
    for m in [2,3,7]:
        for n in [32,64,128,256,512]:
            target=.5
            # Leave a slight margin on the feasible side.
            t=brentq(lambda t:pair(m,n,t)[0]-target+1.e-10,0.,12.,xtol=1.e-12)
            row=check(m,n,t,target)
            main.append(row)
            if n==512:
                print(m,row["lower"],row["upper"])
                assert row["width"]<1.e-4
    save("clockarc-data",main)
    samples=[]
    for m in [2,3,7]:
        for t in np.geomspace(.002,18.,33):
            row=check(m,192,t)
            samples.append(row)
    save("clockarc-curve",samples)
    extras=[]
    for m in [2,3,7]:
        k=m+1
        for t in [.002,.1,1.,3.,8.,16.]:
            n=36
            _,_,v,_=pair(m,k*n,t,k)
            ref=k*pair(m,n,t/k)[2][0]
            base=pair(m,k*n,t)[2][0]
            assert v[0]>=base-1.e-10 and abs(v[0]-ref)<1.e-9
            A=np.sum((np.sin(pi*np.arange(1,100001)/m)/pi)**2/np.arange(1.,100001.)**3)
            if m==2:
                assert abs(A-7*zeta(3)/(8*pi**2))<1.e-10
            scaled=((1-1/m)*t-base)/t**2
            if t==.002:
                assert abs(scaled-A)<.0002
            extras.append(dict(m=m,k=k,t=t,arc=base,fragmented=v[0],
                        exact_rescaling=ref,small_t_coefficient=A,estimated=scaled))
    save("clockarc-controls",extras)


if __name__=="__main__":
    main()
