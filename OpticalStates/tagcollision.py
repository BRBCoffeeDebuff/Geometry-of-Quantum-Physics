"""Tagged outputs, a three-mode alternative and a deliberately inconsistent reader."""
import numpy as np
from scipy.optimize import linprog
from common import save
rng=np.random.default_rng(55722)
rows=[]


def unitary(n):
    Z=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n))
    Q,R=np.linalg.qr(Z)
    return Q*(np.diag(R)/abs(np.diag(R)))


def no_collision(p,q):
    # Bistochastic completion in the three-mode case.
    a,b,c=p
    r,s,t=q
    x=max(0.,s-c,a-t)
    return np.array([[0,x,a-x],[1-c-t-x,0,t-a+x],[c-s+x,s-x,0]])


def best_pair(p,q):
    n=len(p)
    P=np.zeros((2*n,n,n))
    for j in range(n):
        P[j,j,:]=1
        P[n+j,:,j]=1
    obj=np.zeros((n,n))
    obj[0,1]=-1
    res=linprog(obj.ravel(),A_eq=P.reshape(2*n,-1),b_eq=np.r_[p,q],
                bounds=[(0,0 if i==j else None) for i in range(n) for j in range(n)])
    assert res.success
    return res.x.reshape(n,n)


def study(U,case,k):
    n=len(U)
    p=abs(U[:,0])**2
    q=abs(U[:,1])**2
    # Two spin-tagged fermions in a common passive apparatus. A minor for
    # each A,B output pair, resolved also for equal spatial ports.
    W=np.kron(U,np.eye(2))
    joint=np.zeros((n,n))
    for i in range(n):
        for j in range(n):
            joint[i,j]=abs(np.linalg.det(W[np.ix_([2*i,2*j+1],[0,3])]))**2
    err=np.max(abs(joint-np.outer(p,q)))
    assert err<1e-9 and abs(joint.sum()-1)<1e-9
    alternative=both=margin=""
    if n==3 or case=="context":
        R=no_collision(p,q) if n==3 else best_pair(p,q)
        assert R.min()>-1e-9 and np.max(abs(R.diagonal()))<1e-9
        margin=max(max(abs(R.sum(1)-p)),max(abs(R.sum(0)-q)))
        assert margin<1e-9
        alternative=R[0,1]
        both=np.trace(R)
    if n>=4:
        V=U.astype(complex,copy=True)
        V[2:]=unitary(n-2)@V[2:]
        assert np.linalg.norm(V.conj().T@V-np.eye(n))<1e-9
        Z=np.kron(V,np.eye(2))
        for i in range(2):
            for j in range(2):
                prob=abs(np.linalg.det(Z[np.ix_([2*i,2*j+1],[0,3])]))**2
                assert abs(prob-joint[i,j])<1e-9
    rows.append(dict(case=case,n=n,index=k,pa=p[0],pb=q[0],joint=joint[0,1],
                     collision=np.trace(joint),reference=p@q,error=err,
                     alt_joint=alternative,alt_collision=both,alt_error=margin))


for n in [3,4,5,8]:
    for k in range(80):
        study(unitary(n),"complex",k)
for p in np.linspace(0,1,101):
    U=np.eye(4)
    U[:2,:2]=[[np.sqrt(p),np.sqrt(1-p)],[-np.sqrt(1-p),np.sqrt(p)]]
    study(U,"pair",p)
# First two columns of an isometry in the plus/minus input frame.
base=np.array([[.5,0],[.5,0],[0,1],[np.sqrt(.5),0.]])
B=np.array([[1,1],[1,-1]])/np.sqrt(2)
C=np.linalg.qr(base,mode="complete")[0][:,2:]
for t in np.linspace(0,np.pi/2,81):
    U=np.column_stack([base@B,C])
    U[2:]=np.array([[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]])@U[2:]
    assert np.linalg.norm(U.T@U-np.eye(4))<1e-9
    study(U,"context",t*180/np.pi)
save("tagcollision-data",rows)
print(len(rows),"rows. Largest amplitude error",max(r["error"] for r in rows))
print("Alternative ordered pair",rows[-81]["alt_joint"],rows[-41]["alt_joint"])
