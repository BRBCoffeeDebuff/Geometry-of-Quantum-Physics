"""39T. Exact polynomial log moments and residual enclosures for the optimal pair."""
from fractions import Fraction as F
from math import comb
from functools import lru_cache
from common import read,save

lo=F(3141592653589793238462,10**21)
hi=lo+F(2,10**21)
zero=F(0)


def add(x,y):
    return [(x[i] if i<len(x) else zero)+(y[i] if i<len(y) else zero)
            for i in range(max(len(x),len(y)))]


def mul(x,k):
    return [v*k for v in x]


def prim(x):
    return [zero]+[v/(i+1) for i,v in enumerate(x)]


def diff(x):
    return [i*v for i,v in enumerate(x) if i]


def tail(x):
    a=prim(x)
    return add([sum(a)],mul(a,-1))


@lru_cache(None)
def moment(i,k):
    a=sum((F(1,j) for j in range(1,i+1)),zero)
    b=sum((F(1,j*j) for j in range(1,i+1)),zero)
    # In column 2 the pi^2/3 term is added separately.
    return [F(1),a,a*a-b][k]/(i+1)


def prod(x,y,k=0):
    return sum((a*b*moment(i+j,k) for i,a in enumerate(x)
                for j,b in enumerate(y) if a and b),zero)


def reg(h):
    # Integral (h(y)-h(x))/(y-x) dy
    return [sum((h[i]/(i-j) for i in range(j+1,len(h))),zero) for j in range(len(h)-1)]


def logform(a,b):
    assert sum(prim(b))==0
    h=prim(b)
    return prod(a,reg(h))-prod(a,h,1)


@lru_cache(None)
def leg(n):
    return [F((-1)**(n-k)*comb(n,k)*comb(n+k,k)) for k in range(n+1)]


def basis(j):
    k=2*j+1
    return add(leg(k),mul(leg(k+2),-1))


def center(a):
    return add(a,[-prod(a,[1])])


def enclose(E,h):
    assert h[0]==sum(h)==prod(h,[1])==0
    g=diff(h)
    lam=F(1,4)/E
    v=logform(g,g)
    n=prod(h,h)
    d=prod(g,g)
    assert min(n,d,v)>0
    alo=v/hi+lam*d
    ahi=v/lo+lam*d
    gl=n/ahi
    gu=n/alo
    # ||P(Cg - gl A g)||^2. Form p + (q + r log(x/(1-x)))/pi.
    p=center(add(tail(h),mul(g,-gl*lam)))
    r=mul(h,gl)
    q=add(center(mul(reg(h),-gl)),[-prod(r,[1],1)])
    cross=2*(prod(p,q)+prod(p,r,1))
    sq=prod(q,q)+2*prod(q,r,1)+prod(r,r,2)
    eps=prod(p,p)+prod(r,r)/3+max(cross/lo,cross/hi)+max(sq/lo**2,sq/hi**2)
    cap=1/(8+lo*lo/E)
    assert gl>cap and eps>0
    upper=gu+eps/(lam*alo*(gl-cap))
    return gl,upper,eps/alo


def lower_sqrt(a):
    from math import isqrt
    return F(isqrt(a.numerator*10**30//a.denominator),10**15)


def joint(bounds):
    rows=[]
    for S in [F(1062,100),F(1065,100)]:
        def report(label,low):
            rows.append(dict(strength=float(S),interval=label,lower=float(low),
                             upper_fixed=float(F(21,2)+S/bounds[F(21,2)][0]),
                             upper_cubic=float(F(21,2)+S*(1+F(35,2)/lo))))
        assert S*lo**2>9**2
        report("below 9",9+S/bounds[9][1])
        a=F(9)
        for b in [F(21,2),F(12),F(20),F(40)]:
            fa=1/bounds[a][1]
            fb=1/bounds[b][1]
            slope=(fa-fb)/(1/a-1/b)
            const=fa-slope/a
            assert slope>0
            if S*slope<a*a:
                y=a+S*fa
            elif S*slope>b*b:
                y=b+S*fb
            else:
                y=S*const+2*lower_sqrt(S*slope)
            report(f"{float(a):g} to {float(b):g}",y)
            a=b
        report("above 40",40+4*S)
    save("matched-joint",rows)
    print("joint",min(r["lower"] for r in rows),min(r["lower"] for r in rows if r["strength"]==10.65))


def verify():
    c=basis(0)
    a=leg(1)
    assert logform(a,a)/prod(a,a)==F(3,4)
    assert logform(diff(c),diff(c))/prod(c,c)==F(35,2)
    assert prod(diff(c),diff(c))/prod(c,c)==42
    free=logform(c,c)/prod(c,c)
    print("free cubic times pi",free,"linear",F(3,4))
    src=read("matched-trial")
    out=[]
    bounds={}
    for row in src:
        E=F(row["energy"])
        h=[]
        for i in range(int(row["terms"])):
            h=add(h,mul(basis(i),F(row[f"c{i}"])/10**10))
        l,u,r=enclose(E,h)
        if int(row["terms"])==12:
            bounds[E]=l,u
        cube=1/(F(35,2)/lo+F(21,2)/E)
        if E==F(21,2) and int(row["terms"])==12:
            assert cube/u>F(98,100)
            assert 70*cube>F(1065,100)
            assert 70*3*hi/64<F(1062,100)
            assert free<F(3,4)
        out.append(dict(energy=float(E),terms=int(row["terms"]),lower=float(l),
                  upper=float(u),residual=float(r),cubic_fraction=float(cube/u)))
        print(out[-1])
    save("matched-bounds",out)
    joint(bounds)


if __name__=="__main__":
    verify()
