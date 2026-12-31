"""28J. Certify a negative joint score for all durations, even with phase plates."""
import csv
from math import isqrt
from functools import lru_cache
from collections import Counter
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parent
R=10**9
N=4096
S3=866025404
TARGET=10000000
assert 4*S3*S3>3*R**2


def up(*factors):
    return -((-prod(factors))//(R**(len(factors)-1)))


def prod(seq):
    a=1
    for x in seq:
        a*=x
    return a


def low(*factors):
    return prod(factors)//(R**(len(factors)-1))


def norm(x,y=0):
    return isqrt(x*x+y*y)


def conj(z):
    return z[0],-z[1]


def times(z,w):
    return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])


def read():
    with (ROOT/"sweep-cells.csv").open() as f:
        table=list(csv.DictReader(f))
    forms=["f","real_g","imag_g"]
    data=np.array([[[int(row[k+str(j)]) for k in forms] for j in range(3)] for row in table])
    assert len(data)==N
    # Guarantee no int64 overflow in sums of squares even for differences.
    assert abs(data).max()<1050000000 and 8*1050000000**2<2**63
    return data


class Box:
    def __init__(self,data,i,n):
        self.i,self.n=i,n
        self.tail=i==N
        if self.tail:
            # |f| < 15/64, sqrt(1-(15/64)^2) > .972
            self.f=[(0,234375000)]*3
            self.g=[(972000000,R)]*3
            return
        block=data[i:i+n]
        mid=block[n//2]
        # Radius in complex amplitude. Norm derivative in duration below .43.
        err=3500000 if i+n<=16*64 else 4600000
        self.f=[]
        self.g=[]
        self.f0=[]
        self.g0=[]
        self.df=[]
        self.dg=[]
        for j in range(3):
            f,x,y=map(int,mid[j])
            a,b,c=block[:,j].T
            self.f0.append(f)
            self.g0.append((x,y))
            self.df.append(err+int(np.max(np.abs(a-f))))
            self.dg.append(err+1+isqrt(int(np.max((b-x)**2+(c-y)**2))))
            v,w=int(np.min(b*b+c*c)),int(np.max(b*b+c*c))
            self.f.append((max(0,int(np.min(abs(a)))-err),min(R,int(np.max(abs(a)))+err)))
            self.g.append((max(0,isqrt(v)-err),min(R,isqrt(w)+err+1)))


def verify(b,c):
    (b0,b1),(d0,d1)=b.f[:2]
    (e0,e1),(h0,h1)=b.g[:2]
    (_,r),(_,k)=c.f[1:]
    (_,j),(_,l)=c.g[:2]
    P=R//4+low(e0,e0)//2+low(b0,b0,c.f[0][0],c.f[0][0])//4-up(S3,b1,e1,r,j)
    Q=R//4+low(d0,d0)//2+low(h0,h0,c.g[2][0],c.g[2][0])//4-up(S3,d1,h1,k,l)
    if min(P,Q)<=TARGET:
        return False
    base=up(R//2,e1,d1)
    def passes(g):
        return 4*(P-TARGET)*(Q-TARGET)>(base+up(S3,g))**2

    if passes(up(d1,b1,r,j)+up(e1,h1,k,l)):
        return True
    if b.tail or c.tail:
        return False
    # G=d*b*r*conj(j) - conj(e)*h*k*conj(l). Centers use integer scale R^4.
    A=times((b.f0[1]*b.f0[0]*c.f0[1],0),conj(c.g0[0]))
    B=times(times(conj(b.g0[0]),b.g0[1]),times((c.f0[2],0),conj(c.g0[1])))
    mid=norm(A[0]-B[0],A[1]-B[1])//(R**3)+1
    def drift(mags,rads):
        # Center magnitudes can exceed one. Include them with the exact magnitudes.
        return -((prod(mags)-prod(a+r for a,r in zip(mags,rads)))//(R**3))
    first=drift([abs(b.f0[0]),abs(b.f0[1]),abs(c.f0[1]),norm(*c.g0[0])+1],
                [b.df[0],b.df[1],c.df[1],c.dg[0]])
    second=drift([norm(*b.g0[0])+1,norm(*b.g0[1])+1,abs(c.f0[2]),norm(*c.g0[1])+1],
                 [b.dg[0],b.dg[1],c.df[2],c.dg[1]])
    return passes(mid+first+second)


def run():
    from fractions import Fraction as Q
    from sweep_bounds import N as steps, CELLS,LIMIT
    assert steps==1024 and CELLS==64 and LIMIT==64
    assert Q(119,2000)+Q(3,25)<Q(43,100)**2
    for tm,err in ((Q(16),3500000),(Q(64),4600000)):
        mid=(tm*13/24+tm*tm*Q(7,10)*Q(21,10)/6)/steps**2
        local=(tm*Q(7,10)/steps)**4/24+Q(12,R)
        approx=steps*(local+Q(2,R))/(1-steps*local)
        assert approx+mid+Q(43,12800)<Q(err,R)
    with (ROOT/"sweep-bounds.csv").open() as f:
        rows=list(csv.DictReader(f))
        assert all(int(row["units_in_1e-9"])<15*R for row in rows[:3])
    assert 972000000**2+234375000**2<R**2
    data=read()
    @lru_cache(None)
    def box(i,n):
        return Box(data,i,n)
    tally=Counter()
    def visit(i,n,j,m):
        if verify(box(i,n),box(j,m)):
            tally[("tail" if max(i,j)==N else "finite",n,m)]+=1
            return
        if max(n,m)==1:
            raise AssertionError((i/64,j/64))
        if n>=m:
            visit(i,n//2,j,m)
            visit(i+n//2,n//2,j,m)
        else:
            visit(i,n,j,m//2)
            visit(i,n,j+m//2,m//2)
    for i,n in ((N,1),(0,N)):
        for j,m in ((N,1),(0,N)):
            visit(i,n,j,m)
    assert sum(n*m*num for (_,n,m),num in tally.items())==(N+1)**2
    print("Certified",sum(tally.values()),"rectangles, score below",-TARGET/R)
    with (ROOT/"sweep-cert.csv").open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(["domain","B_cells","C_cells","rectangles"])
        w.writerows([(*k,z) for k,z in sorted(tally.items())])


if __name__=="__main__":
    run()
