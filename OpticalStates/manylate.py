"""Movement behind a word of probes. Probability flows, no sampling."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from common import save


def bit(a=.2,b=.8):
    return np.array([[1-a,a],[1-b,b]])


def flow(p,meters,count):
    # LP on amounts and one-step transitions. Only adjacent tables fixed.
    grid=np.unique(np.r_[np.linspace(0,1,count),p])
    m=len(grid)
    law=[(1-grid[:,None])*u[0]+grid[:,None]*u[1] for u in meters]
    obj=[]
    idx=[]
    for u in meters[:-1]:
        cost=np.broadcast_to(abs(grid[:,None]-grid[None,:]),(u.shape[1],m,m))
        idx.append(len(obj)+np.arange(cost.size).reshape(cost.shape))
        obj.extend(cost.ravel())
    I,J,V,rhs=[],[],[],[]

    def eq(b,*pairs):
        for ids,v in pairs:
            I.extend([len(rhs)]*ids.size)
            J.extend(ids.ravel())
            V.extend(np.broadcast_to(v,ids.shape).ravel())
        rhs.append(b)

    for t,out in enumerate(idx):
        want=meters[t].T@np.diag([1-p,p])@meters[t+1]
        for i in range(out.shape[0]):
            for j,z in enumerate(grid):
                if t:
                    eq(0,(out[i,j],1.),(idx[t-1][:,:,j],-law[t][j,i]))
                else:
                    eq(law[t][j,i]*(z==p),(out[i,j],1.))
            for k in range(want.shape[1]):
                eq(want[i,k],(out[i],law[t+1][:,k]))
    mat=coo_matrix((V,(I,J)),shape=(len(rhs),len(obj))).tocsr()
    result=linprog(obj,A_eq=mat,b_eq=rhs,method="highs",
                   options={"primal_feasibility_tolerance":1.e-10,
                            "dual_feasibility_tolerance":1.e-10})
    assert result.success
    return result.fun


def words(p,meters):
    # Each row is a distinct prefix. Columns label hidden states.
    target=np.array([[1-p,p]])
    actual=np.array([[0.,1.,0.]])
    cost=bayes=0.
    err=0.
    for t,(a,b) in enumerate(meters):
        r=(1-p)*a+p*b
        joint=actual[:,None,:]*np.array([a,r,b]).T
        x=target[:,1]/target.sum(axis=1)
        nextmass=target[:,None,:]*np.array([a,b]).T
        err=max(err,abs(joint.sum(axis=2)-nextmass.sum(axis=2)).sum()/2)
        if t==len(meters)-1:
            break
        bayes+=abs(nextmass[:,:,1]-x[:,None]*nextmass.sum(axis=2)).sum()
        target=nextmass.reshape(-1,2)
        w=actual[:,1,None]
        low=w*(1-p)*np.maximum(a-b,0.)
        high=w*p*np.maximum(b-a,0.)
        cost+=(p*low+(1-p)*high).sum()
        joint[:,:,0]+=low
        joint[:,:,2]+=high
        joint[:,:,1]-=low+high
        assert joint.min()>-1.e-13
        actual=joint.reshape(-1,3)
    return cost,bayes,err


tri=np.array([[.6,.1,.3],[.1,.56,.34]])
cases=[("half",.5,[bit()]*14),("offset",.37,[bit(.08,.6)]*8),
       ("vary",.14,[bit(.02,.77),bit(.17,.21),bit(.75,.08),bit(.36,.73)]*2),
       ("three",.7,[tri]*7),("full",.31,[bit(0,1),bit(),tri]),
       ("zero",0.,[bit()]*4),("tiny",.001,[bit()]*5)]
rows=[]
for name,p,seq in cases:
    overlap=1.
    for n,u in enumerate(seq[:-1],1):
        overlap*=np.minimum(*u).sum()
        sub=seq[:n+1]
        cost,bayes,err=words(p,sub)
        exact=2*p*(1-p)*(1-overlap)
        coarse,fine=[flow(p,sub,count) for count in (4,10)]
        assert max(abs(coarse-exact),abs(fine-exact),abs(cost-exact),err,exact-bayes)<1.e-8
        rows.append(dict(case=name,p=p,reports=n+1,unresolved=overlap,minimum=exact,
                         jumping=cost,posterior=bayes,lp4=coarse,lp10=fine,word_tv=err))
save("manylate-data",rows)
# A blind last meter does not force any movement for two reports.
assert flow(.5,[bit(),bit(.7,.7)],10)<1.e-10
print(len(rows),max(abs(r["lp10"]-r["minimum"]) for r in rows),
      max(r["word_tv"] for r in rows),rows[1],rows[12])
