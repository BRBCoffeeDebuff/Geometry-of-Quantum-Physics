"""49Y. One bounded statistic on the full experiment."""
from math import pi,sqrt,log,ceil
from itertools import product
import numpy as np
from common import save
from partialsigns import V,rates,label
from phaseprice import maps,out
from twodials import quantum,S

W=np.array([1.,1.,.8,.125,0.])
LIMIT=1-1/sqrt(2)
DIRECTIONS=pi/4+np.arange(4)*pi/2


def value(w,s,t,a):
    return 2*s*w*np.cos(t-a)+1-np.hypot(1,w)


def expected(w,r,v):
    return r@(1+w*v*V-np.hypot(1,w))


def quantum_score(eta,v):
    # Independent enumeration over the full quantum distribution and all masks.
    parent=maps()["pair"]
    total=0.;mass=np.zeros(5)
    for t,a in product(DIRECTIONS,[0,pi/2]):
        p=((1+v)*quantum(out(parent,t),[a]*3)+(1-v)*quantum(out(parent,t+pi),[a]*3))/2
        for mask in product([0,1],repeat=3):
            prob=np.prod(np.where(mask,eta,1-np.array(eta)))
            for signs,q in zip(S,p):
                j,s=label(signs*mask)
                mass[j]+=q*prob/8
                total+=q*prob/8*value(W[j],s,t,a)
    assert abs(mass.sum()-1)<1.e-10
    return total,mass


def bound():
    rows=[]
    for i,j,x,y in product(range(5),range(5),[1,-1],[1,-1]):
        a,b=W[i],W[j]
        price=1-(np.hypot(1,a)+np.hypot(1,b))/2
        h=np.array([x*a,y*b])
        best=price+np.linalg.norm(h)/2
        same=price+abs(x*a+y*b)/2
        assert best<=LIMIT+1.e-10
        rows.append(dict(first=i,second=j,x=x,y=y,ceiling=best,same_axis=same))
    assert max(z["same_axis"] for z in rows)>LIMIT+.2
    assert abs(max(z["ceiling"] for z in rows)-LIMIT)<1.e-10
    save("fivescores-bound",rows)


def main():
    bound()
    data=[]
    for e,v in [(.8,.995),(.9,.995),(.98,.995),(1.,1.),(.7,1.),(.75,.995),(0.,.995)]:
        r=rates(e)
        mean=expected(W,r,v)
        total,mass=quantum_score(np.full(3,e),v)
        assert abs(mean-total)<1.e-10 and max(abs(mass-r))<1.e-10
        wopt=np.minimum(1,v*V/np.sqrt(1-(v*V)**2))
        optimum=expected(wopt,r,v)
        first=expected(np.array([1.,0,0,0,0]),r,v)
        match=expected(np.array([1.,1.,0,0,0]),r,v)
        assert optimum+1.e-10>=mean
        margin=mean-LIMIT-.010
        n=ceil(4*(sqrt(log(100))+sqrt(log(10)))**2/margin**2) if margin>0 else 0
        cut=LIMIT+.005+2*sqrt(log(100)/n) if n else 0
        data.append(dict(eff=e,visibility=v,triple=first-LIMIT,matching=match-LIMIT,weighted=mean-LIMIT,
                         best=optimum-LIMIT,score=mean,raw=total,n=n,threshold=cut))
    save("fivescores-data",data)
    print(data[:3])
    # Hold efficiency product and average distinct from identical efficiencies.
    rows=[]
    for e in [[.8,.8,.8],[.65,.8,.95],[.6,.8,1.],[.9,.9,.9],[.8,.9,1.]]:
        q,r=quantum_score(np.array(e),.995)
        assert abs(expected(W,r,.995)-q)<1.e-10
        rows.append(dict(first=e[0],second=e[1],third=e[2],score=q,excess=q-LIMIT))
    save("fivescores-unequal",rows)


if __name__=="__main__":
    main()
