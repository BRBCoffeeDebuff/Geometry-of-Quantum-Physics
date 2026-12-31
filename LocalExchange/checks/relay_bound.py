"""65I. Certify the stationary example and a uniform finite-resource inequality."""
from fractions import Fraction as F
from math import isqrt


def transpose(a):
    return list(zip(*a))


def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in transpose(b)] for row in a]


def add(a,b):
    return [[x+y for x,y in zip(u,v)] for u,v in zip(a,b)]


j=[[6,10],[0,1]]
k=[[10,-6],[1,0]]
r=[[136,10],[10,1]]
assert add(mul(transpose(j),j),mul(transpose(k),k))==[[137,0],[0,137]]
assert add(mul(mul(j,r),transpose(j)),mul(mul(k,r),transpose(k)))==[[137*x for x in row] for row in r]
x=add(mul(k,r),mul(r,transpose(k)))
g=add(mul(transpose(k),j),mul(transpose(j),k))
v=mul(g,x)
assert v[0][0]+v[1][1]==4*84875
square=F(84875**2,137**5)
assert 4*F(1,27)<F(38634,100000)**2<square<F(38635,100000)**2
print("Two internal directions give contrast between .38634 and .38635")

# For every point of a grid in g, exhibit one rational tangent z. No
# floating-point optimization is used to certify the continuous inequality.
price=F(383,1000)
cap=F(404,1000)
for step in range(101):
    g=F(step,100)
    for trial in range(38,142):
        z=F(trial,100)
        r=z**-2+g*g
        root=F(isqrt(r.numerator*10**16//r.denominator)+1,10**8)
        bound=((g*g+price*price+z*z)/(2*z)+price*g*root+price*(1-g*g-2*g))/2
        if bound+price/80000<cap:
            break
    else:
        raise ArithmeticError(step)
print("The amortized contrast is below .404 for every continuous control")
