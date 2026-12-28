"""Rational bounds on the fourth-order change and a finite interval of nonzero signal."""
from fractions import Fraction as F
from math import pi
from scipy.integrate import quad


def log_bounds(p,count=256):
    # log(1+1/p)=2 arctanh(1/(1+2p)); bound the positive tail by a geometric sum.
    x=1/(1+2*p)
    lower=2*sum(x**(2*k+1)/(2*k+1) for k in range(count))
    err=2*x**(2*count+1)/((2*count+1)*(1-x*x))
    return lower,lower+err


def bounds(p):
    g=lambda L: F(1,4)-3*p*((1+p)*(1+3*p)*L-F(5,2)-3*p)
    lo,hi=log_bounds(p)
    return g(hi),g(lo)


if __name__=='__main__':
    values=[]
    for p in [F(9,20),F(1,20),F(1,4),F(7,20),F(3,20)]:
        lo,hi=bounds(p)
        direct=quad(lambda x:3*(1-x)**2*(x/(x+float(p))-.5)**2,0.,1.,epsabs=1e-14,epsrel=1e-13)[0]
        assert abs(float(lo)-direct)<1.e-13
        print('p and f',p,float(lo),float(hi))
        values.append((lo,hi))
    A,B,C=values[:3]
    low=A[0]+B[0]-2*C[1]
    high=A[1]+B[1]-2*C[0]
    assert low>0
    # 3 < pi < 22/7. V = 1/12 - 1/(2*pi**2).
    lower=low*F(1,100)*(F(1,12)-F(1,18))
    upper=high*F(1,100)*(F(1,12)-F(49,968))
    print('Positive frequency contrast',float(low),float(high))
    print('Magnitude of leading coefficient',float(lower),float(upper))
    print('Floating reference',float(low)*.01*(1/12-1/(2*pi*pi)))
    t=F(1,1000)
    # Divide the pair of degree-six tails by T^4, then bound at the interval endpoint.
    L=F(11,5)
    error=2*L**6*t*t/(720*(1-L*t/7))
    print('Uniform absolute error divided by T^4',float(error))
    assert error<lower
