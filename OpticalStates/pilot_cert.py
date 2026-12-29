"""39P. Rational bounds for the return, nine-state witness and homodyne bins."""
from fractions import Fraction as F
from decimal import Decimal as D,localcontext
from encode_cert import matrices,D as unit
from common import save,read

# Signed amplitude in thousandths at the decoder. Measured bin boundaries
# in thousandths are 0,+/-70,...,+/-1050. Extreme bins extend to infinity.
reply=[34,100,165,232,299,366,429,494,562,627,687,746,813,881,936,981]
table=[-x for x in reply[::-1]]+reply


def template():
    vals=read("pilot-template")
    n=len(vals)
    assert n==1024 and [int(r["i"]) for r in vals]==list(range(n))
    y=[int(r["y"]) for r in vals]
    B=10**10
    assert sum(y)==0
    energy=F(sum(k*k for k in y),B**2)
    assert energy<F(1,20)
    A,C=matrices(n)
    by=[sum(a*b for a,b in zip(row,y)) for row in A]
    cf=[(sum(row[:512])-sum(row[512:]))*(B//32) for row in C]
    b=F(sum(a*k for a,k in zip(by,y)),unit*B**2)
    q=-F(sum(a*k for a,k in zip(cf,y)),unit*B**2)
    d=[i+j for i,j in zip(by,cf)]
    rr=F(n*sum(a*a for a in d)-sum(d)**2,n*(unit*B)**2)
    e=F(4*n*n,10**18)
    assert rr<F(1,10**8)**2
    gap=8*((F(1,10**8)+2*e)**2+(1+energy)/(9*n*n))
    assert gap<F(9,10**7)
    assert abs(b-q)+2*e<F(1,10**9)
    assert b+e<F(4665,10**6)
    assert 2*q-b-3*e>F(466,10**5)
    # 39S. Tighter bounds on the same trial using the separate past Hilbert norm.
    assert b+e<F(4664,10**6) and 2*q-b-3*e>F(46638,10**7)
    assert energy<F(128,1000)**2
    assert 8*((F(1,10**8)+2*e)**2+F(417,1000)**2/(9*n*n))<F(15,10**8)
    return dict(b=float(b),q=float(q),energy=float(energy),resid2=float(rr),gap=float(gap))


def witness(brightness=10,minimum=F(217,10000)):
    # Integer entries in hundredths above the diagonal.
    bands=[[13,16,18,18,18,18,16,13],[-7,-7,-9,-8,-9,-7,-7],
           [4,5,5,5,5,4],[-3,-3,-4,-3,-3],[2,2,2,2],[-2,-1,-2],[1,1],[-1]]
    v=[2,4,5,6,6,6,5,4,2]
    I=range(9)
    B=[[0]*9 for _ in I]
    for i in I:
        for j in range(i+1,9):
            B[i][j]=F(bands[j-i-1][i],100)
            B[j][i]=-B[i][j]
    # tr(G (2 D B^T - B B^T)). Enclose each exponential with Taylor sums.
    risk=0
    for i in I:
        for j in I:
            x=F(brightness*(i-j)**2,32)
            s=z=1
            for m in range(1,120):
                z*=-x/m
                s+=z
            lo=s
            hi=s-z*x/120
            assert 0<=lo<=hi<=1
            c=(2*F(j-4,4)*B[i][j]-sum(B[i][k]*B[j][k] for k in I))*v[i]*v[j]/sum(a*a for a in v)
            risk+=min(c*lo,c*hi)
    assert risk>minimum
    return float(risk)


def normal(rate=22,sub=1):
    # Variance 1/(2*rate), Simpson panels of length .001/sub.
    rate=D(rate)
    with localcontext() as ctx:
        ctx.prec=48
        pi=D("3.141592653589793238462643383279502884197169399375")
        k=(rate/pi).sqrt()
        h=D(1)/(2000*sub)
        rho=[k*(-rate*(h*i)**2).exp() for i in range(4100*sub+1)]
        c=D(".5")
        out={0:10**12//2}
        for j in range(1,2050*sub+1):
            c+=(rho[2*j-2]+4*rho[2*j-1]+rho[2*j])*h/3
            out[j]=int(c*10**12)
            out[-j]=10**12-out[j]
        return out


def bins():
    cdf=normal()
    risks=[]
    for j in range(1001):
        c=[0]+[cdf[i*70-j] for i in range(-15,16)]+[10**12]
        assert all(x<=y for x,y in zip(c,c[1:]))
        risks.append(F(sum((r-j)**2*(h-l) for r,l,h in zip(table,c,c[1:])),10**18))
    # CDF error under 1e-10, second derivative at most 412
    upper=max(risks)+F(256,10**10)+F(412,8*10**6)
    assert upper<F(21,1000)
    save("pilot-grid",[dict(t=i/1000,risk=float(r)) for i,r in enumerate(risks)])
    return dict(sample=float(max(risks)),peak=risks.index(max(risks))/1000,upper=float(upper))


def verify():
    v=template()
    lo=witness()
    h=bins()
    low=F(466,10**5)*F(217,10000)
    high=F(4665,10**6)*F(21,1000)+F(9,10**7)+F(4,10**9)
    assert high<F(1,10**4)<low
    save("pilot-bounds",[dict(**v,lower10=lo,**h,excess10=float(low),excess11=float(high))])
    print(v,lo,h,float(low),float(high))


if __name__=="__main__":
    verify()
