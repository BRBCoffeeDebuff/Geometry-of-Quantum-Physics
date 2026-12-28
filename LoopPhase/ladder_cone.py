"""29Y optional global optimization. All energy bins are variables. No parity restriction."""
import csv
import warnings
import cvxpy as cp
import numpy as np
from common import ROOT


def solve(N,f):
    n=N+1
    A,B,C,D=cp.Variable((4,n),nonneg=True)
    x=cp.Variable(n)
    y=cp.Variable(n)
    low=A+cp.hstack([0,B[:-1]])
    high=D+cp.hstack([C[1:],0])
    constraints=[B[-1]==0,C[0]==0,cp.sum(low)==1,low==high,cp.sum(B+C)==2*f,
                 cp.SOC(A+D,cp.vstack([A-D,2*x]),axis=0),
                 cp.SOC(B+C,cp.vstack([B-C,2*y]),axis=0),
                 y[0]==0,y[-1]==0]
    # Expose the zero faces at the endpoints, avoiding square-root
    # amplification of solver residuals. These follow from the constraints.
    if f==1.:
        constraints.extend([x==0,A==0,D==0])
    if f==0.:
        constraints.extend([y==0,B==0,C==0])
    if N==1 and f==.5:
        constraints.append(x==0)
    prob=cp.Problem(cp.Minimize(.5*(1-cp.sum(x+y))),constraints)
    with warnings.catch_warnings(record=True) as alerts:
        prob.solve(solver="CLARABEL",tol_gap_abs=1.e-10,tol_gap_rel=1.e-10,
                   tol_feas=1.e-10,max_iter=600)
    assert prob.status in ("optimal","optimal_inaccurate")
    violation=max(np.max(c.violation()) for c in constraints)
    return prob.value,prob.status,prob.solver_stats.num_iters,len(alerts),violation


if __name__=="__main__":
    out=[]
    # Only N and f enter the optimization. Read the prediction after solving.
    with (ROOT/"ladder-data.csv").open() as fp:
        for r in csv.DictReader(fp):
            n,f=int(r["N"]),float(r["f"])
            opt,status,iters,alerts,v=solve(n,f)
            predicted=float(r["error"])
            out.append([n,f,opt,predicted,abs(opt-predicted),status,iters,alerts,v])
    with (ROOT/"ladder-cone.tsv").open("w",newline="") as fp:
        w=csv.writer(fp,delimiter="\t",lineterminator="\n")
        w.writerow(["N","f","cone","formula","gap","status","iterations","warnings","violation"])
        w.writerows([[format(x,".13g") if isinstance(x,float) else x for x in row] for row in out])
    print(len(out),"comparisons, largest gap",max(row[4] for row in out),
          "warnings",sum(row[7] for row in out),"max residual",max(row[8] for row in out))
    assert max(max(row[4],row[8]) for row in out)<1.e-6
