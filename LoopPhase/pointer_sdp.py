"""Optional 29V verification. Optimize independent Gram blocks in the arrival basis."""
import csv
import cvxpy as cp
import numpy as np
from scipy.linalg import helmert
from common import ROOT
from pointer import fill,correct
from when import walk,kernel


def trial(n,R,B):
    if B==0:
        # Each success Gram kills the uniform vector by positivity.
        H=helmert(n)
        blocks=[H.T@cp.Variable((n-1,n-1),PSD=True)@H for j in range(n)]
    else:
        blocks=[cp.Variable((n,n),PSD=True) for j in range(n)]
    T=sum(blocks)
    constraints=[kernel(n,4)-T >> 0,cp.trace(T)==n*R]
    if B:
        constraints.append(cp.sum(T)<=n*n*B)
    goal=sum(X[j,j] for j,X in enumerate(blocks))/n
    prob=cp.Problem(cp.Maximize(goal),constraints)
    prob.solve(solver="SCS",eps=2.e-9,max_iters=250000)
    assert prob.status=="optimal",prob.status
    correct_prediction=correct(fill(walk(n,4),R,B))
    checks=[abs(np.trace(T.value)/n-R),max(0,T.value.sum()/n**2-B),
            -np.linalg.eigvalsh(kernel(n,4)-T.value).min(),
            *[-np.linalg.eigvalsh(X.value).min() for X in blocks]]
    err=abs(prob.value-correct_prediction)
    assert max(err,*checks)<1.e-5
    return (n,R,B,prob.value,correct_prediction,err,max(checks),prob.solver_stats.num_iters)


if __name__=="__main__":
    rows=[]
    for n in (2,3,4,5):
        p=walk(n,4)
        for R in (.4, min(.87,1-p[0]-.001)):
            for f in (0.,.4,1.):
                rows.append(trial(n,R,f*R/n))
    with (ROOT/"pointer-sdp.tsv").open("w",newline="") as f:
        out=csv.writer(f,delimiter="\t",lineterminator="\n")
        out.writerow(("n","report","cap","sdp","formula","gap","violation","iters"))
        out.writerows([[format(x,".12g") for x in row] for row in rows])
