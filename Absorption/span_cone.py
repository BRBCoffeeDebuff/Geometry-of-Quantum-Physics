"""Optional 30E check. No symmetry imposed on the initial populations."""
import csv
import warnings
from math import pi,cos
import numpy as np
import cvxpy as cp
from common import ROOT


def optimize(W,n):
    a=np.linspace(0,W,n)
    e=np.unique(np.r_[a,a+1])
    x=(e[1:]+e[:-1])/2
    A=((x[:,None]>a)&(x[:,None]<1+a)).astype(float)
    p=cp.Variable(n,nonneg=True)
    cols=cp.vstack([(A*np.cos(2*pi*a))@p,(A*np.sin(2*pi*a))@p])
    model=cp.Problem(cp.Maximize(1-np.diff(e)@cp.norm(cols,2,axis=0)),[cp.sum(p)==1])
    with warnings.catch_warnings(record=True) as msgs:
        val=model.solve(solver="CLARABEL",tol_gap_abs=1.e-10,tol_gap_rel=1.e-10,tol_feas=1.e-10)
    if W<=.5:
        gap=abs(val-(1-W)*(1-cos(pi*W)))
        assert gap<1.e-6
    else:
        gap=""
    check=1-np.diff(e)@abs((A*np.exp(2j*pi*a))@p.value)
    assert abs(check-val)<1.e-6
    return [W,n,val,gap,p.value[0]+p.value[-1],model.status,len(msgs),
            ",".join(f"{x:.10g}" for x in p.value)]


if __name__=="__main__":
    rows=[optimize(W,n) for W in (.1,.25,.5,.17,.39,.51,.6,.75,1.)
          for n in (3,5,9,17,33,65,129)]
    with (ROOT/"span-cone.tsv").open("w",newline="") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n")
        w.writerow("span sites grid_success theorem_error endpoint_mass status warnings probabilities".split())
        w.writerows(rows)
    print(len(rows),max(r[3] for r in rows if r[3]!=""),sum(r[6] for r in rows))
    for r in rows:
        if r[1]==129:
            print(r[:7])
