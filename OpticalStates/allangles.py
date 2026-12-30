"""49T. Independent local evaluation of the complete three-reader construction."""
from math import tan,pi
from itertools import permutations,product
import numpy as np
from mpmath import iv
from common import save,read
from phaseprice import out,maps
from twodials import quantum,S
from cutprice import positive,TERMS,H,UNIT,PAIRS,value,cuts
from realends import mirrored_data,testing,request,ROOTS
from darkpatch import erasures
from extrasigns import DEN

WIDTH=.002
FLIPS=list(product([False,True],repeat=2))
MIX=np.array([.33 if mark else .67 for flip,mark in FLIPS])/2
ASSIGN=list(permutations(range(3)))


def normal(sparse):
    data=read("allangles-cards")
    letters=np.array([[[1 if c=="+" else -1 for c in r[h]] for h in "ABC"] for r in data],np.int8)
    weights=np.array([int(r["charge"]) for r in data])/(6*DEN)
    indices=np.array(np.nonzero(sparse)).T
    simple=np.where(indices[:,:,None]==np.arange(1,19),-1,1).astype(np.int8)
    ref=simple[:,:,(15-np.arange(18))%18].copy()
    ref[:,:,16:]*=-1
    tables=np.concatenate([letters[:,o] for o in ASSIGN]+[simple,ref])
    masses=np.r_[np.tile(weights,6),sparse[sparse>0],np.full(len(indices),1.e-9)]
    assert abs(masses.sum()+42*WIDTH-1)<1.e-12 and min(masses)>0
    return tables,masses


def levels(depth):
    # Shared dyadic choices. Each tuple member describes one local ramp.
    # A missing member denotes the constant 1 prior to the denominator.
    w=[];info=[[] for _ in range(3)]
    for i,j,c,r in PAIRS:
        for t in range(depth):
            l=2.**(-t)
            for k in range(2**t):
                m=-1+(2*k+1)*l
                for e in [-1,1]:
                    w.append(2*l*l*c*UNIT)
                    for q in range(3):
                        if q==i:val=(e/l,-e*m/l)
                        elif q==j:val=(e*r/l,e*m/l)
                        else:val=(0,1)
                        info[q].append(val)
    w.extend(p*UNIT for p,_ in TERMS)
    w.append(WIDTH-sum(w))
    assert min(w)>0
    return np.array(w),np.array(info).transpose(0,2,1)


def local_rows(role,x,info):
    # One role, one local angle. No other setting enters.
    i=[1,2,0][role]
    u=np.clip(x/H,-1,1)
    s,b=info[i]
    f=np.r_[np.clip(s*u+b,0,1),[value(row[i],u) for _,row in TERMS],0.]/(1+x*x)
    a=np.ones_like(f);z=np.zeros_like(f)
    answers=[[f,1-f,f,z,z,a,1-f],[f,a,1-f,1-f,f,z,z],[f,z,z,a,1-f,1-f,f]]
    return 1-2*np.array(answers[i])


def responses(theta,position,configs,normal_tables,info):
    g,v,tags,_=configs
    ids,w,options=request(theta,g,v,tags)
    base=normal_tables[:,position,:][:,ids]@w
    # The default + answer outside a group, including one marked version.
    outer=np.ones((3,4,len(ids)))
    for r in range(3):
        for k,(flip,mark) in enumerate(FLIPS):
            for l,label in enumerate(ids):
                j=(15-label)%18 if flip else label
                role=2-r if flip else r
                sign=-1 if (mark and role==0 and j==17) else 1
                if flip and label>15:sign=-sign
                outer[r,k,l]=0 if tags[label]==r else sign
    default=outer@w
    result=[]
    for r in range(3):
        val=default[r,:,None,None]+np.zeros((4,7,info.shape[2]+len(TERMS)+1))
        for label,offset,factor in options:
            if label==r:val+=factor*local_rows(r,tan(offset/2),info)[None,:,:]
        result.append(val)
    assert np.max(np.abs(result))<1+1.e-10 and np.max(np.abs(base))<1+1.e-10
    return base,result


def direct(theta,cfg,law,dt):
    # Integrate the independent local sign means against fixed instructions.
    tables,masses=law
    w,info=dt
    base,roles=zip(*(responses(t,i,cfg,tables,info) for i,t in enumerate(theta)))
    allw=np.r_[masses,np.tile(np.broadcast_to(MIX[:,None,None]*w,(4,7,len(w))).ravel(),6)]
    assert abs(allw.sum()-1)<1.e-12
    e=np.stack([np.concatenate([b]+[r[o[i]].ravel() for o in ASSIGN])
                for i,(b,r) in enumerate(zip(base,roles))])
    return np.array([np.dot(allw,(1+a*e[0])*(1+b*e[1])*(1+c*e[2]))/8 for a,b,c in S])


def main():
    sparse=[]
    cfg=mirrored_data("allangles",(6,30),iv.mpf(1)/500,33,sparse)
    rows=testing(cfg,positive,4920)
    assert max(t["early"] for t in rows)>1.e-4
    save("allangles-data",rows)
    law=normal(sparse[0])
    rho=out(maps()["pair"],0.)
    rng=np.random.default_rng(83217)
    cases=[*rng.uniform(-2*pi,2*pi,(10,3)),ROOTS,ROOTS+pi/30,ROOTS-pi/30]
    for i,p in enumerate(ASSIGN):
        for u in [[.3,.7,-.9],[1.17,-1.23,1.5],[-1.,0.,1.],[.2,1.38,.9]]:
            cases.append((ROOTS+pi/30*np.array(u))[list(p)]+rng.integers(-1,2,3)*pi)
    results=[]
    for depth in [1,4,7]:
        levels0=levels(depth)
        for i,a in enumerate(cases):
            q=quantum(rho,a)
            observed=direct(a,cfg,law,levels0)
            from realends import projected
            fast=projected(a,*cfg,lambda *x:positive(*x,depth=depth,complete=False))[0]
            diff=max(abs(fast-observed))
            bound=UNIT*4*sum(c for _,_,c,_ in PAIRS)*2**(-depth)
            err=max(abs(q-observed))
            assert err<=bound+1.e-10 and diff<1.e-10 and abs(observed.sum()-1)<1.e-10
            results.append(dict(depth=depth,case=i,a=a[0],b=a[1],c=a[2],truncated=err,
                                bound=bound,agreement=diff,loss=max(abs(erasures(q)-erasures(observed)))))
    save("allangles-direct",results)
    print(len(law[1]),max(t["agreement"] for t in results))


if __name__=="__main__":
    main()
