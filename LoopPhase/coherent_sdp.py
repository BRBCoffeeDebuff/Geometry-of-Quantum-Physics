"""Optional independent measurement optimization for 29C. No theoretical endpoints imposed."""
import argparse
from pathlib import Path
import csv
import cvxpy as cp
import numpy as np

ROOT=Path(__file__).resolve().parent


def solve(solver):
    rows=[]
    for d in (2,3,4,7):
        rho=np.ones((d,d))/d
        for extra in (0,1):
            effects=[cp.Variable((d,d),symmetric=True) for i in range(d+extra)]
            success=sum(effects[i][i,i] for i in range(d))/d
            coherence=sum((effects[i]@rho)[i,i] for i in range(d))
            s=cp.Parameter()
            constraints=[sum(effects)==np.eye(d),success==s]+[m>>0 for m in effects]
            questions=[cp.Problem(obj(coherence),constraints) for obj in (cp.Minimize,cp.Maximize)]
            for D in (.01,.10,.40,.75,.9,.94,.99):
                s.value=1-D
                row=dict(d=d,outside=extra,D=D)
                for key,problem in zip(("C_min","C_max"),questions):
                    config=dict(eps=2.e-9,max_iters=50000) if solver=="SCS" else dict(
                        tol_gap_abs=1.e-10,tol_gap_rel=1.e-10,tol_feas=1.e-10)
                    row[key]=problem.solve(solver=solver,**config)
                    assert problem.status=="optimal"
                    assert min(np.linalg.eigvalsh(m.value)[0] for m in effects)>-1.e-6
                rows.append(row)
    # Compare only after finishing the independent optimizations.
    reference=list(csv.DictReader((ROOT/"coherent-range.csv").open()))
    gaps=[]
    for row in rows:
        r=next(i for i in reference if float(i["D"])==row["D"] and int(i["d"])==row["d"]
               and int(i["outside"])==row["outside"])
        gaps.extend([abs(float(r[k])-row[k]) for k in ("C_min","C_max")])
    print(solver,len(gaps),"endpoints. Worst discrepancy",max(gaps))
    assert max(gaps)<1.e-6


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--solver",choices=["CLARABEL","SCS"],default="CLARABEL")
    solve(parser.parse_args().solver)
