"""Optional 30F witness generation. The rigorous checker never calls this optimizer."""
from pathlib import Path
from math import pi
import warnings
import csv
import numpy as np
import cvxpy as cp

ROOT=Path(__file__).resolve().parent
S=10**12


def optimize(n):
    # n intervals, n+1 levels. Prefix and suffix variables avoid a dense conic solve.
    W=.75
    t=2*pi*np.linspace(0,W,n+1)
    V=np.array([np.cos(t),np.sin(t)]).T
    p=cp.Variable(n+1,nonneg=True)
    r=cp.Variable((n+1,2))
    u=cp.Variable(2*n+1)
    z=cp.multiply(cp.reshape(p,(n+1,1),order="C"),V)
    C=cp.vstack([r,cp.vstack([r[-1]])-r[:-1]])
    cone=cp.SOC(u,C,axis=1)
    widths=np.r_[np.full(n,W/n),1-W,np.full(n,W/n)]
    model=cp.Problem(cp.Minimize(widths@u),
                     [cp.sum(p)==1,r[0]==z[0],r[1:]-r[:-1]==z[1:],cone])
    with warnings.catch_warnings(record=True) as msgs:
        obj=model.solve(solver="CLARABEL",tol_gap_abs=1.e-11,tol_gap_rel=1.e-11,tol_feas=1.e-11)
    # Round real probabilities, shorten projections, and export integers.
    v=-cone.dual_value[1]/widths[:,None]
    v/=np.maximum(1.,np.linalg.norm(v,axis=1,keepdims=True))
    d=np.trunc(v*(S-2)).astype(np.int64)
    w=np.rint(S*p.value).astype(np.int64)
    h=0.
    for i in range(n+1):
        h+=w[i]/sum(w)*sum((widths[i:i+n+1,None]*d[i:i+n+1]/S)@V[i])
    g=min(sum((widths[i:i+n+1,None]*d[i:i+n+1]/S)@V[i]) for i in range(n+1))
    assert max(abs(g-obj),abs(h-obj))<1.e-6,(obj,g,h)
    return (w,d,[n+1,1-obj,1-g,model.status,len(msgs)])


if __name__=="__main__":
    results=[]
    for n in (8,16,32,64,128,256):
        w,d,row=optimize(n)
        print(row,flush=True)
        results.append(row)
    for name,header,rows in [
            ("split-cone","levels feasible grid_bound status warnings",results),
            ("split-witness","interval weight dx dy",
             [(i,w[i] if i<=n else "",*d[i]) for i in range(len(d))])]:
        with (ROOT/(name+".tsv")).open("w",newline="") as f:
            out=csv.writer(f,delimiter="\t",lineterminator="\n")
            out.writerow(header.split())
            out.writerows(rows)
