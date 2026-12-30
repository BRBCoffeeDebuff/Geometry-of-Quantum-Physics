"""48J. Exact first transfer band of a passive two-mode splitter."""
from math import comb,sqrt,asin,exp
from fractions import Fraction as F
import numpy as np
from scipy.linalg import expm
from scipy.stats import binom
from finitering import spin
from common import save


def integer_sums(n,k,T):
    # Coefficients at powers of -1/(n-1), with common denominator (n-1)^k.
    q=n-1
    g,y=0,0
    for r in range(k+1):
        sign=(-1 if r%2 else 1)
        g=g*q+sign*T[k][r]*T[n-k][r]
        y=y*q+sign*T[k][r]*T[n-k][r+1]
    return g,(k+1)*y


def certificate(n):
    T=[[comb(k,r) for r in range(k+1)] for k in range(n+1)]
    denom=1
    ratios=[]
    g=F(1)
    y=F(0)
    for k in range((n+1)//2):
        G,Y=integer_sums(n,k,T)
        y+=F(n-2*k,n)*g
        L=F((k+1)*(n-k),n)
        assert g*denom==G and y*denom*n==Y
        ratio=y*y/L
        assert ratio==1 if k==0 else ratio<1
        ratios.append(ratio)
        g-=F(n-2*k-1,n-1)/L*y
        denom*=n-1
    mirror=[ratios[min(k,n-1-k)] for k in range(n)]
    p=F(n-1,n)**(n-1)
    nextbest=max(mirror[1:-1],default=F(0))
    return dict(N=n,edge=float(p),best_inside=float(nextbest*p),ratio=float(nextbest),
                where=mirror.index(nextbest) if nextbest else -1,
                quarter=float(p*mirror[n//4])),[float(p*r) for r in mirror]


def direct(n,t):
    B=spin(n)[1].toarray()
    W=expm(-2j*asin(sqrt(t))*B)
    return abs(np.diag(W,-1))**2


def large_bound():
    # Conservative elementary constants in the proof.
    r=.505
    assert .5*(256/255)**2<r
    L=1-r/4
    E=r*exp((r/2+2*6.55/255)/L)
    assert E<.717
    assert sqrt(.717/(.9*L))+45/256/sqrt(256/5)<.99


def trial():
    a=.10+.005
    b=1-(31/32)**31-.005
    for n in range(1,1000):
        k=int(binom.ppf(.99,n,a))+1
        alpha=binom.sf(k-1,n,a)
        beta=binom.cdf(k-1,n,b)
        if max(alpha,beta)<.01:break
    assert max(alpha,beta)<.01
    save("onemove-test",[dict(n=n,cut=k,alpha=alpha,beta=beta,high=a,mixer=b)])


if __name__=="__main__":
    large_bound()
    trial()
    records=[dict(N=1,edge=1.,best_inside=0.,ratio=0.,where=-1,quarter=1.)]
    cases=[]
    check=[]
    for n in [*range(2,257),513]:
        row,p=certificate(n)
        records.append(row)
        if n in (5,16,32,127,256,513):
            cases.extend(dict(N=n,k=k,prob=val) for k,val in enumerate(p))
        if n in (*range(2,21),32,64,127):
            err=max(abs(direct(n,1/n)-p))
            assert err<1.e-8
            check.append(dict(N=n,maxerr=err))
    alt=[]
    for n in (1,3,4,5,16,31,32):
        for t in (0.,1/n,.5,.9,1.):
            y=direct(n,t)
            assert max(abs(y-y[::-1]))<1.e-8
            alt.append(dict(N=n,t=t,edge=y[0],max=y.max(),where=y.argmax()))
    save("onemove-data",records)
    save("onemove-splits",cases)
    save("onemove-check",check)
    save("onemove-control",alt)
