"""49U. Effective input effects, a compatibility certificate and a finite design."""
from math import pi,sqrt,ceil,log
from itertools import product
import numpy as np
from scipy.optimize import linprog
from phaseprice import maps,I,X,Y,Z,m,kron,pure,out
from twodials import S,quantum
from common import save

HEX=np.arange(6)*pi/3
PHI=np.array([-pi/3,0,pi/3])
SHIFT=pi/6
C=np.cos(pi/12)
PRICE=2*C-1


def effective(angles,channel=None):
    ops=maps()["pair"] if channel is None else channel
    rows=[]
    for s in S:
        measurement=kron(*[(I+b*m(t))/2 for b,t in zip(s,angles)])
        E=sum(v.conj().T@measurement@v for v in ops)
        rows.append([np.trace(M@E).real/2 for M in (I,X,Y,Z)])
    return np.array(rows)


def labels():
    u=S@np.exp(1j*PHI)
    return np.array([round(np.angle(z)*3/pi)%6 if abs(z)>1 else 6 for z in u])


def vectors(angles):
    a=np.asarray(angles)
    return np.stack([np.cos(a),np.sin(a)],axis=-1)


def targets(r,v,shift):
    return np.vstack([np.column_stack([np.full(6,r/6),r*v/6*vectors(HEX+shift)]),[1-r,0,0]])


def direct_parent(r,delta):
    # Effects encoded as (identity, x, y) coefficients.
    t=max(0,2*r-1)
    P=np.zeros((7,7,3))
    def add(i,j,h,w):
        P[i,j]+=w*np.r_[1.,vectors(h)]
    for i,a in enumerate(HEX):
        add(i,6,a,(r-t)/6)
        add(6,i,a+delta,(r-t)/6)
        for k in [0,-1]:
            add(i,(i+k)%6,a+(delta+k*pi/3)/2,t/12)
    P[-1,-1,0]=1-2*r+t
    return P


def lp_parent(r,delta):
    # Independent finite candidate set. Search over every response at 24 angles.
    angles=np.arange(24)*pi/12
    grid=np.column_stack([np.ones(24),vectors(angles)])
    keys=np.array(list(product(range(7),range(7),range(24))))
    def marginal(i):
        return ((keys[:,i,None]==np.arange(7))[:,:,None]*grid[keys[:,2],None,:]).reshape(len(keys),-1).T
    def target(v):
        return np.stack([targets(r,v,d) for d in [0,delta]]).ravel()
    b=target(0)
    A=np.column_stack([np.vstack([marginal(0),marginal(1)]),b-target(1)])
    ans=linprog(np.r_[np.zeros(len(keys)),-1],A_eq=A,b_eq=b,method="highs")
    assert ans.success
    return -ans.fun


def score_bound(r):
    return r-max(0,2*r-1)*(1-C)


def main():
    lab=labels()
    assert sorted(lab)==[0,1,2,3,4,5,6,6]
    cases=[];rows=[]
    rng=np.random.default_rng(4921)
    for alpha in [0,SHIFT,*rng.uniform(-pi,pi,12)]:
        E=effective(PHI+alpha)
        expected=targets(15/16,1,alpha)[lab]
        expected[lab==6]/=2
        error=np.max(abs(E-np.column_stack([expected,np.zeros(8)])))
        assert error<1.e-10
        if alpha in [0,SHIFT]:
            for s,k,e in zip(S,lab,E):
                rows.append(dict(setting=alpha,signs="".join("+" if h==1 else "-" for h in s),
                                 label=k,scalar=e[0],x=e[1],y=e[2],z=e[3]))
        for t in [*HEX+alpha,*rng.uniform(-pi,pi,12),None]:
            state=out(maps()["pair"],t) if t is not None else sum(a@a.conj().T/2 for a in maps()["pair"])
            actual=quantum(state,PHI+alpha)
            u=np.zeros(2) if t is None else vectors(t)
            pred=expected@np.r_[1.,u]
            wrong=expected@np.r_[1.,-u]
            cases.append(dict(alpha=alpha,input="mixed" if t is None else t,
                              err=max(abs(pred-actual)),effect=error,wrong=max(abs(wrong-actual))))
    assert max(p["err"] for p in cases)<1.e-10 and max(p["wrong"] for p in cases)>.31
    save("sixrays-effects",rows)
    save("sixrays-inputs",cases)
    budget=[]
    for r in [.11,.25,.5,.55,.625,.75,.82,.9,15/16,1.]:
        P=direct_parent(r,SHIFT)
        v=score_bound(r)/r
        low=np.min(P[:,:,0]-np.linalg.norm(P[:,:,1:],axis=2))
        err=max(np.max(abs(P.sum(axis=1-j)-targets(r,v,d))) for j,d in enumerate([0,SHIFT]))
        calc=lp_parent(r,SHIFT)
        same=lp_parent(r,0.)
        assert max(err,-low,abs(calc-v),abs(same-1))<1.e-10
        budget.append(dict(informative=r,critical=v,lp=calc,repeated=same,minimum=low,error=err))
    save("sixrays-bound",budget)
    rows=[]
    for efficiency in [1.,.99,.98,.95,.9,.83,.8]:
        r=15/16*efficiency**3
        for contrast in [1.,.995,.98,.96]:
            mean=r*(contrast-PRICE)
            gap=mean-(1-C)
            margin=gap-.01
            count=ceil(8*(sqrt(log(100))+sqrt(log(10)))**2/margin**2) if margin>0 else ""
            rows.append(dict(efficiency=efficiency,contrast=contrast,informative=r,mean=mean,ceiling=1-C,
                             gap=gap,trials=count))
    save("sixrays-design",rows)
    print(lab,rows[0],rows[9])


if __name__=="__main__":
    main()
