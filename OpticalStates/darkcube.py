"""49M. A countable local simulation on a three-dimensional patch about a zero."""
from itertools import product
from math import pi,sqrt,cos,sin,ceil,log2
import numpy as np
from common import save
from phaseprice import maps,out
from twodials import S,quantum
from darkpatch import window,erasures

R=1.e-4
W=.001
COUNT=3*22*27**2
PHI=np.array([pi/3,-pi/3,0])
C=np.array([.5,.5,1.])
D=np.array([sqrt(3)/2,-sqrt(3)/2,0.])
CENTRAL=np.array([.03125,.078125,.078125])
ALONE=np.array([.234375,.234375,.03125])


def poly(x,y,z,x2,y2,z2):
    # The quadratic coordinate at a spline node differs from its ordinary square.
    return (10*x2+10*y2+4*z2+8*x*y+4*z*(x+y)
            +sqrt(3)*(-4*x2*y+4*x*y2-16*x2*z+16*y2*z+4*(x-y)*z2)
            +4*x2*y2+30*(x2+y2)*z2+28*(x2*y+x*y2)*z-40*x*y*z2
            +32*sqrt(3)*(x*y2-x2*y)*z2+40*x2*y2*z2)


def coeff(k,r):
    x,y,z=np.moveaxis(np.asarray(k),-1,0)*(r/12)
    b=(r/12)**2/4
    return poly(x,y,z,x*x-b,y*y-b,z*z-b)


def spline(u):
    h=abs(u)
    if h<.5:return .75-h*h
    if h<1.5:return .5*(1.5-h)**2
    return 0.


def grouping(x,j):
    r=R*2.**(-j)
    a=x/r
    p=W/((j+1)*(j+2)*COUNT)
    if max(abs(a))>=1 or max(abs(a))<=1/3:return
    high=np.array([window(t) for t in a])
    low=np.array([window(2*t) for t in a])
    idx=[range(round(t)-1,round(t)+2) for t in 12*a]
    for i in range(3):
        b=np.r_[low[:i],high[i]-low[i],high[i+1:]]/(1+x*x)
        if min(b)<=0:continue
        for k in product(*idx):
            if abs(k[i])<3:continue
            w=b*np.array([spline(12*u-z) for u,z in zip(a,k)])
            if min(w)<=0:continue
            c=coeff(k,r)
            t=w*(c/(128*p))**(1/3)
            assert min(t)>=0 and max(t)<1
            yield p,t


def bern(v):
    return np.prod(np.where(S==1,1-v,v),1)


def seven(v):
    # All seven rows have identical unconditional mass.
    result=bern(v)
    for i in range(3):
        j=(i+1)%3
        for a,b in [(1-v[i],1.),(v[i],1-v[j])]:
            row=np.zeros(3)
            row[i]=a;row[j]=b
            result+=bern(row)
    return result


def outer(x):
    # Variations of each coordinate of the measured unit vector.
    t=2*np.arctan(x)
    d=2*R
    a=(-2*C*np.sin(t/2)**2-D*np.sin(t))/d
    b=(-2*D*np.sin(t/2)**2+C*np.sin(t))/d
    assert max(np.max(abs(a)),np.max(abs(b)))<=1
    result=np.zeros(8)
    debit=np.zeros(3)
    used=7*W
    for i in range(3):
        j=(i+1)%3
        terms=[(d*(-5/32+C[j]/8),a[i],1.),(d*D[j]/8,b[i],1.),
               (d*(-5/32+C[i]/8),1.,a[j]),(d*D[i]/8,1.,b[j]),
               (d*d/8,a[i],a[j]),(d*d/8,b[i],b[j])]
        m=sum(abs(z) for z,_,_ in terms)
        for z,f,g in terms:
            for sign in [-1,1]:
                bary=np.zeros(3)
                bary[i]=(1+sign*f)/2
                bary[j]=(1+sign*np.sign(z)*g)/2
                result+=2*abs(z)*bern(bary)
        q=CENTRAL[i]-W-m
        assert q>0
        row=np.zeros(3);row[i]=row[j]=1
        result+=q*bern(row)
        used+=q+4*m
        debit[i]+=m;debit[j]+=m
    for i in range(3):
        p=ALONE[i]+.001
        e=(ALONE[i]-5*d*a[i]/16-W-debit[i])/p
        assert 0<e<1
        row=np.zeros(3);row[i]=e
        result+=p*bern(row)
        used+=p
    assert used<1
    result[0]+=1-used
    return result


