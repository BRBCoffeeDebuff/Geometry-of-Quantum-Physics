"""53D. Exact integer checks for a sixth turn about a random pair of axes."""
from functools import cache
from itertools import product
from math import comb, cos, pi
from collections import Counter
import numpy as np
from scipy.stats import binom
from common import save


def diagrams(n,m,hi):
    if m==0:
        if n==0:
            yield ()
        return
    for j in range(min(n,hi),-1,-1):
        for rest in diagrams(n-j,m-1,j):
            yield (j,)+rest


@cache
def spin_mult(lam):
    # Branch one row at a time, keeping all determinant twists.
    if len(lam)==2:
        return Counter({lam[0]-lam[1]:1})
    out=Counter()
    for mu in product(*(range(b,a+1) for a,b in zip(lam,lam[1:]))):
        out.update(spin_mult(mu))
    return out


def det(mat):
    # Exact fraction-free elimination with pivoting.
    A=[row[:] for row in mat]
    last=sign=1
    for i in range(len(A)-1):
        if not A[i][i]:
            k=next((j for j in range(i+1,len(A)) if A[j][i]),None)
            if k is None:
                return 0
            A[k],A[i]=A[i],A[k]
            sign=-sign
        pivot=A[i][i]
        for j in range(i+1,len(A)):
            for k in range(i+1,len(A)):
                v=pivot*A[j][k]-A[j][i]*A[i][k]
                assert v%last==0
                A[j][k]=v//last
        last=pivot
    return sign*A[-1][-1]


@cache
def h(n,m,tr):
    if n<0:
        return 0
    if n==0:
        return 1
    # Generating function 1 / ((1-t)^(m-2) (1-tr*t+t^2)).
    return comb(m-3+n,n)+tr*h(n-1,m,tr)-h(n-2,m,tr)


def character(lam,tr):
    L=sum(a>0 for a in lam)
    return det([[h(lam[i]-i+j,len(lam),tr) for j in range(L)] for i in range(L)]) if L else 1


def inspect(lam):
    m=len(lam)
    n=sum(lam)
    d=character(lam,2)
    a=character(lam,1)
    b=character(lam,-2)
    mult=spin_mult(lam)
    assert d==sum((j+1)*r for j,r in mult.items())
    hist=Counter()
    for j,r in mult.items():
        hist.update({k:r for k in range(-j,j+1,2)})
    assert 2*a==sum([2,1,-1,-2,-1,1][k%6]*r for k,r in hist.items())
    assert b==sum((-1 if k%2 else 1)*r for k,r in hist.items())
    clipped=sum(min(abs(k),2)*r for k,r in hist.items())
    assert 2*(d-a)>=clipped
    W=m*(d-a)/d
    kind=("scalar" if n==0 else "mark" if lam[0]==1 and n in (1,m-1)
          else "neutral" if n%m==0 else "other")
    D=16/9 if m==3 else 2*m/(m+1)
    kappa=min(.5,D*(1-1/m)-1)
    floor={"scalar":0,"mark":1,"neutral":D,"other":1+kappa}[kind]
    assert W>=floor-1e-9
    return dict(m=m,n=n,diagram=".".join(map(str,lam)),kind=kind,dim=d,trace=a,score=W,
                floor=floor,clipped=m*clipped/(2*d),half=m*(d-b)/(4*d))


def main():
    out=[]
    for m in (3,4,5,6,8,7):
        for n in range(14):
            out.extend(inspect(lam+(0,)) for lam in diagrams(n,m-1,n))
    save("sixthturn-data",out)
    rows=[]
    for m in sorted(set(r["m"] for r in out)):
        for kind in ("mark","neutral","other"):
            s=[r for r in out if r["m"]==m and r["kind"]==kind]
            u=min(s,key=lambda r:r["score"])
            rows.append(dict(m=m,kind=kind,types=len(s),least=u["score"],example=u["diagram"],
                             bound=u["floor"],least_half=min(r["half"] for r in s)))
    save("sixthturn-minima",rows)
    spin=[]
    err=0.
    totals=[0.,0.]
    for j in range(10001):
        total=totals[j%2]
        total+=(2 if j else 1)*cos(j*pi/3)
        totals[j%2]=total
        tr=[1,1,0,-1,-1,0][j%6]
        err=max(err,abs(total-tr)/(j+1))
        assert 2*(j+1-tr)>=2*j
        if j<=24 or j in (131,9999,10000):
            spin.append(dict(degree=j,trace=tr,explicit=total,score=2*(1-tr/(j+1)),
                             clipped=2*j/(j+1),single=2*(1-cos(j*pi/3))))
    assert err<1e-9
    save("sixthturn-spins",spin)
    pair=[]
    for m in (3,4,5,6,7,8,16):
        # Restrict the conjugation trace to traceless matrices.
        def dark(t):
            return (1-1/m)*(1-(t*t-1)/(m*m-1))/2
        pair.append(dict(m=m,ordinary=1/(2*m),opposite=dark(m-1),
                         opposite_half=dark(m-4),opposite_continuous=(1-2/(m+1))/m))
    save("sixthturn-pair",pair)
    n=5000
    p=pair[0]["ordinary"]+.002
    q=pair[0]["opposite"]-.002
    z=int(binom.ppf(.975,n,p))+1
    row=dict(launches=n,dark=z,null=p,alt=q,size=binom.sf(z-1,n,p),power=binom.sf(z-1,n,q))
    save("sixthturn-power",[row])
    print(len(out),err,row)


if __name__=="__main__":
    main()
