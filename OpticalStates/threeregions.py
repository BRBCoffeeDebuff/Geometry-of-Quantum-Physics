"""49N. An exact center decomposition with a reserve for three disjoint patches."""
from fractions import Fraction as F
from itertools import product
from math import pi,ceil,log2
import numpy as np
from scipy.optimize import linprog
from phaseprice import out,maps
from twodials import quantum,S
from common import read,save
from darkcube import grouping,R

PHI=np.array([0.,pi/3,-pi/3])
IND=np.array(list(product(range(-1,3),repeat=3)))
GRID=IND[np.min(IND,axis=1)>=0]


def exact(i):
    a=[j for j in i if j>=0]
    c=[F(1),F(1,2),F(1,2)]
    def dot(x,y):
        return F(1) if x==y else F(1 if x*y==0 else -1,2)
    p=F(1)-F(5,8)*sum(c[x] for x in a)
    for j,x in enumerate(a):
        p+=sum(dot(x,y) for y in a[:j])/2 if j else F(0)
    if len(a)==3:
        p-=F(3,16)*sum(c[a[j]]*dot(a[j-1],a[j-2]) for j in range(3))
    return p/2**len(a)


def system():
    table=[exact(i) for i in IND]
    assert all(isinstance(x,F) for x in table)
    plans=np.array(list(product([0,1],repeat=9))).reshape(-1,3,3)
    A=np.array([np.prod([plans[:,j,k] if k!=-1 else np.ones(len(plans),int)
                         for j,k in enumerate(a)],axis=0) for a in IND])
    bad=np.array([x==0 for x in table])
    assert np.array_equal(bad,[set(i)=={0,1,2} for i in IND])
    ok=np.sum(A[bad],axis=0)==0
    return A[:,ok],plans[ok],table


def fit():
    A,P,B=system()
    n=len(P)
    for kind,mask in [("all",np.ones(n)),("sparse",(np.max(P.sum(axis=2),axis=1)<=1).astype(float))]:
        ans=linprog(np.r_[np.zeros(n),-1],A_eq=np.c_[A,A@mask],b_eq=np.array(B,float),method="highs")
        assert ans.success
        print(kind,n,mask.sum(),ans.x[-1],np.sum(ans.x[:-1]>1.e-10))
        print(F(float(ans.x[-1])).limit_denominator(10**8))
        p=ans.x[:-1]+ans.x[-1]*mask
        v=[F(float(x)).limit_denominator(10**8) for x in p]
        assert all(sum(t for a,t in zip(row,v) if a)==b for row,b in zip(A,B))
        save("threeregions-"+kind,[dict(bits="".join(map(str,g.ravel())),p=str(q)) for g,q in zip(P,v)])

from phaseprice import X,Y,I,kron
from darkcube import W,seven,poly
from darkpatch import erasures

SHIFT=3
RAD=R/8
STEP=4*RAD/3
PRICE=W/32


def verify_laws():
    A,P,B=system()
    sparse=np.max(P.sum(axis=2),axis=1)<=1
    assert len(P)==265 and sum(sparse)==58
    for kind,mask,cap in [("all",np.ones(len(P),bool),F(1,2304)),("sparse",sparse,F(7,2048))]:
        rows=read("threeregions-"+kind)
        assert len(rows)==len(P)
        assert all(row["bits"]=="".join(map(str,g.ravel())) for row,g in zip(rows,P))
        v=[F(row["p"]) for row in rows]
        assert min(v)>=0 and min(p for p,b in zip(v,mask) if b)==cap
        assert all(sum(t for a,t in zip(row,v) if a)==b for row,b in zip(A,B))
        for choice in GRID:
            bits=P[:,np.arange(3),choice]
            for s in S:
                val=sum(p for p,z in zip(v,np.all(1-2*bits==s,axis=1)) if z)
                assert val>=0 and (val==0)==(len(set(choice))==3 and max(s)<0)
    return P,np.array(v,float)


def costs():
    d=F(1,60000)
    # Each monomial coefficient uses a norm bound, independent of the state.
    smooth=sum(n*((1+d)**k-1) for n,k in [(9,1),(27,2),(21,3)])
    dark=6*F(1,32000)
    assert smooth+dark<F(7,2048)
    assert F(8*60*48114*4*5*1000,128*80000**2)<1
    return dict(smooth=float(smooth),dark=float(dark),limit=float(F(7,2048)),
                left=float(F(7,2048)-smooth-dark))


