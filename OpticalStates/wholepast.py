"""Finite consistency checks on the odds lattice. No sampled stopping times."""
import numpy as np
from scipy.optimize import linprog
from common import save

tol = 1.e-8


def chain(n):
    # Odds of an occupied early mode are 4^j. Row i sees the late probe once.
    x = 1/(1+4.**(-np.arange(-n,n+1)))
    T = np.zeros((2*n+1,2*n+1))
    for i in range(1,2*n):
        for step,e,l in ((-1,.2,.8),(1,.8,.2)):
            prob = e*x[i]+l*(1-x[i])
            assert abs(e*x[i]/prob-x[i+step])<tol
            T[i,i+step] = prob
    T[0,0] = T[-1,-1] = 1.
    assert np.max(abs(T@x-x))<tol
    return x,T


def solve(n,bins,eps):
    # Optimize all atom masses, conditional mean constraints and positive
    # parts of the law differences. Boundary shares need only their means.
    x,T=chain(n)
    b=np.linspace(0.,1.,bins)
    m=len(x)
    d=m*bins
    size=d+(m-2)*bins
    C=np.zeros(size)
    C[n*bins:(n+1)*bins]=-2*np.minimum(b,1-b)
    A=np.zeros((2*m,size))
    A[::2,:d]=np.kron(np.eye(m),np.ones(bins))
    A[1::2,:d]=np.kron(np.eye(m),b)
    eq=np.column_stack((np.ones(m),x)).ravel()
    M=np.kron((np.eye(m)-T)[1:-1],np.eye(bins))
    L=np.column_stack((M,-np.eye(size-d)))
    R=np.column_stack((np.zeros((m-2,d)),np.kron(np.eye(m-2),np.ones(bins))))
    rhs=np.r_[np.zeros(size-d),np.full(m-2,eps)]
    sol=linprog(C,A_ub=np.vstack((L,R)),b_ub=rhs,A_eq=A,b_eq=eq,method="highs",
                options=dict(primal_feasibility_tolerance=1.e-10,dual_feasibility_tolerance=1.e-10))
    assert sol.success,sol.message
    K=sol.x[:d].reshape(m,bins)
    assert max(abs(K@b-x))<tol and max(abs(K-T@K).sum(axis=1))<=2*eps+tol
    return -sol.fun


def stop(k):
    if k==0:
        return 1.,0.
    x,T=chain(k)
    A=np.eye(2*k-1)-T[1:-1,1:-1]
    t=np.linalg.solve(A,np.ones(2*k-1))
    loss=np.linalg.solve(A,T[1:-1][:,[0,-1]]@(2*np.minimum(x,1-x)[[0,-1]]))
    m=2/(1+4**k)
    assert max(abs(t[k-1]-k*(1-m)/.6),abs(loss[k-1]-m))<tol
    return loss[k-1],t[k-1]


def value(n,eps):
    x,T=chain(n)
    h=2*np.minimum(x,1-x)
    V=h.copy()
    for it in range(4000):
        old=V
        V=np.minimum(h,eps+T@V)
        if max(abs(V-old))<1.e-14:
            break
    K=np.column_stack((1-x-V/2,V,x-V/2))
    assert K.min()>-tol and max(abs(K-T@K).sum(axis=1))/2<=eps+tol
    return V,K


rows=[]
costs=np.array([stop(k) for k in range(21)])
for eps in (0.,.0001,.001,.005,.01,.02,.05,.1,.3,.6,.8):
    for n,bins in ((4,5),(8,5),(12,5),(8,9)):
        vals=costs[:n+1]@[1.,eps]
        k=vals.argmin()
        lp=solve(n,bins,eps)
        V,K=value(n,eps)
        assert max(abs(vals[k]-lp),abs(V[n]-lp))<tol
        rows.append(dict(epsilon=eps,extent=n,atoms=bins,k=k,stopping=vals[k],direct_lp=lp,
                         recursion=V[n],unlimited=0. if eps==0 else min(costs@[1.,eps])))
save("wholepast-data",rows)
x,T=chain(8)
V,K=value(8,.01)
save("wholepast-laws",[dict(j=i-8,x=p,zero=K[i,0],half=K[i,1],one=K[i,2],
                             discrepancy=abs(K-T@K)[i].sum()/2) for i,p in enumerate(x)])
curve=[]
for eps in np.geomspace(.0001,.8,161):
    vals=costs@[1.,eps]
    curve.append(dict(epsilon=eps,k=vals.argmin(),fraction=vals.min()))
save("wholepast-curve",curve)
# A single test at 1/2 misses a constant score there and at both neighbors.
W=np.minimum(.4,2*np.minimum(x,1-x))
assert abs((W-T@W)[8])<tol and max(abs(W-T@W))>.05
# Broken endpoint regularity on the interior.
def ripple(x):
    return .5+.2*np.cos(2*np.pi*np.log(x/(1-x))/np.log(4.))


p=np.linspace(.02,.98,97)
w=.2*p+.8*(1-p)
assert max(abs(ripple(p)-w*ripple(.2*p/w)-(1-w)*ripple(.8*p/(1-w))))<tol
print(len(rows),max(abs(r["stopping"]-r["direct_lp"]) for r in rows),V[8],max(abs(W-T@W)))