def local(x,n):
    Z=seven(np.zeros(3))
    base=outer(x)+W*Z
    # If any factor vanishes the block has exactly its base distribution.
    for j in range(n):
        for w,v in grouping(x,j):
            base+=w*(seven(v)-Z)
    return base


def verify():
    rng=np.random.default_rng(4913)
    r0=out(maps()["pair"],0.)
    def oracle(x):
        return quantum(r0,PHI+2*np.arctan(x))
    rows=[]
    grid=[np.array(v)*R for v in product([0.,2/3,-2/3],repeat=3)]
    cases=grid+list(R*rng.uniform(-2/3,2/3,(72,3)))
    cases+=[R*2.**(-j)*np.array([.341,-.50,.49]) for j in [1,8,25,40,90]]
    for i,x in enumerate(cases):
        m=max(abs(x))
        n=max(2,ceil(log2(R/m))+1) if m else 1
        p=local(x,n)
        q=oracle(x)
        a,b,c=x
        target=poly(a,b,c,a*a,b*b,c*c)/(128*np.prod(1+x*x))
        rel=abs(p[-1]/target-1) if m else abs(p[-1])
        err=max(abs(p-q))
        loss=max(abs(erasures(p)-erasures(q)))
        single=max(abs((p-q)@S))
        pair=max(abs((p-q)@(S*np.roll(S,1,axis=1))))
        assert min(p)>-1.e-13 and max(err,single,pair,loss,abs(sum(p)-1),rel)<1.e-9
        frozen=max(abs(oracle([a,b,0])-q))
        rows.append(dict(case=i,x=a,y=b,z=c,minus=p[-1],err=err,loss=loss,
                         single=single,pair=pair,rel=rel,frozen=frozen))
    assert max(z["frozen"] for z in rows)>1.e-6
    save("darkcube-data",rows)
    check=[]
    for n in [10,100,1000]:
        err=0.
        for f in rng.random((n,3)):
            v=seven(f)
            neg=(S<0).astype(float)
            err=max(err,max(abs(v@neg-3)),max(abs(v@(neg*np.roll(neg,1,axis=1))-1)),
                    abs(v[-1]-np.prod(f)),abs(sum(v)-7))
        check.append(dict(n=n,error=err))
        assert err<1.e-12
    save("darkcube-seven",check)
    mass=[]
    coords=np.arange(-13,14)
    for i in range(3):
        grid=[coords,coords,coords]
        grid[i]=coords[abs(coords)>=3]
        L=np.stack(np.meshgrid(*grid,indexing="ij"),axis=-1)
        for j in [0,1,2,4,12,32]:
            r=R*2.**(-j)
            v=coeff(L,r)
            mx=np.max(v)
            assert v.size*3==COUNT and np.min(v)>.1*r*r and mx<60*r*r
            p=W/((j+1)*(j+2)*COUNT)
            mass.append(dict(side=i,j=j,count=v.size,lo=np.min(v)/r**2,hi=mx/r**2,
                             mass=p,scale=(mx/(128*p))**(1/3)))
    save("darkcube-mass",mass)
    cut=[]
    for j in range(1,11):
        x=R*2.**(-j)*np.array([.45,.32,-.56])
        p=local(x,j);q=local(x,j+2)
        assert p[-1]==0 and q[-1]>0
        cut.append(dict(n=j,cut=p[-1],exact=q[-1],coefficient=q[-1]*4**j))
    save("darkcube-cut",cut)


if __name__=="__main__":
    verify()
