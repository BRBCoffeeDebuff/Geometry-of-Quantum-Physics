"""52M. A single transmission and an exact low-spin interval certificate."""
from fractions import Fraction as R
from math import comb,pi,sqrt
import numpy as np
from scipy.special import eval_jacobi,eval_legendre
from scipy.linalg import expm
from scipy.stats import binom
from common import save


def coeffs(j):
    # t P^(0,2)_{j-1}(2t-1) in degree-j Bernstein form.
    # In the symmetric spin-j representation there are j+1 and j-1 input factors.
    return [R(0) if r==0 else R((-1)**(j-r)*comb(j+1,j-r)*comb(j-1,j-r),comb(j,r))
            for r in range(j+1)]


def cut(c,t):
    L,Rt=[],[]
    while c:
        L.append(c[0])
        Rt.append(c[-1])
        c=[(1-t)*a+t*b for a,b in zip(c,c[1:])]
    return L,Rt[::-1]


def interval(j):
    a,b=R(149,200),R(151,200)
    c=coeffs(j)
    low=cut(c,b)[0]
    q=cut(low,a/b)[1]
    v=cut(c,R(3,4))[0][-1]
    return dict(spin=j,nominal=str(v),min_coeff=str(min(q)),max_coeff=str(max(q)),
                lower=float(min(q)),upper=float(max(q)))


def check(j,t):
    x=2*t-1
    a=t*eval_jacobi(j-1,0,2,x)
    L=eval_legendre(j,x)
    b=L+(eval_legendre(j-1,x)-x*L)/((j+1)*(1+x))
    r=np.arange(1,2*j+1)
    J=np.diag(np.sqrt(r*(2*j+1-r))/2,1)
    col=expm((J-J.T)*np.arccos(x))[:,j-1]
    err=max(abs(a-col[j-1]),abs(a-b))
    assert err<1.e-9
    return dict(spin=j,t=t,amplitude=a,zero=a*a,nonpositive=sum(col[:j]**2),
                error=err)


def main():
    cert=[interval(j) for j in range(1,9)]
    assert max(r["upper"] for r in cert[1:])<.324 and min(r["lower"] for r in cert[1:])>-.43
    # Integral Bernstein estimate, using pi>3.14 and sqrt(1-.51^2)>.86.
    tail2=R(4,1)/(R(314,100)*17*R(86,100))*(1+R(51,1490))**2
    assert tail2<R(306,1000)**2
    save("singleturn-cert",cert)
    checks=[check(j,t) for j in [*range(1,31),127] for t in [.5,.745,.7469,.75,.7537,.755,.97]]
    save("singleturn-checks",checks)
    curve=[]
    for t in np.linspace(.45,.95,251):
        a=t*eval_jacobi(np.arange(1,128),0,2,2*t-1)
        curve.append(dict(t=t,ordinary=t*t,worst_seen=max(abs(a))**2,
                          spin=2+int(abs(a).argmax()),next=a[0]**2,
                          higher3=a[1]**2,higher6=a[4]**2))
    save("singleturn-data",curve)
    null=.9*.755**2+.1*.43**2+.005
    rates=[]
    for n in [2500,10000,20000,25000]:
        k=int(binom.isf(.025,n,null))+1
        rates.append(dict(n=n,upper=null,threshold=k,size=binom.sf(k-1,n,null),
                         power=binom.sf(k-1,n,.745**2-.005)))
    save("singleturn-power",rates)
    print(cert,max(r["error"] for r in checks),sqrt(float(tail2)),rates[2])


if __name__=="__main__":
    main()