def initialize():
    P,v=verify_laws()
    state=out(maps()["pair"],0.)
    # c_i(a) is the change in one of the two equatorial vector components,
    # divided by STEP. Parity choices in these rows are all made at the source.
    codes=[];effects=[];signs=[];mass=[];centers=[]
    for h in IND[1:]:
        loc=np.flatnonzero(h>=0)
        sparse=np.zeros((3,3),int)
        sparse[loc,h[loc]]=1
        rows=np.all(P<=sparse,axis=(1,2))
        dark=len(set(h))==3 and min(h)>=0
        assert sum(rows)==2**len(loc)-int(dark)
        if dark:
            v[rows]-=PRICE
            centers.append(h.copy())
            continue
        for l in list(product([0,1,2],repeat=len(loc)))[1:]:
            ops=[I]*3
            dims=np.zeros(3,int)
            for j,i in enumerate(loc):
                u=PHI[h[i]]
                ops[i]=[(I-np.cos(u)*X-np.sin(u)*Y)/2,-STEP*X/2,-STEP*Y/2][l[j]]
                dims[i]=l[j]
            coef=np.trace(state@kron(*ops)).real
            v[rows]-=abs(coef)
            if coef==0:continue
            for g in product([-1,1],repeat=len(loc)):
                if np.prod(g)!=np.sign(coef):continue
                h0=np.ones(3);h0[loc]=g
                codes.append(h.copy());effects.append(dims);signs.append(h0);mass.append(2*abs(coef))
    assert min(v)>-1.e-13
    assert abs(sum(v)+sum(mass)+len(centers)*7*PRICE-1)<1.e-11
    return P,v,np.array(codes),np.array(effects),np.array(signs),np.array(mass),centers


def block(v):
    return np.prod(np.where(S==1,1-v[:,None,:],v[:,None,:]),axis=2)


def local(h,x,plans):
    P,v,codes,effects,signs,mass,centers=plans
    bits=P[:,np.arange(3),h]
    initial=v@block(bits)
    u=PHI[h];t=2*np.arctan(x)
    a=(-2*np.cos(u)*np.sin(t/2)**2-np.sin(u)*np.sin(t))/STEP
    b=(-2*np.sin(u)*np.sin(t/2)**2+np.cos(u)*np.sin(t))/STEP
    assert max(abs(np.r_[a,b]))<1+1.e-10
    f=np.stack([np.ones(3),a,b])[effects,np.arange(3)]
    q=(1+signs*f)/2*(codes==h)
    total=initial+mass@block(q)
    z=seven(np.zeros(3))
    broken=None
    for h0 in centers:
        mask=(h0==h)
        # The seven-row identity fixes every proper marginal even on a partial match.
        baseline=np.zeros(8)
        for s,w in zip(S,z):
            baseline[np.all(S==np.where(mask,s,1),axis=1)]+=w
        total+=PRICE*baseline
    broken=total.copy()
    if len(set(h))==3 and max(abs(x))>0:
        order=np.array([list(h).index(i) for i in [1,2,0]])
        mapping=[np.flatnonzero(np.all(S==s[order],axis=1))[0] for s in S]
        stop=max(SHIFT+1,int(ceil(log2(R/max(abs(x)))))+1)
        for j in range(SHIFT,stop):
            for p,r in grouping(x[order],j):
                assert max(2*r)<1
                total+=p/8*(seven(2*r)-z)[mapping]
    if tuple(h)==(1,2,0):broken=total.copy()
    return total,broken


def checks():
    save("threeregions-budget",[costs()])
    state=out(maps()["pair"],0.)
    plans=initialize()
    rng=np.random.default_rng(4914)
    rows=[]
    for h in GRID:
        for i,x in enumerate([np.zeros(3),np.array([1.,-1.,1.])*(STEP/2),
                              np.array([.31,.47,-.32])*RAD*2**(-15),
                              *rng.uniform(-STEP/2,STEP/2,(3,3))]):
            p,bad=local(h,x,plans)
            q=quantum(state,PHI[h]+2*np.arctan(x))
            err=max(abs(p-q))
            loss=max(abs(erasures(p)-erasures(q)))
            assert max(err,loss,-min(p),abs(sum(p)-1))<1.e-9
            rel=0.
            if len(set(h))==3 and i>0:
                u,v,t=[x[list(h).index(z)] for z in (1,2,0)]
                expected=poly(u,v,t,u*u,v*v,t*t)/(128*np.prod(1+x*x))
                rel=abs(p[-1]/expected-1.)
                assert rel<1.e-9
            if len(set(h))==3 and i==1:
                assert p[-1]>1.e-13
                assert (bad[-1]==0)==(tuple(h)!=(1,2,0))
            rows.append(dict(h="".join(map(str,h)),case=i,x=x[0],y=x[1],z=x[2],
                             minus=p[-1],err=err,loss=loss,rel=rel,broken=bad[-1]))
    save("threeregions-data",rows)
    print(costs(),len(plans[5]),"rows, max error",max(r["err"] for r in rows))


if __name__=="__main__":
    fit()
    checks()
