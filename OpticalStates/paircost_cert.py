"""40E. Verify a polynomial witness against the full function space."""
from fractions import Fraction as F
from math import isqrt,ceil
from common import save,read

S=10**18
pi=F(3141592653589793238,S)
f=F(isqrt(288*pi.numerator*S*(S//pi.denominator)),S)
assert f*f<=288*pi and (f+F(100,S))**2>288*(pi+F(1,S))


def up(x):
    assert x>=0
    return F(1+isqrt(x.numerator*S*S//x.denominator),S)


def metric(n,m):
    if (n-m)%2==0:
        return 2/(pi*(n+m)*(n+m+2)*(1-(n-m)**2))
    if abs(n-m)==1:
        return F((1 if n%2 else -1)*(n-m),2*(2*n+1)*(2*m+1))
    return F(0)


def check(rows,M=256):
    # Derivatives expanded in ordinary shifted Legendre polynomials, no
    # normalization radicals in the metric.
    x=[F(0)]+[F(r["units"])/10**12 for r in rows]
    delta=F(rows[0]["delta"])
    mu=F(rows[0]["multiplier"])/10**12
    N=len(x)-1
    assert 4<=N<=M//2 and 0<=mu<1000
    nu=sum(up(sum(x[i]**2/(2*i+1) for i in range(j,N+1,2))) for j in (1,2))
    assert nu<2
    obj=F(0)
    blank=F(0)
    res=[F(0),F(0)]
    for n in range(1,M+1):
        l=(1 if n%2 else -1)*f*(metric(n,3)-metric(n,1))/10
        q=sum(metric(n,i)*x[i] for i in range(1,N+1))
        if n<=N:
            obj+=l*x[n]
            blank+=q*x[n]
        res[n%2]+=(2*n+1)*(l-mu*q)**2
    # K perturbation <= 1e-18, load perturbation < 1e-15.
    eps=F(1,10**14)
    tail=(F(8,3)*(f/5+mu*sum(map(abs,x))))**2/(2*M**6)
    norm=up(max(res)+tail)+eps
    assert obj>eps and blank>0
    top=(mu*up(delta*(blank+eps))+norm)**2
    bottom=(obj-eps)**2/max(nu**2,(blank+eps)/delta)
    lo=(bottom*10**10//1)/1.e10
    hi=ceil(top*10**10)/1.e10
    assert lo<=hi and (delta!=F(1,100) or hi<lo*1.001)
    return dict(delta=float(delta),degree=N,M=M,lower=lo,upper=hi,
                rel=hi/lo-1,tail_square=float(tail),cost=float(nu),blank=float(blank))


def enclose():
    rows=read("paircost-trial")
    keys=list(dict.fromkeys(r["delta"] for r in rows))
    save("paircost-bound",[check([r for r in rows if r["delta"]==d]) for d in keys])


if __name__=="__main__":
    enclose()
