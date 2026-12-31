"""45S. Rational enclosures for the 15 support comparisons and the phase correction."""
from fractions import Fraction as F
from math import factorial


def expminus(x):
    # Alternating tail is decreasing from term 4 on for 0 <= x <= 3.81.
    assert 0<=x<=F(381,100)
    u=sum((-x)**j/factorial(j) for j in range(33))
    return u-x**33/factorial(33),u


def tail(x,i):
    p,q=expminus(x)
    z=sum(x**j/factorial(j) for j in range(i))
    return 1-q*z,1-p*z


def check():
    mu=F(38,10)
    f=[tail(mu,i) for i in range(5)]
    h=[tail(mu/2,i) for i in range(5)]
    z={}
    for i in range(5):
        for j in range(i,5):
            z[i,j]=tuple(((f[i][m]+f[j][m])/2,h[i][m]*h[j][m]) for m in (0,1))
            P,Q=F(381,100),F(379,200)
            hi=(tail(P,i)[1]+tail(P,j)[1])/2-tail(Q,i)[0]*tail(Q,j)[0]
            assert hi<F(647468,10**6)
    (r,c),(R,C)=z[1,4]
    (x,y),(X,Y)=z[2,3]
    assert R<F(4,5)<x and C<y
    k,K=(x-R)/(Y-c),(X-r)/(y-C)
    assert 0<k<K<1 and 16*expminus(F(381,200))[0]>2
    b,B=r-K*C,R-k*c
    assert all(v[1][0]-k*v[0][1]<b-F(2,1000)
               for pair,v in z.items() if pair not in [(1,4),(2,3)])
    assert F(15562475,10**8)<(F(4,5)-B)/K<(F(4,5)-b)/k<F(15562476,10**8)
    for x,limit in [(F(381,100),F(497,10**6)),(F(381,200),F(24,10**7))]:
        assert 2*tail(x,18)[1]<limit**2


if __name__=="__main__":
    check()
    print("Rational checks passed")
