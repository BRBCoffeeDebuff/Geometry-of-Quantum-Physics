"""49P. Finite outer vertices separated into six dark boxes and regular cells."""
from itertools import combinations_with_replacement as choose,product
from math import pi,cos,sin,tan
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import hstack
from neardark import incidence

ROOTS=np.array([-pi/3,0.,pi/3])


def unit(a):
    return np.array([cos(a),sin(a)])


def corner(a,b):
    return unit((a+b)/2)/cos((b-a)/2)


def mesh(gaps):
    r=gaps[0]
    rows=[];tags=[]
    for i,u in enumerate(ROOTS):
        rows.extend([unit(u-r),corner(u-r,u),corner(u,u+r),unit(u+r)])
        tags.extend([i]*4)
        grid=[u+t for t in gaps]+[u+pi/3-t for t in reversed(gaps[:-1])]
        assert min(np.diff(grid))>0
        for a,b in zip(grid,grid[1:]):
            rows.append(corner(a,b));tags.append(-1)
    return np.array(rows),np.array(tags)


def tensor(v,tags,change=True):
    x,y=v.T
    one=.625*x
    two=.5*(v@v.T)
    r=x[:,None,None]*(2*two)[None,:,:]
    three=3/16*(r+r.transpose(1,0,2)+r.transpose(1,2,0))
    dark=(tags[:,None,None]>=0)&(tags[None,:,None]>=0)&(tags[None,None,:]>=0)
    dark &= (tags[:,None,None]!=tags[None,:,None])&(tags[:,None,None]!=tags[None,None,:])&(tags[None,:,None]!=tags[None,None,:])
    minus=np.ones_like(three)
    for i in range(3):
        minus-=one.reshape([-1 if k==i else 1 for k in range(3)])
        minus+=np.expand_dims(two,i)
    if change:three[dark]=minus[dark]
    return one,two,three


def chances(t):
    one,two,three=t
    for s in product([-1,1],repeat=3):
        a=1+np.prod(s)*three
        for i in range(3):
            a+=s[i]*one.reshape([-1 if k==i else 1 for k in range(3)])
            a+=s[i-1]*s[i-2]*np.expand_dims(two,i)
        yield s,a/8


def diff(t):
    # Inverse of the sign matrix on ordered axes. At the wrap, negate the prior row.
    result=[]
    for p in t:
        q=p.copy()
        for i in range(q.ndim):
            prev=np.roll(q,1,axis=i)
            sl=[slice(None)]*q.ndim
            sl[i]=0
            prev[tuple(sl)]*=-1
            q=(q-prev)/2
        result.append(q)
    return result


def fit(t,raw=False):
    n=len(t[0])
    B,keys,cols=incidence(n)
    val=diff(t)
    rhs=np.array([6*val[len(i)-1][i] if i else 0 for i in keys])
    ans=linprog(np.r_[np.zeros(len(cols)),-1],A_eq=hstack([B,-rhs[:,None]]),
              b_eq=np.r_[6.,np.zeros(len(keys)-1)],method="highs",
              options={"primal_feasibility_tolerance":1.e-9,"dual_feasibility_tolerance":1.e-9})
    assert ans.success,ans.message
    return (ans,B,keys,cols) if raw else -ans.fun

from common import read,save


def direct_bounds(v,tags,p):
    # Evaluate the dual polynomial after taking the adjoint sign difference.
    # Inputs have tabulated component intervals for the six-degree mesh.
    from mpmath import iv
    from fractions import Fraction
    n=len(v)
    def val(j):
        return v[j][0]
    def dot(i,j):
        return sum(x*y for x,y in zip(v[i],v[j]))/2
    def event(ids):
        if not ids:return 1
        if len(ids)==1:return val(ids[0])*5/8
        if len(ids)==2:return dot(*ids)
        i,j,k=ids
        if {tags[a] for a in ids}=={0,1,2}:
            return 1-5*(val(i)+val(j)+val(k))/8+dot(i,j)+dot(j,k)+dot(k,i)
        return 3*(val(i)*dot(j,k)+val(j)*dot(k,i)+val(k)*dot(i,j))/8
    from collections import Counter
    w=Counter()
    for ids,num in p.items():
        for z in product([0,1],repeat=len(ids)):
            key=tuple(sorted((j-b)%n for j,b in zip(ids,z)))
            w[key]+=Fraction(num*(-1)**sum(b and j!=0 for j,b in zip(ids,z)),2**len(ids))
    ans=iv.mpf(0)
    for ids,g in w.items():
        if g:
            ans+=event(ids)*g.numerator/g.denominator
    return ans


def certify():
    from mpmath import iv
    iv.dps=24
    p={}
    for entry in read("tangentbox-dual"):
        t=tuple(int(j) for j in entry["indices"].split())
        assert t not in p
        p[t]=int(entry["integer"])
    B,keys,_=incidence(18)
    assert set(p.keys())==set(keys)
    ceiling=np.array([p[k] for k in keys])@B
    assert np.max(ceiling)==0
    v=[];tags=[]
    for j,c in enumerate([-60,0,60]):
        for low,high in [(-6,-6),(-6,0),(0,6),(6,6),(6,30),(30,54)]:
            phi=(2*c+low+high)*iv.pi/360
            scale=iv.cos((high-low)*iv.pi/360)
            v.append((iv.cos(phi)/scale,iv.sin(phi)/scale))
            tags.append(j if low<6 or high<=6 else -1)
    a=direct_bounds(v,tags,p)
    assert a>.020832 and a<.020833
    print(a)


