"""Rational enclosures for the positive barycentric coordinates in 64C."""
from fractions import Fraction as F
from math import factorial
# For e^-x use degree 15 and 16 at x/256 and eight squarings.
def exp_bounds(x):
    x=F(x)/256
    assert 0<=x<=1
    t=sum((-x)**k/factorial(k) for k in range(16))
    scale=10**22
    lo=int(t*scale)
    hi=int((t+x**16/factorial(16))*scale)+1
    for _ in range(8):
        lo=lo*lo//scale
        hi=-(-hi*hi//scale)
    return F(lo,scale),F(hi,scale)
def H(j,r):
    t=F('.12')*j*r
    a,b=exp_bounds(t)
    c,d=exp_bounds(20*t)
    e,f=exp_bounds(t/100)
    return ((a+c)*(1-f)*50/t,(b+d)*(1-e)*50/t)
def sub(u,v):return u[0]-v[1],u[1]-v[0]
def mul(u,v):
    p=[a*b for a in u for b in v]
    return min(p),max(p)
def det(u,v):return sub(mul(u[0],v[1]),mul(u[1],v[0]))
def point(j):return [H(F(j),r) for r in (1,2)]
def vec(a,b):return [sub(p,q) for p,q in zip(a,b)]
a,b,c,d=map(point,['.05','.5','40','1'])
u,v,w=vec(a,c),vec(b,c),vec(d,c)
den=det(u,v)
assert den[0]*den[1]>0
def ratio(n):return mul(n,(1/den[1],1/den[0]))
x,y=ratio(det(w,v)),ratio(det(u,w))
z=sub(sub((F(1),F(1)),x),y)
for p,lower in zip([x,y,z],['.092295','.644899','.262804']):
    assert F(lower)<p[0]<=p[1]<F(lower)+F('.000001')
print('All three exact weights positive in claimed brackets.')
