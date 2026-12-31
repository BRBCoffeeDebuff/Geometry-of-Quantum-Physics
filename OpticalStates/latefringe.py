"""Fringe and three binary reports. Direct words plus a relaxed moment LP."""
import numpy as np
from scipy.optimize import linprog
from common import save


def yes(z,c):
    return (1-c)/2+c*z


def labels(z,c):
    a=yes(z,c)
    return np.array([1-a,a])


def model(c,k):
    y=np.zeros((2,2,2))
    movement=fringe=0.
    for i in range(2):
        for z,w in ((.5,.5*(1-c/k)),(.5+(i-.5)*k,.5*c/k)):
            plus=abs(np.sqrt(z)+np.sqrt(1-z))**2/2
            minus=abs(np.sqrt(z)-np.sqrt(1-z))**2/2
            fringe+=w*(plus-minus)
            movement+=w*abs(z-.5)
            for j,v in enumerate(labels(z,c)):
                z2=z*labels(1,c)[j]/v
                y[i,j]=w*v*labels(z2,c)+y[i,j]
                movement+=w*v*abs(z2-z)
    return y,movement,fringe


def quantum(c):
    v=np.sqrt([.5,.5])
    R=np.sqrt(np.array([labels(0,c),labels(1,c)]).T)
    q=np.array([[[np.linalg.norm(A*B*C*v)**2 for C in R] for B in R] for A in R])
    M=np.array([[1,1],[1,-1]])/np.sqrt(2)
    out=sum(abs(M@(A*v))**2 for A in R)
    return q,out[0]-out[1]


def relax(c,V,k,count,add):
    # U and sign are unrestricted. Match conditional means after first probe.
    # The last transition has only its first-moment constraints by (i,j).
    states=np.linspace(0,1,count)
    if add:
        states=np.unique(np.r_[states,.5-k/2,.5+k/2])
    m=len(states)
    a=np.tile(states,2)
    first=np.repeat([0,1],m)
    n=len(a)
    I=np.eye(4)
    Q,_=quantum(c)
    eq=[]
    rhs=[]
    upper=[np.r_[-2*np.sqrt(a*(1-a)),np.zeros(4)]]
    limits=[-V]
    for i in range(2):
        select=(first==i)
        eq.append(np.r_[select,np.zeros(4)])
        rhs.append(.5)
        eq.append(np.r_[a*select,np.zeros(4)])
        rhs.append(.5*labels(1,c)[i])
        for j in range(2):
            pre=select*labels(a,c)[j]*a
            post=(Q[i,j,1]-yes(0,c)*Q[i,j].sum())/c
            for d in [-1,1]:
                upper.append(np.r_[d*pre,-I[2*i+j]])
                limits.append(d*post)
    sol=linprog(np.r_[abs(a-.5),np.ones(4)],A_ub=upper,b_ub=limits,A_eq=eq,b_eq=rhs,
                method="highs",options={"primal_feasibility_tolerance":1.e-10,
                                         "dual_feasibility_tolerance":1.e-10})
    if sol.status==2 and not add:
        cap=np.interp((1+c)/2,states,2*np.sqrt(states*(1-states)))
        assert cap<V-1.e-9
        return "infeasible"
    assert sol.success
    return sol.fun


rows=[]
for c in [.1,.26,.6,.83,.96]:
    Q,ideal=quantum(c)
    for k in np.linspace(1,c,31):
        Y,A,V=model(c,k)
        h=min(1.,(1-V)/c)
        theory=c*(1-c*h/(1+h*h))
        coarse=relax(c,V,k,31,False)
        fine=relax(c,V,k,301,False)
        exact=relax(c,V,k,41,True)
        e=abs(Y-Q).sum()/2
        assert max(e,abs(exact-theory),abs(A-theory),V-ideal)<1.e-8
        if coarse!="infeasible":
            assert theory-1.e-8<=fine<=coarse+1.e-8
        rows.append(dict(strength=c,k=k,fringe=V,ideal=ideal,moved=A,bound=theory,
                         relaxed=exact,grid31=coarse,grid301=fine,word_tv=e))
    assert abs(V-ideal)<1.e-10
save("latefringe-data",rows)
# Broken fork. Retain the cheapest record on continuation. Replace just the
# state for recombination by a balanced pair with a chosen phase.
_,cheap,low=model(.6,1)
fake=np.cos(np.arccos(.8))
assert cheap<.43 and low<.41 and abs(fake-.8)<1.e-10
print(len(rows),max(abs(r["moved"]-r["relaxed"]) for r in rows),
      max(r["word_tv"] for r in rows),
      [max(r[k]-r["bound"] for r in rows if r[k]!="infeasible") for k in ("grid31","grid301")])