def at(angle,gaps):
    # Return label indices, positive weights and an antipodal outcome flip.
    delta=pi/3
    j=int(np.floor((angle+pi/3+1.e-14)/delta))
    if angle-(j-1)*delta>delta-gaps[0]:
        j+=1
    u=(j-1)*delta
    local=angle-u
    start=(j%3)*(2*len(gaps)+2)
    side=(-1)**(j//3)
    if abs(local)<=gaps[0]+1.e-14:
        r=gaps[0]
        # The chord at x=cos r and the inner tangent segment at x=1.
        a=(1-cos(local))/(1-cos(r))
        t=sin(local)/(a*sin(r)+(1-a)*tan(r/2))
        p=np.array([a*(1-t),(1-a)*(1-t),(1-a)*(1+t),a*(1+t)])/2
        return np.arange(start,start+4),p*side,j%3
    edges=np.r_[gaps,delta-np.array(gaps[-2::-1])]
    j0=np.searchsorted(edges,local)-1
    a,b=edges[j0:j0+2];mid=(a+b)/2
    # In the gap the ray intersects the segment joining adjacent tangent
    # intersections. Mix with the zero vector by an independent fair sign.
    k=start+4+j0
    lo=a if j0==0 else (a+edges[j0-1])/2
    hi=b if j0==len(edges)-2 else (b+edges[j0+2])/2
    L=(lo,a) if j0==0 else (edges[j0-1],a)
    H=(hi,b) if j0==len(edges)-2 else (b,edges[j0+2])
    if local<=mid:
        endpoints=[corner(*L),corner(a,b)]
        ids=[k-1,k]
    else:
        endpoints=[corner(a,b),corner(*H)]
        ids=[k,k+1]
    p=np.linalg.solve(np.array(endpoints).T,unit(local))
    ids=np.array(ids)
    p[ids>=6*len(gaps)+6]*=-1
    return ids%(6*len(gaps)+6),p*side,-1


def trials():
    from twodials import quantum
    from phaseprice import out,maps
    from math import prod
    rng=np.random.default_rng(4916)
    rows=[]
    state=out(maps()["pair"],0.)
    for angles in [[6,30],[2,9,30]]:
        g=np.deg2rad(angles)
        v,tags=mesh(g)
        # Separate external copies at both ends of each gap, so a regular
        # interpolation never uses the dark correction by accident.
        dup=np.flatnonzero((np.arange(len(v))%(len(v)//3)==0)|(np.arange(len(v))%(len(v)//3)==3))
        mapping=np.arange(len(v));mapping[dup]=np.arange(len(v),len(v)+6)
        one,two,three=tensor(np.vstack([v,v[dup]]),np.r_[tags,[-1]*6])
        original=tensor(v,tags)[2]
        for j,h in enumerate([*rng.uniform(-pi,pi,(72,3)),
                              *[ROOTS+g[0]*r for r in rng.uniform(-1,1,(12,3))]]):
            ans=[at(x,g) for x in h]
            for (indices,w,cat),angle in zip(ans,h):
                assert sum(abs(w))<=1+1.e-9 and max(abs(w@v[indices]-unit(angle)))<1.e-10
            old=original[np.ix_(*[z[0] for z in ans])]
            for _,w,_ in ans:old=w@old.reshape(len(w),-1)
            ans=[(mapping[i] if cat<0 else i,w,cat) for i,w,cat in ans]
            one0=[w@one[i] for i,w,_ in ans]
            two0=[p@two[np.ix_(i,k)]@q for (i,p,_),(k,q,_) in zip(ans[1:]+ans[:1],ans[2:]+ans[:2])]
            tri=three[np.ix_(*[z[0] for z in ans])]
            for _,w,_ in ans:tri=w@tri.reshape(len(w),-1)
            tri=tri.item()
            dark={z[2] for z in ans}=={0,1,2}
            calc=np.array([(1+np.dot(s,one0)+np.dot(np.roll(s,1)*np.roll(s,-1),two0)+prod(s)*tri)/8
                           for s in product([1,-1],repeat=3)])
            direct=quantum(state,h)
            err=max(abs(calc-direct))
            if not dark:assert err<1.e-9
            rows.append(dict(mesh=len(v),test=j,dark=int(dark),alias=abs(tri-old.item())/8,err=err,minimum=min(calc)))
    save("tangentbox-test",rows)


def run():
    rows=[]
    for d in [[6,30],[8,30],[5,15,30],[1,6,30]]:
        v,a=mesh(np.deg2rad(d))
        t=tensor(v,a)
        b=min(np.min(c) for _,c in chances(tensor(v,a,False)))
        c=min(np.min(q) for _,q in chances(t))
        assert b<0 and c>-1.e-10
        r,B,keys,cols=fit(t,True)
        assert -r.fun<1-1.e-8
        if d==[6,30]:
            z=np.rint(-6*r.eqlin.marginals/r.fun).astype(int)
            save("tangentbox-dual",[dict(indices=" ".join(map(str,k)),integer=int(p)) for k,p in zip(keys,z)])
        rows.append(dict(mesh=len(v),gaps=" ".join(map(str,d)),unmodified=b,changed=c,retained=-r.fun))
    save("tangentbox-data",rows)
    certify()
    trials()


if __name__=="__main__":
    run()
