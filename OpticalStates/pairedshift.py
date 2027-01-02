"""One pointer reaches the gate. The spacing of two moving pointers keeps the date."""
from functools import lru_cache
import numpy as np
from scipy.optimize import brentq
from common import save

P=2*np.pi


@lru_cache(None)
def price(c):
    if c==1:
        return np.pi
    if c==0:
        return 0.
    def fidelity(l):
        return l*(l+P)*(np.log1p(P/l)/P)**2
    t=brentq(lambda l:fidelity(l)-c,1.e-13,1.e6,xtol=1.e-14)
    return c*P/np.log1p(P/t)-t


def pointer(n,c):
    theta=P*np.arange(n)/n
    def coeff(l):
        a=1/(theta+l)
        return a/np.linalg.norm(a)
    if c==1:
        return np.ones(n)/np.sqrt(n)
    if c<=1/n:
        return np.eye(1,n)[0]
    t=brentq(lambda l:np.sum(coeff(l))**2/n-c,1.e-13,1.e7,xtol=1.e-14)
    return coeff(t)


def weights(N,kind):
    t=np.arange(N)/N
    p={"exp":np.exp(-t),"flat":np.ones(N),"shaped":1-np.cos(2*np.pi*t),
       "alternating":np.arange(N)%2}[kind]
    return p/p.sum()


def packet(p):
    N=len(p)
    A=np.zeros(2*N)
    A[-np.arange(1,N+1)]=np.sqrt(p)
    weights=abs(np.fft.fft(A,norm="ortho"))**2
    # All discrete choices of floor, updated by the mass wrapping past 2 pi.
    base=weights@np.arange(2*N)/(2*N)
    choices=base+np.arange(2*N)/(2*N)-np.r_[0.,np.cumsum(weights[:0:-1])]
    pivot=np.argmin(choices)
    return A,P*choices[pivot],int(pivot)


def verify(N,kind,c):
    p=weights(N,kind)
    A,price_a,pivot=packet(p)
    coeff=pointer(N,c)
    B=np.fft.ifft(coeff,norm="ortho")
    def shift(n,offset):
        k=np.arange(n)
        V=np.exp(2j*np.pi*np.outer(k,k)/n)/np.sqrt(n)
        x=P*((k+offset)%n)/n
        return (V*np.exp(-1j*x))@V.conj().T,(V*x)@V.conj().T
    U,X=shift(2*N,pivot)
    V,Y=shift(N,0)
    err=max(abs(A@X@A-price_a),abs(B.conj()@Y@B-abs(coeff)**2@(P*np.arange(N)/N)))
    psi=np.outer(A,B)
    check=psi.copy()
    d=(np.arange(N)[None,:]-np.arange(N)[:,None])%N
    old=np.zeros(N)
    retained=0.
    target=abs(B)**2
    for j in range(1,N+1):
        psi=U@psi@V.T
        check=U@check@V.T
        hits=abs(check[:N])**2
        correct=hits[d==j%N].sum()
        err=max(err,abs(hits.sum()-p[j-1]),abs(correct-p[j-1]*max(c,1/N)))
        check[:N]=0.
        now=np.bincount(d.ravel(),weights=abs(psi[:N].ravel())**2,minlength=N)
        err=max(err,max(abs(now-old-p[j-1]*np.roll(target,j))))
        old=now
        if j==1:
            # Insert an actual new-date projection on a separate basis branch.
            mark=np.zeros_like(psi)
            mark[0,1]=1
            for _ in range(N-1):
                mark=U@mark@V.T
                retained=max(retained,abs(1-(abs(mark[:N][d==1])**2).sum()))
    assert max(err,retained)<1.e-8
    return dict(N=N,kind=kind,c=c,identity=err,retention=retained,
                stopped_wrong=abs((U@np.eye(2*N)[0])[1])**2)


def run(n,q,kind,c):
    p=weights(n,kind)
    _,ca,_=packet(p)
    a=pointer(n,c)
    cb=(a*a)@(P*np.arange(n)/n)
    return dict(N=n,q=q,kind=kind,requested=c,accuracy=a.sum()**2/n,
                arrival=ca,reading=cb,all_launch=q*(ca+cb),always_active=q*ca+cb,
                smooth_limit=q*price(c))


K=("flat","exp","shaped","alternating")
C=(0.,.7,.95,1.)
tests=[verify(n,k,c) for n in (4,8,16,32) for k in K for c in C]
rows=[run(2**j,q,k,c) for j in (3,5,7,9,11,13,15) for q in (1.,-np.expm1(-1.))
      for k in K for c in C]
save("pairedshift-data",rows)
save("pairedshift-checks",tests)
print(len(rows),len(tests),max(t["identity"] for t in tests),max(t["retention"] for t in tests))
print([price(c) for c in C])
print(next(r for r in rows if r["N"]==32768 and r["q"]<1 and
           r["kind"]=="exp" and r["requested"]==.95))
