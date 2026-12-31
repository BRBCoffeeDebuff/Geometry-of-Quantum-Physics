"""Minimum closed system for a permanently readable first date on a finite grid."""
import numpy as np
from scipy.linalg import schur
from common import save


def schedule(N,q,kind):
    t=np.arange(1,N+1)/N
    p=np.ones(N)
    if kind=="exp":
        p=np.exp(-t)
    if kind=="rare":
        p[0]=1.e-5
    if kind=="missing":
        p[0]=0.
    return q*p/sum(p)


def run(N,q,kind):
    p=schedule(N,q,kind)
    Q=np.r_[0.,np.cumsum(p)]
    Q[-1]=q
    # Maximal common real off-diagonal for the prescribed silent norms.
    def gram(a):
        return np.diag(1-Q-a)+a*np.ones((N+1,N+1))
    lo,hi=1-q,1.
    for _ in range(62):
        mid=(lo+hi)/2
        if np.linalg.eigvalsh(gram(mid))[0]>=0:
            lo=mid
        else:
            hi=mid
    val,A=np.linalg.eigh(gram(lo))
    X=np.sqrt(val[1:,None])*A[:,1:].T
    size=N+N*(N+1)//2
    label=np.r_[np.zeros(N,dtype=int),np.repeat(np.arange(1,N+1),np.arange(N,0,-1))]
    start=np.flatnonzero(np.diff(label)>0)+1
    Y=np.zeros((size,N))
    Y[:N]=X[:,1:]
    Y[start,np.arange(N)]=np.sqrt(p)
    live=np.linalg.solve(X[:,:N].T,Y.T).T
    link=np.flatnonzero((label[1:]==label[:-1])&(label[:-1]>0))
    cols=np.r_[np.arange(N),link]
    U=np.zeros((size,size))
    U[:,:N]=live
    U[link+1,link]=1.
    Z=np.linalg.qr(U[:,cols],mode="complete")[0]
    U[:,np.setdiff1d(np.arange(size),cols)]=Z[:,len(cols):]
    psi=np.r_[X[:,0],np.zeros(size-N)]
    B=psi.copy()
    err=max(np.linalg.norm(U.T@U-np.eye(size)),np.max(abs(X.T@X-gram(lo))))
    for j in range(1,N+1):
        B=U@B
        prob=np.bincount(label,weights=B*B)
        target=np.r_[1-Q[j],p[:j],np.zeros(N-j)]
        err=max(err,np.max(abs(prob-target)),abs(psi@B-lo),
                np.max(abs(B[:N]-X[:,j])))
    # Every fresh hit must keep its date, not merely preserve the histogram.
    for k,id0 in enumerate(start):
        v=np.eye(size)[:,id0]
        for _ in range(N-1-k):
            v=U@v
            err=max(err,np.linalg.norm(v[label!=k+1]))
    R,V=schur(U,output="complex")
    z=np.diag(R)
    weights=abs(V.conj().T@psi)**2
    def cost(pivot):
        angle=(-np.angle(z*np.conj(pivot)))%(2*np.pi)
        angle[abs(z-pivot)<1.e-10]=0.
        return weights@angle
    best=min(cost(pivot) for pivot in z)
    assert err<1.e-8
    return dict(N=N,q=q,kind=kind,size=size,display=N+1,common=lo,
                cost=best,unshifted=cost(1.),limit=np.pi*q,identity=err,
                condition=np.linalg.cond(X[:,:N]))


D=[run(n,q,k) for n in (2,3,4,6,8,12,16,24) for q in (.25,-np.expm1(-1.),1.)
   for k in ("uniform","exp","rare")]
save("datememory-data",D)
# With date 1 absent, the full-support lower bound no longer applies.
cases=[]
for n in (4,8,16,32,256):
    for k in ("uniform","rare","missing"):
        p=schedule(n,.5,k)
        marked=np.arange(n,0,-1)[p>0].sum()
        cases.append(dict(N=n,kind=k,first=p[0],dates=np.count_nonzero(p),
                          marked=marked,live_lower=np.count_nonzero(p),
                          dimension_lower=marked+np.count_nonzero(p),
                          naive=n+1,full=n*(n+3)//2))
save("datememory-support",cases)
print(len(D),len(cases),max(r["identity"] for r in D),max(r["condition"] for r in D))
print(next(r for r in D if r["N"]==16 and .6<r["q"]<.7 and r["kind"]=="exp"))
