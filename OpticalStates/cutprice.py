"""49S. A countable, positive expansion of a dark probability on +/-6 degrees."""
from itertools import product
from math import pi,sqrt,tan,prod
import numpy as np
from common import save
from darkcube import PHI
from phaseprice import maps,out
from twodials import quantum,S
from realends import wanted

H=tan(pi/60)
UNIT=H**2/128
# i,j, prefactor and scale of second argument in the normalized square
PAIRS=[(0,1,4.,1.),(0,2,8/3,.75),(1,2,8/3,.75)]


def residual(h):
    d=sqrt(3)
    # pivot^2 times a polynomial of the remaining coordinates, in increasing order.
    return [(10/3,[(-4*d*h,1,0),(-16*d*h,0,1),(4*h*h,2,0),(30*h*h,0,2),
                   (28*h*h,1,1),(-32*d*h**3,1,2),(40*h**4,2,2)]),
            (10/3,[(4*d*h,1,0),(16*d*h,0,1),(30*h*h,0,2),
                   (28*h*h,1,1),(32*d*h**3,1,2)]),
            (1.,[(4*d*h,1,0),(-4*d*h,0,1),(-40*h*h,1,1)])]


def pieces(h=H):
    # Each local function is u^2 or (1 + sign*u^power)/2 or a constant.
    for i,(c,terms) in enumerate(residual(h)):
        j,k=[r for r in range(3) if r!=i]
        base=[("one",0,0)]*3
        base[i]=("square",0,0)
        slack=c-sum(abs(d) for d,a,b in terms)
        assert slack>0
        yield slack,tuple(base)
        for d,a,b in terms:
            sign=1 if d>0 else -1
            for e in ([1,-1] if a*b else [1]):
                row=base.copy()
                if a:row[j]=("bias",a,e if b else sign)
                if b:row[k]=("bias",b,e*sign)
                yield 2*abs(d),tuple(row)


def value(local,u):
    op,k,s=local
    if op=="square":return u*u
    if op=="bias":return (1+s*u**k)/2
    assert op=="one"
    return 1.


TERMS=list(pieces())


def ramp(u,m,l,high):
    # Probability that a threshold in the upper child is below u,
    # or that one in the lower child is above u.
    return min(1.,max(0.,(u-m if high else m-u)/l))


def cuts(a,b,depth):
    # Integrate explicitly on the off-diagonal rectangles through depth.
    total=0.
    for j in range(depth):
        l=2.**(-j)
        for k in range(2**j):
            m=-1+(2*k+1)*l
            for x,y in ((a,b),(b,a)):
                total+=2*l*l*ramp(x,m,l,True)*ramp(y,m,l,False)
    # The omitted diagonal squares. The integral of both marks over each
    # remaining square is the squared length of the intersection.
    d=2.**(1-depth)
    left,right=sorted([a,b])
    tail=sum(max(0.,min(right,l+d)-max(left,l))**2
             for l in (-1+k*d for k in range(2**depth)))
    return total,tail


def positive(x,y,z,depth=4,complete=True):
    u=np.clip(np.array([x,y,z])/H,-1,1)
    assert max(abs(x),abs(y),abs(z))<=H+1.e-12
    s=0.
    for i,j,c,r in PAIRS:
        v,t=cuts(u[i],-r*u[j],depth)
        s+=c*(v+complete*t)
    for w,row in TERMS:
        p=[value(op,t) for op,t in zip(row,u)]
        assert all(0<=x<=1 for x in p)
        s+=w*prod(p)
    return s*UNIT/((1+x*x)*(1+y*y)*(1+z*z))


def budget():
    ts=[("pair squares",8*sum(c for i,j,c,r in PAIRS))]
    for i,k in enumerate("xyz"):
        ts.append((k+" remainder",sum(w for w,row in TERMS if row[i][0]=="square")))
    ts.append(("total",sum(p for k,p in ts)))
    return [dict(piece=k,normalized=p,probability=p*UNIT) for k,p in ts]


def main():
    rows=budget()
    save("cutprice-cost",rows)
    cost=rows[-1]["probability"]
    print(rows)
    assert .0016<cost<.002
    # Independent complex projections and the expanded 49M expression.
    state=out(maps()["pair"],0.)
    rng=np.random.default_rng(4919)
    records=[]
    for u in [*product([-1.,-.31,0.,.47,1.],repeat=3),*rng.uniform(-1,1,(128,3))]:
        x=H*np.array(u)
        target=quantum(state,PHI+2*np.arctan(x))
        a=positive(*x)
        b=wanted(*x)
        # Hold every single and pair fixed by offsetting the signs.
        mod=target-S.prod(1)*(a-target[-1])
        err=max(abs(mod-target))
        assert min(mod)>-1.e-10 and max(err,abs(a-b))<1.e-10
        records.append(dict(x=x[0],y=x[1],z=x[2],rate=a,quantum=err,polynomial=abs(a-b)))
    save("cutprice-data",records)
    rows=[]
    for depth in range(11):
        err=0.;rem=0.
        for a,b in product([-1.,-.893,-.5,0.,.33,.883,1.],repeat=2):
            s,t=cuts(a,b,depth)
            err=max(err,abs((a-b)**2-s-t))
            rem=max(rem,t)
        assert err<1.e-10 and abs(rem-4*2**(-depth))<1.e-10
        rows.append(dict(depth=depth,bound=4*2**(-depth),omitted=rem,complete=err))
    save("cutprice-depth",rows)


if __name__=="__main__":
    main()
