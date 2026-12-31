"""49W. Retain the sign on both the strong and weak outcomes."""
from itertools import product
from math import sqrt,pi,cos
import numpy as np
from scipy.optimize import linprog
from common import save
from sixrays import vectors,effective
from unanimous import H,L,HIGH,LOW,SGN,STRONG,C

A=H*HIGH
B=L*LOW
D=(2*H-1)*C


def critical(b=B):
    return (A*D+sqrt(L*L*(A*A+b*b)-D*D*b*b))/(A*A+b*b)


def scores(v):
    return np.array([A*v-D,B*v])


def joint(v):
    s,t=scores(critical())/L
    p=np.zeros((4,4,3))
    for i,j in product(range(4),repeat=2):
        f,g=i//2,j//2
        r,x,y=[[(2*H-1,C,C),(L,s,t)],[(L,t,s),(0,0,0)]][f][g]
        p[i,j]=r*np.array([1.,(-1)**i*x,(-1)**j*y])/4
    p[:,:,1:]*=v/critical()
    return p


def lp(m,b=B):
    # No symmetry or coupling assumption on the LP variables.
    a=np.arange(m)*2*pi/m
    keys=np.array(list(product(range(4),range(4),range(m))))
    grid=np.column_stack([np.ones(m),vectors(a)])
    def marginal(i):
        return ((keys[:,i,None]==np.arange(4))[:,:,None]*grid[keys[:,2],None,:]).reshape(len(keys),-1).T
    def target(v):
        p=np.array([[H,A*v,0],[H,-A*v,0],[L,b*v,0],[L,-b*v,0]])/2
        return np.stack([p,p[:,[0,2,1]]]).ravel()
    b0=target(0)
    M=np.column_stack([np.vstack([marginal(0),marginal(1)]),b0-target(1)])
    ans=linprog(np.r_[np.zeros(len(keys)),-1],A_eq=M,b_eq=b0,method="highs",
        options={"primal_feasibility_tolerance":1.e-10,"dual_feasibility_tolerance":1.e-10})
    assert ans.success
    v=-ans.fun
    return v,v/cos(pi/m)


def main():
    root=critical()
    print(root,critical(0),scores(root)/L)
    data=[]
    for v in [0,.37,.88,.903,root,(root+critical(0))/2,critical(0),1.]:
        p=joint(v)
        low=np.min(p[:,:,0]-np.linalg.norm(p[:,:,1:],axis=2))
        err=0.
        for j in [0,1]:
            e=effective([j*pi/2]*3)
            e[:,1:]*=v
            m=p.sum(axis=1-j)
            pred=m[2*(~STRONG).astype(int)+(SGN<0)]/np.where(STRONG,1.,3.)[:,None]
            err=max(err,np.max(abs(pred-e[:,:3])),np.max(abs(e[:,3])))
        assert err<1.e-10
        if v<=root:assert low>=-1.e-10
        else:assert low<0
        # The supporting direction is fixed at the analytic boundary.
        n=scores(root)/L
        gap=n@scores(v)-L
        data.append(dict(visibility=v,coarse=A*v-D-L,gap=gap,minimum=low,marginal=err))
    save("splitvote-data",data)
    rows=[]
    for m in [8,16,32,64,128,256,512,1024]:
        lo,hi=lp(m)
        assert lo<=root+1.e-10 and hi>=root-1.e-10
        rows.append(dict(sides=m,inner=lo,outer=hi,threshold=root,coarse=critical(0)))
    assert rows[-1]["outer"]<critical(0)
    assert abs(lp(8,0)[0]-critical(0))<1.e-10
    save("splitvote-polygon",rows)


if __name__=="__main__":
    main()
