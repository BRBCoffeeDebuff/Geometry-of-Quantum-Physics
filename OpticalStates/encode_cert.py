"""39N. A separate finite proof check, using rational cell coordinates."""
from decimal import Decimal,localcontext
from fractions import Fraction as F
from common import read,save

D=10**21
B=10**9


def corners(n):
    # Same log primitive and error bounds as 39M. n is a power of two.
    with localcontext() as ctx:
        ctx.prec=55
        pi=Decimal("3.1415926535897932384626433832795028841971693993751")
        out=[0]
        for k in range(1,2*n+1):
            d=Decimal(k)/n
            out.append(int(D*d*d*(d.ln()/2-Decimal(".75"))/pi))
    return out


def matrices(n):
    f=corners(n)
    idx=range(n)
    A=[[n*(2*f[abs(i-j)]-f[abs(i-j+1)]-f[abs(i-j-1)])+
        (D//8 if i==j else 0) for j in idx] for i in idx]
    C=[[n*(2*f[i+j+1]-f[i+j]-f[i+j+2]) for j in idx] for i in idx]
    return A,C


def product(A,U):
    return [[sum(x*y[i] for i,x in enumerate(row)) for y in zip(*U)] for row in A]


def dot(U,V,i,j):
    return sum(u[i]*v[j] for u,v in zip(U,V))


def certify(n):
    rows=[r for r in read("encode-rational") if int(r["n"])==n]
    assert len(rows)==n and [int(r["j"]) for r in rows]==list(range(n))
    U=[[int(r[k]) for k in ("u1","u2")] for r in rows]
    W=[[int(r[k]) for k in ("w1","w2")] for r in rows]
    assert all(sum(r)==0 for r in zip(*U)) and all(sum(r)==0 for r in zip(*W))
    assert sum(x*x for row in U for x in row)<4*B*B
    assert sum(x*x for row in W for x in row)<B*B//25
    A,C=matrices(n)
    AW=product(A,W)
    eps=F(4*n*n,10**18)
    if n==32:
        CU=product(C,U)
        assert dot(U,U,0,0)*dot(U,U,1,1)>dot(U,U,0,1)**2
        q=[[F(-dot(W,CU,i,j)-dot(W,CU,j,i)-dot(W,AW,i,j),D*B*B)
            -F(15*dot(U,U,i,j),100000*B*B) for j in range(2)] for i in range(2)]
        assert q[0][1]==q[1][0]
        m=min(q[0][0],q[1][1])-abs(q[0][1])
        assert m>3*eps
        return dict(n=n,entry="diagonal_margin",value=float(m),bound=0.00015)
    assert n==512
    # Double-center the residual in Frobenius norm without a cubic product.
    rsum=[]
    col=[0]*n
    total2=0
    for row,v in zip(C,AW):
        z=[x*B*B+v[0]*u[0]+v[1]*u[1] for x,u in zip(row,U)]
        rsum.append(sum(z))
        col=[a+b for a,b in zip(col,z)]
        total2+=sum(x*x for x in z)
    norm2=F(n*n*total2-n*sum(x*x for x in rsum+col)+sum(col)**2,(n*D*B*B)**2)
    assert 0<=norm2<F(16,10000)**2
    excess=8*((F(16,10000)+2*eps)**2+F(3,9*n*n))
    assert excess<F(31,10**6)
    return dict(n=n,entry="residual_squared",value=float(norm2),bound=0.000031)


def verify():
    save("encode-proof",[certify(32),certify(512)])


if __name__=="__main__":
    verify()
