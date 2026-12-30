"""49Q. Check the finite label law without the optimizer, using intervals and integers."""
from itertools import permutations, product, combinations_with_replacement as choose
from collections import Counter
from functools import lru_cache
from mpmath import iv
import numpy as np
from common import read,save
from tangentbox import mesh,tensor,chances

DEN=10**14


def axes(full=False,d=(6,30)):
    iv.dps=27
    v=[];tags=[]
    for j,c in enumerate([-60,0,60]):
        r=d[0]
        inner=[(-r,-r),(-r,0),(0,r),(r,r)]
        grid=list(d)+[60-a for a in d[-2::-1]]
        row=[(t,True) for t in inner]+[(t,False) for t in zip(grid,grid[1:])]
        if full:
            row.insert(4,((r,r),False))
            row.insert(0,((-r,-r),False))
        for (lo,hi),use in row:
            phi=(2*c+lo+hi)*iv.pi/360
            scale=iv.cos((hi-lo)*iv.pi/360)
            v.append((iv.cos(phi)/scale,iv.sin(phi)/scale))
            tags.append(j if use else -1)
    return v,tags


def ticket_values(name,n):
    # Minus indicators at each label, preceded by a column of ones for "any."
    rows=read(name+"-cards")
    words=np.array([[[1]+[int(z=="-") for z in r[h]] for h in "ABC"] for r in rows],np.int64)
    assert words.shape==(len(rows),3,n+1)
    assert all(set(r[k])<=set("+-") for r in rows for k in "ABC")
    v=np.array([int(r["charge"]) for r in rows],np.int64)
    assert min(v)>0 and sum(int(p) for p in v)<=DEN
    a,b,c=words.transpose(1,0,2)
    pairs=(a[:,:,None]*b[:,None,:]).reshape(len(a),-1)
    val=((pairs.T*v)@c).reshape((n+1,)*3)
    count=sum(val.transpose(o) for o in permutations(range(3)))
    signs=1-2*words[:,:,1:]
    changed=np.sum(signs[:,:,1:]!=signs[:,:,:-1],axis=2)
    return count,changed,v


