"""Optional verification of 30A. Optimize both positive effects without a filter ansatz."""
import csv
import warnings
from math import pi,cos
import numpy as np
import cvxpy as cp
from common import ROOT


def predicted(w,keys,t):
    pairs=np.array([sorted((w[k] if k<len(w) else 0.,w[k-1] if k>0 else 0.))
                    for k in keys])
    m,M=pairs.T
    if t<=sum(m):
        return t
    both=m>0
    if not both.any():
        return t/2
    low=1.
    high=max(M[both]/m[both])
    for _ in range(80):
        g=(low+high)/2
        if sum(m+np.minimum(M,g*m))<2*t:
            low=g
        else:
            high=g
    return (t+sum(np.sqrt(m*np.minimum(M,high*m))))/2


def solve(N,r,kind,rng):
    u,v=np.array([1.,1.]),np.array([1.,-1.])
    p=cp.Variable(N+1,nonneg=True)
    cons=[cp.sum(p)==1]
    C=B=0
    keys=range(max(0,r),min(N+1,N+r)+1)
    for k in keys:
        D=cp.diag(cp.hstack([p[k] if k<=N else 0.,p[k-1] if k>0 else 0.]))
        X,Y=cp.Variable((2,2),PSD=True),cp.Variable((2,2),PSD=True)
        cons.append(D-X-Y >> 0)
        C+=(u@X@u+v@Y@v)/4
        B+=(v@X@v+u@Y@u)/4
        if kind=="exact":
            cons.extend([X@v==0,Y@u==0])
    n=len(keys)
    t=""
    if kind in ("exact","all"):
        pred=1-1/n if kind=="exact" else cos(pi/(2*n+1))**2
    else:
        w=rng.dirichlet(np.full(N+1,1.6))
        cap=sum((w[k] if k<=N else 0.)+(w[k-1] if k>0 else 0.) for k in keys)/2
        t=cap*kind
        pred=predicted(w,keys,t)
        cons.extend([p==w,C+B==t])
    prob=cp.Problem(cp.Maximize(C),cons)
    with warnings.catch_warnings(record=True) as msgs:
        val=prob.solve(solver="CLARABEL",tol_gap_abs=1.e-10,tol_gap_rel=1.e-10,tol_feas=1.e-10)
    assert abs(val-pred)<1.e-6,(N,r,kind,val,pred)
    return (N,r,kind,t,pred,val,abs(val-pred),prob.status,len(msgs))


if __name__=="__main__":
    rng=np.random.default_rng(3000103)
    rows=[solve(N,r,kind,rng) for N in (1,2,3,5,4,7) for r in range(-N,N+2)
          for kind in ("exact","all",.37,.79,.96)]
    with (ROOT/"deposit-cone.tsv").open("w",newline="") as f:
        out=csv.writer(f,delimiter="\t",lineterminator="\n")
        out.writerow("N r condition acceptance predicted conic abs_error status warnings".split())
        out.writerows(rows)
    print(len(rows),max(x[-3] for x in rows),sum(x[-1] for x in rows))
