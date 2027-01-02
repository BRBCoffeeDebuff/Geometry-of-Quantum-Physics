"""Independent rational bounds for the delayed Poisson kernel test in Note 63Y."""
from fractions import Fraction as F
from math import factorial

# Bound pi by Machin's formula and consecutive alternating sums.
def atan(x,n):
    return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(n+1))
pi0,pi1=F(333,106),F(355,113)
assert pi0<16*atan(F(1,5),7)-4*atan(F(1,239),8)
assert 16*atan(F(1,5),8)-4*atan(F(1,239),7)<pi1

# Bound exp(-x) at all knots by multiplying bounds for exp(-h).
h=F(1,64)
unit=10**32
q0=sum((-h)**i/factorial(i) for i in range(12))
q1=q0+h**12/factorial(12)
def knots(n):
    lo=hi=unit
    for j in range(n+1):
        yield j*h,F(lo,unit),F(hi,unit)
        lo=lo*q0.numerator//q0.denominator
        hi=-(-hi*q1.numerator//q1.denominator)

def tail(k,x):
    return sum(x**i*factorial(k)/factorial(i) for i in range(k+1))

def enclose(d):
    L=(1+d)/2
    def g(x):return 1/(1+(d+L*x)**2)
    def deriv(x):return -2*L*(d+L*x)*g(x)**2
    # Convex g for d >= 1. A midpoint tangent bounds below, a chord above.
    assert d>=1
    lower=upper=0
    a=F(0)
    prev=[(F(6),F(6)),(F(24),F(24))]
    for b,lo,hi in knots(24*64):
        if b==0:continue
        nxt=[(lo*tail(k,b),hi*tail(k,b)) for k in (3,4)]
        (u,v),(w,z)=[(p-s,q-r) for (p,q),(r,s) in zip(prev,nxt)]
        m=(a+b)/2
        t=deriv(m)
        c=(g(b)-g(a))/h
        lower+=((g(m)-m*t)*u+t*z)*unit//1
        upper-=-(((g(a)-a*c)*v+c*w)*unit)//1
        a=b
        prev=nxt
    return 2*L*lower/(3*pi1*unit),2*L*(F(upper,unit)+prev[0][1]*g(a))/(3*pi0)

assert enclose(F('9.47'))[0]>F('.01')
assert atan(1/F('31.83'),2)<pi0/100
l,r=enclose(F(1))
# The omitted low-frequency transfer times F^2/4 differs from 1 by <= 6w.
# At high frequencies exp(-w) <= (2/5)^12, and |F|^2/4 <= 1/w^4.
a,b=F('.001'),12
eta=4*(a+F(1,3*b**3))/pi0
high=4*F(2,5)**12/(3*pi0*b**3)
score0=l-4*(a+3*a*a)/pi0-high
score1=r-4*(a-3*a*a)/pi1+high
assert F('.07228')<score0<score1<F('.07230')
assert eta<F('.00152') and (score0-eta)/(1-eta)>F('.07086')
print('Verified waiting bounds, projected score, missing norm and band error.')
