"""40F. Unit displacement, inputs 0 through 16, exact number weights."""
from fractions import Fraction as F
from math import comb,factorial,ceil
from scipy.stats import binom
from common import save


def weight(n,m):
    a,b=sorted([n,m])
    L=sum(F((-1)**j*comb(b,a-j),factorial(j)) for j in range(a+1))
    return F(factorial(a),factorial(b))*L*L


def enclose():
    u=sum(F((-1)**j,factorial(j)) for j in range(36))
    v=u+F(1,factorial(36))
    rows=[]
    for n in range(17):
        acc=sum(weight(n,m) for m in range(n+1))
        arr=[]
        for k in range(1,81):
            arr.append((max(0,1-v*acc),1-u*acc))
            acc+=weight(n,n+k)
        rows.append(arr)
    out=[]
    for eps in [F(0),F(1,20)]:
        a=[max(0,max(row[k][0] for row in rows)-eps) for k in range(80)]
        b=[max(0,max(row[k][1] for row in rows)-eps) for k in range(80)]
        low=sum(a)
        high=sum(b)+F(3**11,2**80)
        if eps:
            assert a[8]>0 and b[9]==0
        z=10**12
        out.append(dict(eps=float(eps),through=80,lower=(low*z//1)/1e12,upper=ceil(high*z)/1e12,
                      cap=9 if eps else "infinite",n16_gain9_lower=(rows[16][8][0]*z//1)/1e12,
                      n16_gain9_upper=ceil(rows[16][8][1]*z)/1e12))
    save("reserve-bound",out)


def test():
    n=1000
    bias=.003
    p=.99**25*(.079-.05)-bias
    cut=int(binom.isf(.01,n,bias))+1
    save("reserve-test",[dict(n=n,bias=bias,eff=.99,alt_lower=p,cut=cut,
            size=binom.sf(cut-1,n,bias),miss=binom.cdf(cut-1,n,p))])


if __name__=="__main__":
    enclose()
    test()
