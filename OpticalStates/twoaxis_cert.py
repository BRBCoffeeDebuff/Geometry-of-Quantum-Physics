"""39W. Rational enclosures of the finite local counterexample."""
from fractions import Fraction as F
from math import isqrt
from common import save
from matched_cert import lo,hi


def terms(x):
    # Polynomials in signed overlap, ascending powers.
    p=[2,2*x-1,2*x*x-2*x+1,-x*x+4*x,x*x]
    n=[8*x*x+4*x+3,8*x**3-4*x-1,12*x**4-4*x**3-14*x*x-8*x,
       4*x**4+4*x**3+2*x*x,-x**4+16*x**3,3*x**4]
    return p,[n[0]]+[a-b for a,b in zip(n[1:]+[0],n)]


def bound(P,l,h):
    # Evaluate endpoints of each monomial range. Interval is of one sign.
    assert h*l>0
    pairs=[(v*l**i,v*h**i) for i,v in enumerate(P)]
    return sum(map(min,pairs)),sum(map(max,pairs))


def verify():
    scale=10**18
    i=isqrt(int(96*lo**2*scale**2/1225))
    r=F(i,scale)
    s=r+F(2,scale)
    assert r*r<96*lo**2/1225<96*hi**2/1225<s*s
    rows=[]
    for k in [F(1,20),F(1,10),F(1,5),F(1,2),F(4,5),F(1)]:
        for sign in [1,-1]:
            x=k*k
            t,u=(r,s) if sign==1 else (-s,-r)
            d=1+2*x+r*r*x*x
            e=1+2*x+s*s*x*x
            P,N=terms(x)
            a,z=bound(P,t,u)
            h,j=bound(N,t,u)
            assert a>0 and h>0
            num_lo=h/(z*e)
            num_hi=j/(a*d)
            vac_lo=(1+t)**2*d**3/(2*(1+x)**4*z)
            vac_hi=(1+u)**2*e**3/(2*(1+x)**4*a)
            assert 0<vac_lo<vac_hi<1
            if k==F(1,5) and sign==1:
                assert num_hi<F(105,1000) and vac_lo>F(9477,10000)
            rows.append(dict(k=float(k),sign=sign,p_lo=float(x*a/e**3),
                        p_hi=float(x*z/d**3),number_lo=float(num_lo),number_hi=float(num_hi),
                        vacuum_lo=float(vac_lo),vacuum_hi=float(vac_hi)))
    save("twoaxis-bounds",rows)


if __name__=="__main__":
    verify()
