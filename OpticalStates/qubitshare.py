"""50A. Cost of a quantum register across one time cut, for two hexagons."""
from math import pi
from itertools import product
import numpy as np
from scipy.optimize import linprog
from common import save
from sixrays import effective,labels,targets,vectors,PHI,SHIFT,C,PRICE,direct_parent,score_bound


def weight(r,v):
    return max(0.,2*r-1-r*(1-v)/(1-C))


def simulate(r,v,q):
    # Recover all effects from an actual mixture of a stored and a measured qubit.
    early=1-q
    Y=np.stack([targets(1.,1.,d) for d in [0,SHIFT]])*q
    if early>1.e-13:
        rate=(r-q)/early
        P=direct_parent(rate,SHIFT)
        need=(r*v-q)/early
        hi=score_bound(rate)
        if hi>1.e-13:P[:,:,1:]*=need/hi
        assert np.min(P[:,:,0]-np.linalg.norm(P[:,:,1:],axis=2))>=-1.e-10
        Y+=early*np.stack([P.sum(axis=1),P.sum(axis=0)])
    return Y


def program(r,v,delta=SHIFT):
    # Linear program using independent positive direction atoms. No coin
    # constraint on the mass split between classical and quantum paths.
    g=np.column_stack([np.ones(24),vectors(np.arange(24)*pi/12)])
    u=np.kron(np.eye(7),g.T)
    j=np.array(list(product(range(7),range(7),range(24))))
    def G(i):
        return ((j[:,i,None]==np.arange(7))[:,:,None]*g[j[:,2],None,:]).reshape(len(j),-1).T
    O=0*u
    A=np.block([[G(0),u,O],[G(1),O,u]])
    b=np.stack([targets(r,v,d) for d in [0,delta]]).ravel()
    result=linprog(np.r_[-np.ones(len(j)),np.zeros(2*u.shape[1])],A_eq=A,b_eq=b,
                   options={"primal_feasibility_tolerance":1.e-10,"dual_feasibility_tolerance":1.e-10})
    assert result.success
    return 1+result.fun


def main():
    rows=[]
    rng=np.random.default_rng(5001)
    pts=list(product([0.,.4,.5,.6,.9,15/16,1.],[0.,.95,.98,.995,1.]))
    for r in [.65,.9,15/16,1.]:
        pts.extend([(r,score_bound(r)/r),(r,(1+score_bound(r)/r)/2)])
    pts.extend(zip(rng.uniform(.45,1,25),rng.uniform(.95,1,25)))
    for r,v in pts:
        q=weight(r,v)
        P=simulate(r,v,q)
        err=np.max(abs(P-np.stack([targets(r,v,d) for d in [0,SHIFT]])))
        wrong=program(r,v,0.)
        lp=program(r,v)
        assert max(err,abs(lp-q),abs(wrong))<1.e-10
        gap=r*(v-PRICE)-(1-C)*(1+.9*q)
        if q>1.e-7:assert gap>0
        rows.append(dict(rate=r,visibility=v,fraction=q,lp=lp,repeated=wrong,error=err,
                         shortage_gap=gap))
    save("qubitshare-data",rows)
    # Independent 8-record Kraus effects with visibility and coarse loss.
    raw=[]
    for v,e in product([0.,.99,1.],[0.,.89,1.]):
        r=15*e**3/16
        Q=simulate(r,v,weight(r,v))
        for i,d in enumerate([0.,SHIFT]):
            E=effective(PHI+d)
            E[:,1:]*=v
            E*=e**3
            p=Q[i][labels()]
            # Split the total scalar record between the actual alternating signs
            # and the independently generated blank.
            p[labels()==6]*=e**3/32/(1-r)
            error=max(abs(p-E[:,:3]).max(),abs(E[:,3]).max(),
                      abs(Q[i,-1,0]-e**3/16-(1-e**3)))
            assert error<1.e-10
            raw.append(dict(visibility=v,efficiency=e,setting=i,weight=weight(r,v),error=error))
    save("qubitshare-kraus",raw)
    print(len(rows),max(abs(f["lp"]-f["fraction"]) for f in rows),max(f["error"] for f in raw))


if __name__=="__main__":
    main()