def proof(name="extrasigns",full=False,d=(6,30),reserve=0,reflected=False,percent=0,sparse_out=None):
    v,tag=axes(full,d)
    n=len(v)
    cnt,changed,mass=ticket_values(name,n)
    V=[None]+v
    lab=[None]+tag
    @lru_cache(None)
    def pair(i,j):
        return sum(a*b for a,b in zip(V[i],V[j]))/2
    def minus(ids):
        p=iv.mpf(1)
        for j,i in enumerate(ids):
            p-=5*V[i][0]/8
            for k in ids[:j]:p+=pair(k,i)
        if len(ids)==3:
            p-=sum(3*V[i][0]*pair(ids[j-1],ids[j-2])/8 for j,i in enumerate(ids))
        return p/(2**len(ids))
    # Reserve seven-row terms on whole inner categories. All readers
    # answer plus outside their assigned category.
    if reflected:
        # Minus indicators for the reflection of a single-bit local plan.
        pivot=2*(n//3)+(5 if full else 3)
        Y=np.ones((n+1,n+1),np.int64)
        for i in range(n):
            Y[i+1]=np.arange(n+1)==1+(pivot-i)%n
            if i>pivot:Y[i+1]=1-Y[i+1]
        A=np.ones((n+1,)*3,np.int64)
        for p in product(range(1,n+1),repeat=3):
            if set(lab[i] for i in p)=={0,1,2}:A[p]=0
        reflected_sparse=np.einsum("ia,jb,kc,abc->ijk",Y,Y,Y,A,optimize=True)
    @lru_cache(None)
    def spent(ids):
        if not reserve:return 0
        def contribution(reverse,mark=False):
            s=0
            for k in permutations(range(3)):
                known=0
                for i,group in zip(ids,k):
                    # In the marked variant the first group answers minus on
                    # label 17. Its reflection answers plus on label 16.
                    if reverse and i-1>pivot:
                        if mark and group==2 and i-1==16:break
                        continue
                    if mark and not reverse and group==0 and i-1==17:continue
                    if lab[i]!=group:break
                    known+=1
                else:
                    s+=2**(3-known)-1
            return s
        # Reflection interchanges the two extreme categories. Summing over
        # all six permutations removes the need to relabel them explicitly.
        if reflected:
            pre=reflected_sparse[(0,)*(3-len(ids))+ids]
            base=contribution(False)+contribution(True)
            if percent:
                assert n==18 and not full and 0<percent<100
                marked=contribution(False,True)+contribution(True,True)
                return reserve*((100-percent)*base+percent*marked)/200+iv.mpf(int(pre))/10**9
            return reserve*base/2+iv.mpf(int(pre))/10**9
        return reserve*contribution(False)
    R=np.empty(cnt.shape,object)
    for raw in choose(range(n+1),3):
        ids=tuple(i for i in raw if i)
        if len(ids)==3 and set(lab[i] for i in ids)=={0,1,2}:
            assert cnt[raw]==0
            v0=iv.mpf(0)
        else:
            v0=minus(ids)-iv.mpf(int(cnt[raw]))/(6*DEN)-spent(ids)
        for idx in set(permutations(raw)):R[idx]=v0
    # Exact inclusion-exclusion for plans with at most one minus per site.
    for j in range(3):
        z=np.moveaxis(R,j,0)
        z[0]=z[0]-np.sum(z[1:],axis=0)
    nz=[x for x in R.ravel() if x>0]
    assert all(x>=0 for x in R.ravel())
    assert len(nz)==(n+1)**3-384
    assert min(nz)>1.e-12
    assert max(nz)<1.e-6
    top=np.max(changed,axis=1)
    info=dict(labels=n,rows=len(mass),charge=int(sum(mass)),sparse=len(nz),
              minimum=float(min(nz).mid),maximum=float(max(nz).mid),largest_changes=int(max(top)))
    # Reconstruct all moments directly from the exact residual plans.
    r=np.array([float(x.mid) for x in R.ravel()]).reshape(R.shape)
    if sparse_out is not None:sparse_out.append(r.copy())
    for j in range(3):
        z=np.moveaxis(r,j,0);z[0]=np.sum(z,axis=0)
    r+=cnt/(6*DEN)
    if reserve:
        for raw in product(range(n+1),repeat=3):
            r[raw]+=float(spent(tuple(i for i in raw if i)).mid)
    return info,r,top,mass


def check():
    info,r,top,mass=proof()
    save("extrasigns-budget",[info])
    print(info)
    save("extrasigns-changes",[dict(changes=k,plans=int(np.sum(top==k)),probability=int(sum(mass[top==k]))/DEN)
                               for k in sorted(set(top))])
    v,tags=mesh(np.deg2rad([6,30]))
    t=tensor(v,tags)
    # For each event use inclusion-exclusion over the plus signs.
    results=[]
    for s,p in chances(t):
        probs=np.zeros_like(p)
        for flag in product([0,1],repeat=3):
            if any(a==-1 and z==0 for a,z in zip(s,flag)):continue
            count=sum(a==1 and z==1 for a,z in zip(s,flag))
            idx=tuple(slice(1,None) if z else slice(0,1) for z in flag)
            probs+=(-1)**count*r[idx]
        err=np.max(abs(probs-p))
        assert err<1.e-10 and np.min(probs)>-1.e-10
        results.append(dict(signs="".join("+" if u==1 else "-" for u in s),lowest=np.min(p),err=err))
    save("extrasigns-data",results)
    rows=[]
    for d in [[6,30],[8,30],[5,15,30],[1,6,30]]:
        v,tags=mesh(np.deg2rad(d))
        dup=[i for i in range(len(v)) if i%(len(v)//3) in [0,3]]
        ts=tensor(np.vstack([v,v[dup]]),np.r_[tags,[-1]*6])
        rows.append(dict(gap=" ".join(map(str,d)),labels=len(v)+6,minimum=min(np.min(a) for s,a in chances(ts))))
    save("extrasigns-copies",rows)


if __name__=="__main__":
    check()
