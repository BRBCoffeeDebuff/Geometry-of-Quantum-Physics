"""40A. Rational upper sum for the primary joint probability and test design."""
from fractions import Fraction as F
from math import ceil
from scipy.stats import binom
from common import save


def integral(lam):
    pi=F(314159,100000)
    h=F(1,500)
    step=1-h+h**2/2-h**3/6+h**4/24
    scale=10**40
    u=scale
    acc=0
    for i in range(1,30001):
        x=i*h
        t=F(u,scale)
        u=ceil(u*step)
        right=F(u,scale)
        assert right<1
        base=(x/(1-right))**3*(1+x**2/(4*pi**2))**2/(2*pi**2)
        factor=t/(1+lam*t)+t**3/(lam+t)
        acc+=ceil(scale*base*factor)
    tail=2*right*60**7/(1-F(7,60))
    return h*acc/scale+tail,tail,h


def enclose():
    lam=6200
    upper,tail,h=integral(lam)
    val=(1+F(lam,10000))*upper
    bound=ceil(val*10**9)/1e9
    assert bound<.216
    save("budgetline-bound",[dict(lambda_dual=lam,spacing=float(h),last=60,
         integral_upper=float(upper),tail_upper=float(tail),upper=bound)])


def test():
    # Hypothetical violating alternative, for power only.
    n=100000
    m=2000000
    a=.001
    b=.000005
    x=.24+a
    y=.012-a
    z=.0001-b
    alpha=.05/3
    first=int(binom.isf(alpha,n,x))+1
    last=int(binom.ppf(alpha,n,y))-1
    dark=int(binom.ppf(alpha,m,z))-1
    size=binom.sf(first-1,n,x)+binom.cdf(last,n,y)+binom.cdf(dark,m,z)
    miss=binom.cdf(first-1,n,.25-a)+binom.sf(last,n,.002+a)+binom.sf(dark,m,.00006+b)
    assert size<=.05
    save("budgetline-test",[dict(photons=n,blanks=m,photon_bias=a,blank_bias=b,
        min_hit=first,max_joint=last,max_blank=dark,size=size,miss_at_alternative=miss)])


if __name__=="__main__":
    enclose()
    test()
