"""Independent 64H checks using rational bounds on the finite-band integrals."""
from fractions import Fraction as F
from math import factorial

def atan(x,n):
    return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(n+1))
pi0,pi1=F('3.14159265358979323846'),F('3.14159265358979323847')
assert pi0<16*atan(F(1,5),19)-4*atan(F(1,239),20)
assert 16*atan(F(1,5),20)-4*atan(F(1,239),19)<pi1

def series(x,n,odd):
    return sum((-1)**i*x**(2*i+odd)/factorial(2*i+odd) for i in range(n+1))
lo,hi=pi0/F('2.2'),pi1/F('2.2')
h=F('.1')
# All arguments in [0,0.3] so alternating truncations and monotonicity apply.
c0,c1=series(hi*h,7,0),series(lo*h,8,0)
s0,s1=series(2*lo*h,7,1),series(2*hi*h,8,1)
# K integrates the squared sine-weighted upper tail over the band.
k0=(h*(1+2*c0*c0)-3*s1/(2*lo))/(4*h*h*hi*hi)
k1=(h*(1+2*c1*c1)-3*s0/(2*hi))/(4*h*h*lo*lo)
assert 0<k0<k1
p0,p1=(1+s0/(2*h*hi))/2,(1+s1/(2*h*lo))/2
assert F('.99323')<p0<p1<F('.993231')
m=F('1.111')
for eta,lower in [('1','1.463770'),('.85','1.246017'),('.70','1.027625')]:
    e=F(eta)
    def bound(p,k):
        x=m*e-F('.03')*e**2*(1+2*h/3-k)/2
        y=m*e*p
        return (8*x+4*y)/9
    a,b=bound(p0,k0),bound(p1,k1)
    assert F(lower)<a<b<F(lower)+F('.000001')
    if e==F('.85'):assert a-m>F('.135')
    if e==F('.70'):assert 4*m*e/3<m
    print(eta, 'capture, minimum from the linear comparison in',lower,'to',float(F(lower)+F('.000001')))
