"""Deterministic search at fixed target. No synthetic launches or held-out data."""
from itertools import combinations
import numpy as np
from scipy.optimize import linprog
from join import save
from three import excess,design as tentwidth

D=np.array([[1.,0.],[1.,1.],[0.,1.],[-1.,1.]])
D[[1,3]]/=np.sqrt(2)


def vertices(knots):
    values=np.unique(np.r_[-knots,knots])
    rhs=np.stack(np.meshgrid(values,values),axis=0).reshape(2,-1)
    return np.vstack([np.linalg.solve(D[list(idx)],rhs).T
                      for idx in combinations(range(4),2)])


def average_weights(knots,e):
    slopes=np.diff(excess(knots,e))/np.diff(knots)
    return np.diff(np.r_[-1.,slopes,0.])


def design(dx):
    k=np.arange(0.,4.+dx/2,dx)
    v=vertices(k)
    mag=np.abs(v@D.T)
    h=np.zeros((len(v),len(k)))
    for j,unit in enumerate(np.eye(len(k))):
        h[:,j]=np.interp(mag,k,unit).mean(axis=1)
    # All unbounded cells also have vertices.
    matrix=np.unique(np.round(h,12),axis=0)
    w=average_weights(k,.95)
    sol=linprog(np.r_[-w,1.],A_ub=np.c_[matrix,-np.ones(len(matrix))],
                b_ub=np.zeros(len(matrix)),bounds=(0.,1.),method='highs',
                options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9})
    assert sol.success
    return k,sol.x[:-1]


def summarize(k,val,key):
    v=vertices(k)
    cap=np.interp(np.abs(v@D.T),k,val).mean(axis=1).max()
    f=average_weights(k,.95)@val
    return dict(case=key,intervals=len(k)-1,cap=cap,target=f,gap=f-cap,
            slope=np.max(abs(np.diff(val)/np.diff(k))),tail=val[-1])


def run():
    s=tentwidth()
    summary=[summarize(np.array([0.,s,2*s]),np.array([0.,1.,0.]),'tent')]
    knots=[]
    for dx in (1.,.5,.25,.125):
        k,val=design(dx)
        summary.append(summarize(k,val,'linear_program'))
        knots.extend(dict(step=dx,reading=t,value=h) for t,h in zip(k,val))
        print(summary[-1],np.round(val,4))
    print(summary[0])
    save("four-search",summary)
    save("four-knots",knots)


if __name__=='__main__':
    run()
