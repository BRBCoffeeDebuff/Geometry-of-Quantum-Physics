"""30F. Verify finite weights and bound all probability laws using integer arithmetic.
Only Python's standard library and the saved integer witness are needed.
"""
from fractions import Fraction as F
import csv
from math import factorial,isqrt
from pathlib import Path

ROOT=Path(__file__).resolve().parent
N=256
W=F(3,4)
D=10**12
S=10**22
PI=F(3141592653589793238462643383279,10**30)


def atan_bounds(x):
    terms=[(-1)**i*x**(2*i+1)/(2*i+1) for i in range(26)]
    return sum(terms),sum(terms[:-1])


def phase(n):
    # Machin identity with alternating series enclosures.
    a,b=atan_bounds(F(1,5))
    c,d=atan_bounds(F(1,239))
    assert PI<=16*a-4*d<=16*b-4*c<=PI+F(1,10**30)
    x=2*PI*W/n
    assert x<F(1,50) and x**17/factorial(17)<F(1,10**30)
    co=sum((-1)**(i//2)*x**i/factorial(i) for i in range(0,17,2))
    si=sum((-1)**(i//2)*x**i/factorial(i) for i in range(1,17,2))
    C,B=int(S*co),int(S*si)
    # Rotation approximation error < 2/S, truncation < 2/S.
    X,Y=S,0
    out=[(X,Y)]
    for _ in range(n):
        X,Y=(X*C-Y*B)//S,(Y*C+X*B)//S
        assert X*X+Y*Y<=4*S*S
        out.append((X,Y))
    return out,F(8*n,S)


def witness():
    with (ROOT/"split-witness.tsv").open() as f:
        rows=list(csv.DictReader(f,delimiter="\t"))
    assert [int(t["interval"]) for t in rows]==list(range(2*N+1))
    p=[int(t["weight"]) for t in rows[:N+1]]
    d=[(int(t["dx"]),int(t["dy"])) for t in rows]
    assert min(p)>=0 and sum(p)>0
    assert all(x*x+y*y<=D*D for x,y in d)
    return p,d


def certificate(sub):
    p,d=witness()
    n=N*sub
    z,err=phase(n)
    # Interval widths in units of 1/(4N), including the long middle interval.
    w=[3]*N+[N]+[3]*N
    assert sum(w)==7*N
    # Primal success lower bound. Sum outward rounded lengths at each constant sector.
    x=y=total=0
    for j in range(2*N+1):
        i=j if j<=N else j-N-1
        dx,dy=z[i*sub]
        sign=1 if j<=N else -1
        x+=sign*p[i]*dx
        y+=sign*p[i]*dy
        total+=w[j]*(isqrt(x*x+y*y)+1)
    low=1-F(total,4*N*S*sum(p))-err
    # At each clock site integrate the projection witness over its length-one window.
    V=[(sum(w[j]*d[j][0] for j in range(i,i+N+1)),
        sum(w[j]*d[j][1] for j in range(i,i+N+1))) for i in range(N+1)]
    # Interpolate the vector integral exactly. Then project onto a verified phase.
    least=None
    for i,(x,y) in enumerate(z):
        j=min(N-1,i//sub)
        u=i-j*sub
        b=(sub-u)*V[j][0]+u*V[j+1][0]
        c=(sub-u)*V[j][1]+u*V[j+1][1]
        v=x*b+y*c
        if least is None or v<least:
            least=v
    loss=F(least,4*N*sub*D*S)-err
    remainder=65*(W/n)**2/8
    high=1-loss+remainder
    assert 0<low<=high<1 and high-low<F(1,10000)
    return low,high,err,remainder


def fixed(t,up=False):
    scale=10**12
    q=-((-t*scale)//1) if up else (t*scale)//1
    return f"{q//scale}.{q%scale:012d}"


if __name__=="__main__":
    for sub in (1,4,16,64,256):
        l,h,_,_=certificate(sub)
        print(sub,fixed(l),fixed(h,True))
