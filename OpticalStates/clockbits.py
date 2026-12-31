"""51U. Finite classical outputs for a rotating list."""
from math import pi,sin,cos,tan,atanh,sqrt,log
from functools import lru_cache
import numpy as np
from scipy.linalg import eigh
from scipy.special import roots_legendre,gammaln
from common import save


@lru_cache(None)
def rule(n):
    return roots_legendre(2*n+48)


def fixed(m,k,n,method):
    j=np.arange(n+1)
    if method=="sine":
        c=np.sin(pi*(j+1)/(n+2))
    else:
        c=np.exp(gammaln(n+1)-gammaln(j+1)-gammaln(n+1-j)-n*log(2))
    c/=np.linalg.norm(c)
    assert abs((c*c)@j-n/2)<1.e-9
    a,b=pi/m,pi/k
    # Exact coefficient formula for the overlap with a uniform quantizer.
    ac=np.correlate(c,c,mode="full")[n:]
    e=1-(ac[0]+2*ac[1:]@(np.sinc(j[1:]/m)*np.sinc(j[1:]/k)))/m
    x,w=rule(n)
    direct=0.
    cuts=[0.,abs(a-b),min(a+b,pi),pi]
    for l,h in zip(cuts,cuts[1:]):
        if h<=l:
            continue
        t=(h+l+(h-l)*x)/2
        p=abs(np.polynomial.polynomial.polyval(np.exp(1j*t),c))**2
        # Circular length of intersection of the two intervals.
        length=sum(np.maximum(0,np.minimum(a,t+b+r)-np.maximum(-a,t-b+r))
                   for r in [-2*pi,0,2*pi])
        direct+=w@(p*(1-length/(2*b)))*(h-l)/(2*pi)
    assert abs(direct-e)<1.e-8
    if k==m:
        assert direct>=1/(24*pi*n)-1.e-10 if n>=m/(4*pi) else direct>0
        if method=="sine":
            assert direct<=m*pi/(4*(n+2))+1.e-10
    assert direct>=1-k/m-1.e-10
    return dict(m=m,k=k,n=n,method=method,B=n/2,risk=direct,series=e,
                gap=abs(e-direct),scaled=n*direct/2)


def finite(n):
    j=np.arange(n)
    W=np.eye(n)-np.sinc((j[:,None]-j)/2)/2
    val,U=eigh(np.diag(j)+3.7637*W,subset_by_index=[0,0])
    c=U[:,0]
    M=np.exp(-2j*pi*np.outer(j,j)/n)/sqrt(n)
    assert max(abs((M.conj().T@M-np.eye(n)).ravel()))<1.e-9
    # Integrate conditional risk on each arc between changes of the decoder.
    cuts=np.unique(np.round(np.r_[0,2*pi,(2*pi*j/n+pi/2)%(2*pi),
                              (2*pi*j/n-pi/2)%(2*pi)],12))
    x,w=roots_legendre(24)
    u=(cuts[1:,None]+cuts[:-1,None]+np.diff(cuts)[:,None]*x)/2
    prob=abs((np.exp(1j*np.outer(u.ravel(),j))*c)@M)**2
    wrong=np.cos(u.ravel()[:,None]-2*pi*j/n)<0
    err=(prob*wrong).sum(axis=1).reshape(u.shape)
    direct=np.diff(cuts)@err@w/(4*pi)
    assert abs(direct-c@W@c)<1.e-8
    return dict(records=n,B=j@(c*c),finite=direct,arc=c@W@c)


def main():
    rows=[fixed(m,k,n,method) for m in [2,3,7] for k in [m-1,m,m+1]
          for method in ["sine","binomial"] for n in [2,4,8,16,32,64,128,256]]
    save("clockbits-data",rows)
    save("clockbits-fourier",[finite(n) for n in [2,3,4,8,16,32,64,128,256]])
    rates=[]
    for m in [2,3,7]:
        for k in [m+1,2*m,4*m,8*m,64*m]:
            a,b=pi/m,pi/k
            r=tan(b/2)/tan(a/2)
            lo=2*pi*tan((a-b)/2)
            hi=pi*pi/(k*atanh(r))
            best=2*pi*tan(a/2)
            assert lo<hi<best
            rates.append(dict(m=m,k=k,achievable=lo,upper=hi,unlimited=best))
    save("clockbits-rates",rates)
    print(max(q["gap"] for q in rows))


if __name__=="__main__":
    main()
