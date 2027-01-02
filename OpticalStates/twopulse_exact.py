"""53S. Search and verify upper purity certificates with exact rational multipliers."""
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
from common import read,save


def constraints(n,d,strong):
    edges=[(i,j) for i in range(n) for j in range(i+1,min(n,i+d))]
    A=[]
    rhs=[]
    labels=[]
    def add(label,v,b):
        row=[0]*len(edges)
        for i,j,t in v:
            if i==j:
                b-=t
            else:
                row[edges.index((i,j))]+=t
        A.append(row)
        rhs.append(b)
        labels.append(label)
    for i,j in edges:
        add(f"unit_{i}_{j}",[(i,j,1)],1)
    for i,j in edges:
        for u,v in edges:
            if j==u and v-i>=d:
                add(f"orth_{i}_{j}_{v}",[(i,j,1),(j,v,1)],1)
    if strong and n==9 and d in (4,6):
        a=4-d//2
        b=8-a
        for i in range(a):
            j=8-i
            k=i+d
            l=8-k
            assert i<a<4<b<j and k>=4>=l
            assert b-i>=d and j-a>=d
            add(f"ends_{i}_{j}",[(i,a,1),(b,j,1),(a,4,2),(4,b,2),(4,k,2),(l,4,2)],7)
    # Last rows are nonnegativity.
    for i,j in edges:
        add(f"lower_{i}_{j}",[(i,j,-1)],0)
    return edges,A,rhs,labels


def partition(p,d):
    best=[(0,[])]
    for i in range(1,len(p)+1):
        best.append(max((best[j][0]+sum(p[j:i])**2,best[j][1]+[i])
                        for j in range(max(0,i-d),i)))
    return best[-1]


def search(p,d,strong):
    edges,A,b,labels=constraints(len(p),d,strong)
    C=[p[i]*p[j] for i,j in edges]
    if not C:
        return 0.,[],[]
    objective=np.array(C,dtype=float)/sum(p)**2
    result=linprog(-objective,A,b,bounds=(None,None),method="highs-ds",
                   options=dict(dual_feasibility_tolerance=1e-10,primal_feasibility_tolerance=1e-10))
    assert result.success
    active=[i for i,v in enumerate(result.ineqlin.marginals) if v<0.]
    return -result.fun,active,C


def solve(A,C):
    # Solve A.T y = C for the independent rows selected by the numerical search.
    G=[[F(x) for x in row]+[F(c)] for row,c in zip(zip(*A),C)]
    for j in range(len(A)):
        h=next(i for i in range(j,len(G)) if G[i][j])
        G[h],G[j]=G[j],G[h]
        G[j]=[x/G[j][j] for x in G[j]]
        for i in range(len(G)):
            if i!=j and G[i][j]:
                t=G[i][j]
                G[i]=[x-t*z for x,z in zip(G[i],G[j])]
    assert all(row[-1]==0 for row in G[len(A):])
    return [row[-1] for row in G[:len(A)]]


def make(p,d):
    edges,A,b,labels=constraints(len(p),d,True)
    _,active,C=search(p,d,True)
    y=solve([A[i] for i in active],C)
    return [dict(width=d,row=labels[i],num=v.numerator,den=v.denominator)
            for i,v in zip(active,y) if v]


def verify(p,rows,d):
    edges,A,b,labels=constraints(len(p),d,True)
    v=[F(0)]*len(edges)
    value=sum(x*x for x in p)
    for r in rows:
        if int(r["width"])!=d:
            continue
        i=labels.index(r["row"])
        q=F(int(r["num"]),int(r["den"]))
        assert q>=0
        value+=2*q*b[i]
        v=[a+q*t for a,t in zip(v,A[i])]
    assert v==[p[i]*p[j] for i,j in edges]
    assert value==partition(p,d)[0]
    return value


def integers():
    return [[int(r[t]) for t in ("straight","side")] for r in read("gateclock-target")]


def check():
    assert __debug__
    p=[a*a+b*b for a,b in integers()]
    rows=read("twopulse-dual")
    for d in range(1,10):
        print(d,verify(p,rows,d)/sum(p)**2)


if __name__=="__main__":
    check()
