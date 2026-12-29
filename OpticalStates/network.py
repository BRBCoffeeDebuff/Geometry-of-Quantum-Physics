"""38Y. Passive networks, grounded potentials and all signed marks."""
from fractions import Fraction as F
from math import ceil,exp,log,prod
from itertools import combinations
from functools import lru_cache
import numpy as np
from common import save


def grounded(m,edges):
    C=np.zeros((m+1,m+1))
    for i,j,w in edges:
        C[i,i]+=w
        C[j,j]+=w
        C[i,j]-=w
        C[j,i]-=w
    return C[1:,1:]


def components(vertices,edges):
    parts=[{i} for i in vertices]
    for a,b,_ in edges:
        A=next((s for s in parts if a in s),None)
        B=next((s for s in parts if b in s),None)
        if A is not None and B is not None and A!=B:
            A.update(B)
            parts.remove(B)
    return parts


def forests(m,edges):
    # Independent enumeration by subsets of edges, using exact integer weights.
    verts=range(m+1)
    trees=sum(prod(e[-1] for e in t) for t in combinations(edges,m)
              if len(components(verts,t))==1)
    cuts={}
    for t in combinations(edges,m-1):
        parts=components(verts,t)
        if len(parts)==2:
            S=tuple(sorted(next(s for s in parts if 0 not in s)))
            cuts[S]=cuts.get(S,0)+prod(e[-1] for e in t)
    return trees,cuts


@lru_cache(None)
def candidates(m):
    k=np.indices((5,)*m,dtype=int).reshape(m,-1).T-2
    return k[~((k.min(axis=1)>=0)&(k.sum(axis=1)<=1))]


def metrics(m,edges,tag):
    C=grounded(m,edges)
    G=np.linalg.inv(C)
    trees,cuts=forests(m,edges)
    assert abs(trees-np.linalg.det(C))<max(1e-9,1e-12*trees)
    A=np.zeros((m,m),dtype=np.int64)
    for S,w in cuts.items():
        z=np.array([int(i in S) for i in range(1,m+1)])
        A+=w*np.outer(z,z)
    delta=np.max(abs(A/trees-G))
    assert delta<1e-9
    k=candidates(m)
    d=(k*(k@A)).sum(axis=1)-k@A.diagonal()
    y=(k*(k@G)).sum(axis=1)-k@G.diagonal()
    err=max(abs(d/trees-y))
    assert err<1e-9
    gap=int(d.min())
    broken=[i for i in range(m+1) if len(components(set(range(m+1))-{i},edges))>1]
    equal=bool(np.ptp(A.diagonal())==0)
    bound=2*min([cuts.get((i,),0) for i in range(1,m+1)]+[cuts.get(tuple(range(1,m+1)),0)])
    pairs=all(0<A[i,j]<min(A[i,i],A[j,j]) for i,j in combinations(range(m),2))
    assert gap>=bound and (gap>0)==(bound>0)==(not broken)==pairs
    assert not equal or (gap>0)==(0 not in broken)
    return dict(name=tag,vertices=m+1,edges=len(edges),trees=trees,
                removed=' '.join(map(str,broken)),equal_cost=int(equal),pairs_ok=int(pairs),
                box_gap=gap/trees,bound=bound/trees,entry_error=delta,energy_error=err)


def exhaustive():
    detail,summary=[],[]
    for m in range(1,5):
        edges=[(i,j,1) for i,j in combinations(range(m+1),2)]
        rows=[]
        for mask in range(1<<len(edges)):
            e=[z for j,z in enumerate(edges) if (mask>>j)&1]
            if len(components(range(m+1),e))==1:
                rows.append(metrics(m,e,'mask_'+str(mask)))
        assert len(rows)==[0,1,4,38,728][m]
        detail.extend(rows)
        summary.append(dict(vertices=m+1,connected=len(rows),
              matched=sum(a['equal_cost'] for a in rows),
              protected=sum(a['pairs_ok'] for a in rows),
              matched_protected=sum(a['pairs_ok']*a['equal_cost'] for a in rows),
              max_energy_error=max(a['energy_error'] for a in rows)))
    save('network-data',summary)
    save('network-graphs',detail)
    r=[]
    for m in [3,4,5,6]:
        path=[(i,i+1,i+2) for i in range(m)]
        ring=path+[(0,m,3)]
        mesh=ring+[(i,i+2,(3*i+4)%7+1) for i in range(m-1)]
        star=[(0,i,1+i%3) for i in range(1,m+1)]
        for tag,e in [('chain',path),('ring',ring),('mesh',mesh),('star',star)]:
            r.append(metrics(m,e,tag))
    save('network-weighted',r)


def star_test():
    r=[]
    for m in [2,3,4,6,12,32]:
        for c,d in [(2,2),(2,5),(5,2),(1,40)]:
            # hidden last node with zero charge
            C=grounded(m+1,[(0,m+1,d)]+[(i,m+1,c) for i in range(1,m+1)])
            U=C[:-1,:-1]-np.outer(C[-1,:-1],C[:-1,-1])/C[-1,-1]
            G=np.linalg.inv(U)
            direct=np.linalg.inv(C)[:-1,:-1]
            expected=np.eye(m)/c+np.ones((m,m))/d
            err=max(np.max(abs(G-expected)),np.max(abs(G-direct)))
            assert err<1e-9
            eta=G[0,1]/G[0,0]
            r.append(dict(terminals=m,branch=c,ground=d,eta=eta,step=G[0,0],
                     gap=2*min(eta,1-eta),reduced_error=err))
    save('network-star',r)


def inverse(M):
    # Exact rational Gauss-Jordan check of the competing three-site energies.
    n=len(M)
    A=[list(map(F,row))+[F(i==j) for j in range(n)] for i,row in enumerate(M)]
    for i in range(n):
        A[i]=[x/A[i][i] for x in A[i]]
        for j in range(n):
            if i!=j:
                f=A[j][i]
                A[j]=[x-f*y for x,y in zip(A[j],A[i])]
    return [v[n:] for v in A]


def controls():
    rows=[]
    b=F(2,3)
    for a in [F(1,3),F(4,9),F(1,2),F(2,3)]:
        G=[[1,a,b],[a,1,b],[b,b,1]]
        C=inverse(G)
        assert inverse(C)==G
        rows.append(dict(G12=a,G13=b,G23=b,mutual12=-C[0][1],mutual13=-C[0][2],
                  ground1=sum(C[0]),ground3=sum(C[2]),triple_gap=2+2*a-4*b,
                  passive=int(all(sum(v)>=0 for v in C) and all(C[i][j]<=0 for i,j in combinations(range(3),2)))))
    save('network-control',rows)
    noise=.1
    eps=.005
    minimum=(2/3-eps)**2/(1+eps)
    margin=(minimum-1/3)/2-eps
    size=ceil(2*noise**2*log(200)/margin**2)
    save('network-test',[dict(abstract=1/3,lowest=minimum,threshold=(minimum+1/3)/2,
                         systematic=eps,subgaussian_scale=noise,measurements_per_setting=size,
                         combined_risk=2*exp(-size*margin**2/(2*noise**2)))])


if __name__=='__main__':
    exhaustive()
    star_test()
    controls()
