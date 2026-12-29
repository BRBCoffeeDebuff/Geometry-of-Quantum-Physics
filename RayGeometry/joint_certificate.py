"""Exact rational bounding of the primary rate without quadrature."""
from fractions import Fraction as F
from math import comb,factorial
from common import save


def bracket(n,k):
    if n==0:
        return F(1),F(1)
    # Taylor terms decrease after the chosen truncation uniformly on [-1,1].
    assert k%2==0 and 2*k>2*n
    u=[F(1)]
    for a in range(1,2*k+3):
        num=sum(comb(n,j)*comb(2*j+a-1,a) for j in range(1,n+1))
        u.append(F(num,2**n*comb(2*n+a-1,a)))
    s=F(0)
    for r in range(k+2):
        a=2*r
        moment=sum((-1)**j*comb(a,j)*u[j]*u[a-j] for j in range(a+1))
        assert 0<=moment<=1
        s+=F((-1)**r*comb(2*n+a-1,a),2**a)*moment
        if r==k:
            upper=s
    return s,upper


def ex(y,k):
    return sum((-y)**i/factorial(i) for i in range(k+1))


def main():
    k=56
    lo=F(0)
    hi=F(0)
    mass=F(0)
    for n in range(17):
        a,b=bracket(n,k)
        weight=F(2**n,factorial(n))
        lo+=weight*a
        hi+=weight*b
        mass+=weight
    fac=ex(F(2),39)
    # Upper bound treats the entire omitted mass as accepted.
    L=lo*fac
    U=1-(mass-hi)*fac
    C=ex(F(13,25),39)
    D=ex(F(13,25),40)
    B=10**10
    rows=[]
    for name,x,y in (("joint",L,U),("passive",C,D),("gain",C-U,D-L)):
        a=(x*B)//1
        b=-((-y*B)//1)
        assert 0<b-a<=2
        rows.append(dict(quantity=name,lower=a,upper=b,divide_by=B))
    save("joint-certificate",rows)


if __name__=="__main__":
    main()
