"""Optional independent numerical ranges. No optimizer is used to prove the bounds."""
import argparse
import numpy as np
import cvxpy as cp
from scipy.linalg import null_space
from robust import S,state,FLAGS
from boundary import R,balanced,PAIRS,boundary,marginal


def interval(rho,label,solver):
    # It suffices to take the real part for these real targets and observables.
    # Impose zero probabilities as support restrictions to avoid an ill-conditioned SDP.
    ref=boundary(rho)
    n=np.arange(27)
    count=FLAGS @ [4,2,1]
    pair=lambda i,j:(n//(3**(2-i))%3)*3+(n//(3**(2-j))%3)
    arrays=[]
    for i,j in PAIRS:
        left=pair(i,j)
        other=n//3**(i+j-1)%3
        def lift(mat):
            return mat[left[:,None],left[None,:]]*np.equal.outer(other,other)
        u=np.eye(9)[[3,6]].T
        v=np.eye(9)[[1,2]].T
        antisym=(np.eye(9)[5]-np.eye(9)[7])/np.sqrt(2.)
        tr=lift((u@v.T+v@u.T)/2)
        mask=lift(np.outer(antisym,antisym))
        arrays.append((tr,mask))
        if i==0 and j==1:
            r=1. if label=="balanced" else R
            e=lift((u-r*v)@(u-r*v).T)
            assert abs(np.trace(e@rho))<1.e-9
    for kind in ("fringes","plus_swap12","all_pairs"):
        forbidden=e+(arrays[0][1] if kind=="plus_swap12" else 0.)
        if kind=="all_pairs":
            for i,j in PAIRS:
                mat=marginal(rho,3,(i,j)).real
                kernel=null_space(mat,rcond=1.e-10)
                mat=kernel@kernel.T
                ij=pair(i,j)
                spectator=n//3**(i+j-1)%3
                forbidden+=mat[ij[:,None],ij[None,:]]*np.equal.outer(spectator,spectator)
        b=null_space(forbidden,rcond=1.e-10)
        x=cp.Variable((b.shape[1],)*2,symmetric=True)
        a=b@x@b.T
        c=[x>>0,cp.trace(x)==1]
        if kind=="fringes":
            for h in range(8):
                c+=[cp.sum(cp.diag(a)[count==h])==rho.diagonal().real[count==h].sum()]
        for l,(i,j) in enumerate(PAIRS):
            c+=[cp.trace(a@arrays[l][0])==ref[l,2]]
            if kind=="all_pairs":
                other=next(k for k in range(3) if k not in (i,j))
                c+=[cp.partial_trace(a,[3]*3,axis=other)==marginal(rho,3,(i,j)).real]
            elif kind!="fringes":
                for v in range(4):
                    mask=2*FLAGS[:,i]+FLAGS[:,j]==v
                    c+=[cp.sum(cp.diag(a)[mask])==rho.diagonal().real[mask].sum()]
        # Orthogonalize the real equalities on the exposed face. This removes
        # repeats across the three marginal constraints without changing the SDP.
        rows=[np.eye(b.shape[1]).ravel()]
        values=[1.]
        for cond in c[2:]:
            expr=cond.expr
            x.value=np.zeros(x.shape)
            v0=np.asarray(expr.value).flatten()
            values.extend(-v0)
            rows.extend(expr.grad[x].toarray().T.reshape(-1,*x.shape).transpose(0,2,1).reshape(-1,x.size))
        M=np.array(rows).reshape(-1,*x.shape)
        M=((M+M.transpose(0,2,1))/2).reshape(-1,x.size)
        u,s,v=np.linalg.svd(M,full_matrices=False)
        rank=sum(s>1.e-9)
        h=u[:,:rank].T @ np.array(values)/s[:rank]
        assert np.max(abs(u[:,:rank] @ (s[:rank]*h)-values))<1.e-8
        c=[x>>0,v[:rank] @ cp.vec(x,order="C")==h]
        bounds=[]
        for sign in [1,-1]:
            obj=cp.Problem(cp.Minimize(sign*cp.trace(a@S)),c)
            val=obj.solve(solver=solver,**({"eps":1.e-10} if solver=="SCS" else {}))
            bounds.append((obj.status,sign*val))
        print(label,kind,bounds,flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--solver",default="CLARABEL")
    args=parser.parse_args()
    interval(state()[0],"primary",args.solver)
    interval(balanced(1.),"balanced",args.solver)
