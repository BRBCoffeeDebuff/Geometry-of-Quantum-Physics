"""Rational certificates for the numerical separations in 64R and 64U.
Uses only the standard library, no simulation files or optimized parameters.
"""
from fractions import Fraction as F
from math import factorial


def arctan(x,n):
    return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(n+1))


pi0=16*arctan(F(1,5),19)-4*arctan(F(1,239),20)
pi1=16*arctan(F(1,5),20)-4*arctan(F(1,239),19)
assert F('3.14159265358979323846264338')<pi0<pi1<F('3.14159265358979323846264339')


def logbounds(y):
    # ln(y) = 2 atanh(t). Sum the tail with a geometric majorant.
    t=(y-1)/(y+1)
    assert 0<t<1
    base=2*sum(t**(2*k+1)/(2*k+1) for k in range(30))
    return base,base+2*t**61/(61*(1-t*t))


# 64R. Bound |sin(pi * 153 log(9/7) / log(3))| by the distance to 35 pi.
a,b=logbounds(F(9,7))
c,d=logbounds(F(3))
err=max(abs(153*a/d-35),abs(153*b/c-35))
assert F(4,5)*F(7,9)*pi1*err<F('.000574')
# cosh(t) <= 1/(1-t^2) by its positive Taylor expansion here.
assert 0<d/306<1
assert F(4,5)/(1+1/(1-(d/306)**2))>F('.39999')


def trig(x,order,n):
    # order 0 or 1 for cosine or sine
    return sum((-1)**k*x**(2*k+order)/factorial(2*k+order) for k in range(n+1))


def ranges(lo,hi):
    # On this short interval sine increases and cosine decreases.
    assert 0<lo<=hi<pi0/4
    s0,s1=trig(lo,1,9),trig(hi,1,10)
    c0,c1=trig(hi,0,9),trig(lo,0,10)
    u0,u1=1-s1/lo,1-s0/hi
    v0,v1=1-c1,1-c0
    assert min(s0,c0,u0,v0)>0
    # Separate the signed terms for the integral J.
    j0=1-(pi1-lo)*u1/pi0+((pi0/2-hi)*v0+lo**2*s0/2)/pi1
    j1=1-(pi0-hi)*u0/pi1+((pi1/2-lo)*v1+hi**2*s1/2)/pi0
    # Integrate just the bright half of the proposed density.
    lower=1+((pi0-hi)*v0/hi+lo*s0)/2-pi1*u1/(2*lo)
    upper=1+((pi1-lo)*v1/lo+hi*s1)/2-pi0*u0/(2*hi)
    return j0,j1,lower/2,upper/2


q=F(99,100)
l=F('.3201919647944')
r=F('.3201919647945')
assert q*ranges(l,l)[1]<1<q*ranges(r,r)[0]
_,_,x,y=ranges(l,r)
assert F('.58950396744')<q*x<q*y<F('.58950396746')
# Compare with the ordinary filter without a floating-point square root.
assert (F('.56334286')-F(1,2))**2*pi1**2<4*q*(1-q)
assert 4*q*(1-q)<(F('.56334288')-F(1,2))**2*pi0**2
print("Verified 64R defect and distance, 64U root, optimal half mass and filter gap.")
