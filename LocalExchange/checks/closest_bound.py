"""Rigorous enclosure for 63Q at separation two. Only integer and rational operations."""
from fractions import Fraction as F
from math import factorial,isqrt

def trig(x,odd):
    def partial(n):
        return sum((-1)**k*x**(2*k+odd)/factorial(2*k+odd) for k in range(n+1))
    return partial(13),partial(14)
def slope(x):
    # Derivative of 2 sin(x/2) sin(x)/x, removing the positive factor 2/x**2.
    a,b=trig(x/2,1)
    c,d=trig(x,1)
    e,f=trig(x/2,0)
    g,h=trig(x,0)
    assert min(a,c,e,g)>0
    return x*(e*c/2+a*g)-b*d,x*(f*d/2+b*h)-a*c
l,r=F('1.4464766823417'),F('1.4464766823418')
assert slope(l)[0]>0>slope(r)[1]
def peak(x,end):
    return 2*trig(x/2,1)[end]*trig(x,1)[end]
# Numerators increasing on this bracket.
L,R=F('0.908010616213'),F('0.908010616215')
assert L<peak(l,0)/r<peak(r,1)/l<R
# At the quarter-width knots count paths with 0, 1, 2 phase shifts.
knots=[[0]*3 for _ in range(9)]
for i,a in enumerate((0,1,1,0)):
    for j,b in enumerate((0,1,1,0)):
        knots[i+j+1][a+b]+=1
N=100000
unit=10**15
def enclosure(M,upper):
    u=2*M**2-1
    assert 0<u<1
    loss=(0,1-u,2*(1-u*u))
    def prod(v,w):
        # Each nonnegative pair contributes 1-cos((i-j)*alpha).
        x=unit*sum(a*b*loss[abs(i-j)] for i,a in enumerate(v) for j,b in enumerate(w))
        return -(-x//1) if upper else x//1
    total=0
    for v,w in zip(knots,knots[1:]):
        A,B,C=prod(v,v),prod(v,w),prod(w,w)
        # Bernstein coefficients of the quadratic in each subinterval.
        x=A*N*N
        second=A-2*B+C
        for i in range(N):
            y=x+(B-A)*N+second*i
            z=2*y-x+second
            total+=isqrt(max(x,y,z))+1 if upper else isqrt(min(x,y,z))
            x=z
    # Scale chosen so the returned quotient is a rigorous rational bound.
    return F(total,16*N*N*isqrt(unit)) if upper else F(total,16*N*N*(isqrt(unit)+1))
low=(1+enclosure(R,False))/2
high=(1+enclosure(L,True))/2
assert F('0.718099')<low<high<F('0.718103')
print("Bounds on success",low,high,float(low),float(high))
