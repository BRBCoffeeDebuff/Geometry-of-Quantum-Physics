"""49R. Use endpoints of a restored arc as labels for interpolation in its gaps."""
from itertools import product
from math import pi,cos,sin,tan,prod
from mpmath import iv
import numpy as np
from common import save
from twodials import quantum,S
from phaseprice import maps,out
from darkcube import poly
from darkpatch import erasures
from extrasigns import proof
from tangentbox import mesh,tensor,at,ROOTS


def request(angle,gaps,v,tags):
    ids,w,cat=at(angle,gaps)
    if cat>=0:
        # An in-arc request is restored as a whole, not per interpolation vertex.
        delta=angle-ROOTS[cat]
        options=[(cat,delta-pi*round(delta/pi),sum(w))]
    else:
        # A neighboring endpoint is already a physical in-arc setting.
        options=[(tags[i],np.arctan2(v[i,1],v[i,0])-ROOTS[tags[i]] if tags[i]>=0 else 0.,u)
                 for i,u in zip(ids,w)]
    assert sum(abs(x[2]) for x in options)<1+1.e-9
    return ids,w,options


def projected(angles,gaps,v,tags,T,restore):
    req=[request(h,gaps,v,tags) for h in angles]
    one,two,three=T
    singles=[w@one[i] for i,w,_ in req]
    pairs=[a@two[np.ix_(j,k)]@b for (j,a,_),(k,b,_) in zip(req[1:]+req[:1],req[2:]+req[:2])]
    t=three[np.ix_(*[i for i,_,_ in req])]
    for _,w,_ in req:t=w@t.reshape(len(w),-1)
    t=t.item()
    amount=0.
    for opt in product(*(k for _,_,k in req)):
        if {o[0] for o in opt}=={0,1,2}:
            xy={j:tan(a/2) for j,a,w in opt}
            # Fractions use angles reduced to their principal central interval.
            xyz=[xy[i] for i in [2,0,1]]
            amount+=prod(w for _,_,w in opt)*restore(*xyz)
    ordinary=(1+S@singles+(np.roll(S,1,axis=1)*np.roll(S,-1,axis=1))@pairs+S.prod(1)*t)/8
    return ordinary-S.prod(1)*amount,ordinary


def wanted(x,y,z):
    return poly(x,y,z,x*x,y*y,z*z)/(128*(1+x*x)*(1+y*y)*(1+z*z))


def mirrored_data(name,d,reserve,percent=0,sparse_out=None):
    info,r,top,mass=proof(name,False,d,reserve,True,percent,sparse_out)
    print(info)
    g=np.deg2rad(d)
    v,tags=mesh(g)
    # Directly reconstruct plus/minus moments via all subsets of minus signs.
    q=r[1:,0,0]
    p=r[1:,1:,0]
    s=r[1:,1:,1:]
    a=1-2*q
    b=1-2*(q[:,None]+q[None,:])+4*p
    c=1-2*(q[:,None,None]+q[None,:,None]+q[None,None,:])+4*(p[:,:,None]+p[:,None,:]+p[None,:,:])-8*s
    T=(a,b,c)
    err=max(np.max(abs(j-k)) for j,k in zip(tensor(v,tags),T))
    assert err<1.e-9
    info.update(reserve=float(reserve.mid),error=err)
    save(name+"-budget",[info])
    return g,v,tags,T


def testing(cfg,restore,seed):
    g,v,tags,T=cfg
    R=out(maps()["pair"],0.)
    rng=np.random.default_rng(seed)
    cases=[*rng.uniform(-pi,pi,(240,3)),*list(product(range(-1,2),repeat=3))]
    # Test combinations of gap, boundary and inner requests in the dark triples.
    for z in product([0.,.72,1.,1.04,1.35,-1.35],repeat=3):
        cases.append(ROOTS+g[0]*np.array(z))
    for z in product([0,1],repeat=3):
        cases.append(ROOTS+pi*np.array(z)+g[0]*np.array([-.7,.5,1.18]))
    rows=[]
    for j,u in enumerate(cases):
        model,early=projected(u,g,v,tags,T,restore)
        obs=quantum(R,u)
        err=max(abs(model-obs))
        loss=max(abs(erasures(model)-erasures(obs)))
        assert max(err,loss,abs(sum(model)-1),-min(model))<1.e-9
        rows.append(dict(i=j,a=u[0],b=u[1],c=u[2],err=err,miss=loss,early=max(abs(early-obs))))
    return rows


def main():
    cfg=mirrored_data("realends",(6,30),iv.mpf(1)/625)
    tests=testing(cfg,wanted,4918)
    save("realends-data",tests)
    assert max(x["early"] for x in tests)>1.e-4
    radius=tan(pi/60)
    bounds=[]
    for z in product([-1,1],repeat=3):
        w=wanted(*(np.array(z)*radius))
        bounds.append(dict(x=z[0],y=z[1],z=z[2],required=w,reserve=.0016))
    save("realends-corners",bounds)


if __name__=="__main__":
    main()
