"""64L. Rational checks of the ideal reference design, no simulation."""
from fractions import Fraction as F
from math import factorial

n,B=4096,8192
d=F(441,100) # 4.41 rounded upward
Y=F(85,100)
# For the moment bound use d=4.41, a slightly smaller endpoint statistic.
# x = .024*(W-.85) with common denominator D.
D=125*10000*n
tot=0
weight=1
for k in range(n+1):
    num=3*(max(100*abs(n-2*k)-441,0)**2-8500*n)
    # Degree-four upper Taylor polynomial for exp(-x) for x>=0.
    # For x<0 add x^4/24 times .01 (x has magnitude <= .0204).
    poly=sum((-num)**i*D**(4-i)*(24//factorial(i)) for i in range(5))
    tot += weight*(100*poly+int(num<0)*num**4)
    weight = weight*(n-k)//(k+1)
mgf=F(tot,2**n*2400*D**4)
assert B*(1-mgf) > F(461,100)
def lower_exp(x):
    return sum(x**j/factorial(j) for j in range(60))

assert lower_exp(F(461,100))>100
assert 2*B/lower_exp(F(360**2,2*n)) < F(23,10000)
# Variance bound for the average squared prefix, estimated by summing
# 2 min(i,j)*(min(i,j)-1) over ordered pairs of prefix indices 0...n-1.
var=F(sum(2*i*(i-1)*(2*(n-i)-1) for i in range(n)),n*n*B)
assert var/(2300-F(n-1,2))**2 < F(11,1000)
# Bound the formulas applied to ideal payments, using log(200)<5.30.
assert lower_exp(F(53,10))>200
v=(B*d*d+F(53,10)*32*d*d)/(n*B*F(15,16))
assert v<F(517,100000) and v<F(72,1000)**2 and 2300<48**2
bound=1+v+2*d/n-Y+F(8,10**6)*(48+d+(360+d)*F(72,1000))**2+F(53,10)*250000/(B*n)
assert bound<F(1,4)
print('mgf exponent lower',float(B*(1-mgf)),'split limit upper',float(bound))
print('Ideal pass probability exceeds .966 if all specified routing and readout assumptions hold.')
