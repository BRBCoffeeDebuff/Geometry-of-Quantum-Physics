"""Check an invisible circle through random inputs and test a common turn."""
from itertools import product
import numpy as np
from scipy.linalg import block_diag
from common import save
rng=np.random.default_rng(55522)
L=np.array([[0.,-1.],[1.,0.]])
H=np.diag([1.,-1.])


def close(x,y):
    assert np.max(abs(np.asarray(x)-y))<1e-8,(x,y)


def edge(m,i,j,rev=False,a=np.pi/4):
    B=np.zeros((2,2*m))
    B[:,2*i:2*i+2]=np.cos(a)*np.eye(2)
    B[:,2*j:2*j+2]=np.sin(a)*(H if rev else np.eye(2))
    return B.T@B


def powers(Q,X):
    return (X*(X@Q)).sum(axis=-1)


def recover(Q):
    I=np.eye(len(Q))
    d=powers(Q,I)
    X=(I[:,None]+I[None,:])/np.sqrt(2)
    M=powers(Q,X)-(d[:,None]+d[None,:])/2
    close(M,Q)
    return M


def scan(Q,X,J,n):
    t=np.arange(n)*2*np.pi/n
    values=np.array([powers(Q,np.cos(a)*X+np.sin(a)*(X@J.T)) for a in t])
    return 2*abs(np.exp(-2j*t)@values/n)


def trial(case,m,forms,x=0.,miss=False):
    R=block_diag(*[np.linalg.qr(rng.normal(size=(2,2)))[0]@np.diag([1,rng.choice([-1.,1.])])
                   for j in range(m)])
    Q=[R@a@R.T for a in forms]
    X=rng.normal(size=(512,2*m))
    if miss:
        X[:,-2:]=0.
    X/=np.linalg.norm(X,axis=1,keepdims=True)
    X=X@R.T
    rows=[]
    for tail in product([1,-1],repeat=m-1):
        s=np.r_[1,tail]
        J=np.kron(np.diag(s),L)
        close(J@J,-np.eye(2*m))
        res=np.zeros(len(X))
        cap=0.
        for A in Q:
            V=recover(A)
            T=(V-J.T@V@J)/2
            gap,u=np.linalg.eigh(T)
            c=gap[-1]
            close(c,np.linalg.norm(V@J-J@V,ord=2)/2)
            a=scan(A,X,J,3)
            close(a,scan(A,X,J,17))
            close(a,np.hypot(powers(T,X),(X*(X@(T@J).T)).sum(axis=1)))
            close(c,scan(A,u[:,-1][None,:],J,3)[0])
            res=np.maximum(res,a)
            cap=max(cap,c)
        rows.append((cap,res,J))
    cap,r,j=min(rows,key=lambda t:t[0])
    single=np.min([t[1] for t in rows],axis=0)
    assert r.max()<=cap+1e-8
    passing=sum(t[0]<1e-8 for t in rows)
    extra=[]
    if case=="tree":
        for flag in [False,True]:
            U=R@edge(m,0,2,flag)@R.T
            T=np.zeros(2*m)
            T[[0,4]]=1/np.sqrt(2)
            extra.append(scan(U,(R@T)[None,:],j,3)[0])
        close(extra,[0,.5])
    if case=="cycle" or case=="missing":
        close(cap,.5)
        close(passing,0)
        if miss:
            close(single,0.)
        else:
            assert single.min()>1e-6
    if case=="tree":
        close(passing,1)
    if case=="disconnected":
        close(passing,2)
    if case=="weak":
        close(cap,np.sin(2*x)/2)
    return dict(case=case,arms=m,value=x,choices=passing,worst=cap,
                single_mean=single.mean(),single_min=single.min(),fixed_mean=r.mean(),
                new=extra[0] if extra else "",reversed=extra[1] if extra else "")


def main():
    Q=[edge(3,0,1),edge(3,1,2)]
    C=Q+[edge(3,0,2,True)]
    rows=[trial("tree",3,Q),trial("disconnected",3,Q[:1]),
          trial("cycle",3,C),trial("missing",3,C,miss=True)]
    for j in range(10):
        u=np.linalg.qr(rng.normal(size=(6,2)))[0]
        rows.append(trial("unrestricted",3,[u@u.T],j))
    for x in np.geomspace(.00001,np.pi/4,26):
        rows.append(trial("weak",3,Q+[edge(3,0,2,True,x)],x))
    for m in range(3,8):
        rows.append(trial("tree",m,[edge(m,i,i+1) for i in range(m-1)]))
    save("invisibleturn-data",rows)
    print(len(rows),rows[0],rows[2],rows[3])


if __name__=="__main__":
    main()
