"""50C. A fixed three-outcome input measurement with delayed postprocessing."""
import numpy as np
from itertools import product
from math import pi,sqrt
from scipy.optimize import linprog
from sixrays import effective,vectors,PHI
from allcuts import analytic,trivial
from common import save

U=vectors(np.arange(3)*2*pi/3)
TRINE=np.column_stack([np.ones(3),U])/3
F=1/16


def capacity(E):
    a=E[:,0]
    b=np.linalg.norm(E[:,1:3],axis=1)
    return np.minimum(a,2*(a-b))


def protocol(E):
    # Pair opposite sign records in reverse order. Each earlier trine answer
    # is postprocessed into one of the eight late outcomes.
    a=E[:,0]
    b=E[:,1:3]
    h=capacity(E)
    assert min(h)>-1.e-12 and sum(h)>=F-1.e-12
    h=np.maximum(0,(h+h[::-1])/2)
    amp=np.linalg.norm(b,axis=1)
    direction=b/np.maximum(1.e-16,amp[:,None])
    contrast=np.minimum(.5,amp/a)
    P=(h[:,None]/sum(h))*(1+2*contrast[:,None]*(direction@U.T))
    assert abs(P.sum(0)-1).max()<1.e-10 and np.min(P)>-1.e-10
    early=P@TRINE
    late=(E[:,:3]-F*early)/(1-F)
    assert max(abs(late.sum(0)-[1.,0.,0.]))<1.e-10
    low=min(late[:,0]-np.linalg.norm(late[:,1:],axis=1))
    assert low>-1.e-10
    return P,late,low


def algebra(angle,E):
    z=np.exp(1j*angle)
    x,y,w=(np.roll(z,-1)*np.roll(z,1).conj()).real
    p=x*y*w
    t=(x*y)**2+(x*w)**2+(y*w)**2
    K=9+4*p+4*p*p-4*t
    d=E[:,0]**2-np.sum(E[:,1:3]**2,axis=1)
    lhs=sum(d/(2*E[:,0]))
    rhs=(1+(6+146*p-176*p*p+80*t)/(8*K))/32
    assert abs(lhs-rhs)<1.e-10 and lhs>=1/32-1.e-10
    return lhs


def search(E,n):
    # Independently optimize arbitrary trine decoders. Require positivity
    # on an outer regular polygon of test vectors to get an inner certificate.
    v=np.column_stack([np.ones(n),vectors(np.arange(n)*2*pi/n)/np.cos(pi/n)])
    A=np.column_stack([np.kron(np.eye(8),v@TRINE.T),np.zeros(8*n)])
    b=(E[:,:3]@v.T).ravel()
    eq=np.column_stack([np.tile(np.eye(3),(1,8)),-np.ones(3)])
    ans=linprog(np.r_[np.zeros(24),-1],A_ub=A,b_ub=b,A_eq=eq,b_eq=np.zeros(3),
                options={"primal_feasibility_tolerance":1.e-10,"dual_feasibility_tolerance":1.e-10})
    return -ans.fun if ans.success else None


def main():
    rows=[]
    rng=np.random.default_rng(5003)
    cases=[*product([0,pi/3,-pi/3,pi/2,pi],repeat=3),*rng.uniform(-pi,pi,(384,3))]
    cases.extend(PHI+d for d in [0.,.1,.371,pi/2])
    for phase in cases:
        t=np.array(phase)
        E=analytic(t)
        lhs=algebra(t,E)
        P,late,low=protocol(E)
        full=F*(P@TRINE)+(1-F)*late
        err=abs(np.column_stack([full,np.zeros(8)])-effective(t)).max()
        assert err<1.e-10
        rows.append(dict(a=t[0],b=t[1],c=t[2],intrinsic=trivial(E),lower=lhs,
                         capacity=sum(capacity(E)),minimum=low,error=err))
    save("trinecut-data",rows)
    tests=[]
    for j,t in enumerate([[0.,0.,0.],[0.,0.,pi/2],[.7,.7,.7+pi/2],
                          [0.,.22,1.4],[.38,.89,1.55],[.35,.8,2.4]]):
        E=effective(t)
        for n in [32,64,128]:
            ans=search(E,n)
            assert ans is not None and ans>F
            tests.append(dict(case=j,sides=n,optimized=ans,required=F,blind=trivial(E)))
    assert min(x["blind"] for x in tests)<F
    save("trinecut-lp",tests)
    print(len(rows),min(x["capacity"] for x in rows),max(x["error"] for x in rows))


if __name__=="__main__":
    main()
