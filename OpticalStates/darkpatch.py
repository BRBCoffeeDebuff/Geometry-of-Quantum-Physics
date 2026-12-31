"""49L. One local law on a full neighborhood of the dark pair of angles."""
from math import pi,cos,sin,atan,sqrt
from itertools import product
import numpy as np
from common import save
from twodials import S,quantum
from phaseprice import out,maps

R=.025
H=3/16
TWO=S[::2,:2]


def window(s):
    a=abs(s)
    if a<=2/3:return 1.
    if a>=1:return 0.
    return cos((3*a-2)*pi/2)**2


def polar(u,v,y):
    return (10*(u*v+y*y)-4*(u+v)*y+
            4*sqrt(3)*(u*v*y+(u+v)*y*y/2)+4*u*v*y*y)


def arc(j,x):
    # Response list for a single site. Input x is the tangent coordinate
    # with the second site reflected. First index selects which site.
    r=R*2.**(-j)
    p=.05/((j+1)*(j+2))
    amp=r*sqrt(15/p)
    s=x/r
    w=window(s);w2=window(2*s)
    L=[];U=[];V=[]
    for sign in [1,-1]:
        a=sign*r/3;b=sign*r
        t=min(1.,max(0.,(x-a)/(b-a)))
        for coef,(l,m) in zip([(1-t)**2,2*t*(1-t),t*t],[(a,a),(a,b),(b,b)]):
            L.append(amp*(w-w2)*coef/(1+x*x) if sign*x>0 else 0.)
            z=amp*polar(l,m,x)/(30*r*r*(1+x*x)) if w else 0.
            U.append(w*z)
            V.append(w2*z)
    return p/12,np.array(L+V),np.array(U+L)


def pair(p,q):
    return np.prod(np.where(TWO==1,[1-p,1-q],[p,q]),1)


def minus(x,y,n):
    # Keep every row, including those with zero triple contribution. The finite
    # cut fills the unused probability with a deterministic pair of pluses.
    vals=np.array([.05/(n+1),0.,0.,0.])
    A=B=0.
    for j in range(n):
        w,F,_=arc(j,x)
        _,_,G=arc(j,y)
        assert min(min(F),min(G))>=-1.e-14 and max(max(F),max(G))<=1.
        A+=w*sum(F);B+=w*sum(G)
        vals+=w*np.array([(1-F)@(1-G),(1-F)@G,F@(1-G),F@G])
    a=(.5-cos(pi/3+2*atan(x))/6-A)/.475
    b=(.5-cos(pi/3+2*atan(y))/6-B)/.475
    assert 0<a<1 and 0<b<1
    return vals+.475*(pair(a,0)+pair(0,b))


def plus(x,y):
    a=2*atan(x);b=-2*atan(y)
    u=pi/3+a;v=-pi/3+b
    means=9/13*np.cos([u,v])
    probs=np.zeros(4)
    for i,p,am in [(0,.9,.6),(1,.1,18.)]:
        angle=pi/3+i*pi/2
        A=am*[cos(a),sin(a)][i]
        B=(59/338*cos(angle)*cos(v)+11/26*sin(angle)*sin(v))/(p*am)
        for sign in [1,-1]:
            M=means+sign*np.array([A,B])
            assert np.max(abs(M))<1
            probs+=p/2*pair(*((1-M)/2))
    return probs


def local(x,y,n=12):
    return np.stack([(1-H)*plus(x,y),H*minus(x,y,n)],axis=1).ravel()


def triple(x,y):
    return (10*(x*x+y*y)-8*x*y+4*sqrt(3)*x*y*(x+y)+4*x*x*y*y)/(128*(1+x*x)*(1+y*y))


def erasures(p):
    return np.array([.9**(3-a.count(0))*.1**a.count(0)*
                     sum(p[np.all((np.array(a)==0)|(S==a),axis=1)])
                     for a in product([1,0,-1],repeat=3)])


def main():
    rng=np.random.default_rng(4912)
    state=out(maps()["pair"],0.)
    hs=R*np.array([0,2/3,1/3,.5,.25,-.25,-.5,-1/3,-2/3])
    cases=[*product(hs,repeat=2),*rng.uniform(-2*R/3,2*R/3,(128,2)),
           *[(.54*R*2.**(-j),-.27*R*2.**(-j)) for j in [8,18,30,64,100]]]
    rows=[]
    for i,(x,y) in enumerate(cases):
        n=12 if not max(abs(x),abs(y)) else max(12,int(np.ceil(np.log2(R/max(abs(x),abs(y)))))+1)
        p=local(x,y,n)
        oracle=quantum(state,[pi/3+2*atan(x),-pi/3-2*atan(y),0])
        err=np.max(abs(p-oracle))
        er=np.max(abs(erasures(p)-erasures(oracle)))
        f=triple(x,y)
        rel=abs(p[-1]/f-1) if f>0 else abs(p[-1])
        assert max(err,er,rel,abs(sum(p)-1),-min(p))<1.e-10
        rows.append(dict(i=i,x=x,y=y,n=n,minus=p[-1],error=err,loss=er,rel=rel))
    save("darkpatch-data",rows)
    cuts=[]
    for j in range(12):
        n=j+1
        x=R*2.**(-n)*.5;y=-x
        a=local(x,y,n)[-1];b=local(x,y,n+2)[-1]
        assert a==0 and b>0
        cuts.append(dict(levels=n,x=x,y=y,cut=a,exact=b,scaled=b*4**n))
    save("darkpatch-cut",cuts)
    mass=[]
    for j in [0,1,2,3,4,8,12,16,24,32,40]:
        r=R*2.**(-j)
        vals=[];coef=[]
        for x in np.linspace(-1,1,401)*r:
            w,F,G=arc(j,x)
            vals.append(np.r_[F,G])
            for s in [-r,r]:
                coef.extend([polar(a,b,x)/r**2 for a,b in [(s,s),(s/3,s),(s/3,s/3)]])
        v=np.array(vals)
        assert min(coef)>.5 and max(coef)<30
        root=np.sqrt(np.maximum(v,0))
        mass.append(dict(j=j,p=12*w,coefficient_min=min(coef),coefficient_max=max(coef),
                         highest=v.max(),root_change=np.max(abs(root-root[200]))))
    save("darkpatch-mass",mass)
    sample=[]
    for x,y in [(0.,0.),(.015,.006),(.01,.01),(-.013,.005)]:
        table=local(x,y)
        sample.append(dict(x=x,y=y,**{"s"+"".join("p" if i==1 else "m" for i in s):p for s,p in zip(S,table)}))
    save("darkpatch-signs",sample)


if __name__=="__main__":
    main()
