"""Power-only test of a fixed real generator for all candidate turns."""
from itertools import product
import numpy as np
from scipy.linalg import expm
from common import save

L=np.array([[0.,-1.],[1.,0.]])
B=np.array([[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]])/np.sqrt(3)
G=np.kron(B,np.diag([1.,-1.]))
rng=np.random.default_rng(55524)


def close(x,y):
    assert np.max(abs(np.asarray(x)-y))<1e-8,(x,y)


def op(X):
    return np.linalg.norm(X,ord=2)


def evolve(K,t):
    d,U=np.linalg.eigh(-1j*K)
    V=(U*np.exp(1j*d*t))@U.conj().T
    M=expm(t*K)
    close(M,V)
    close(M@M.T,np.eye(len(M)))
    return M


def lift(U):
    # Determine all the power readings from real powers on the coordinate axes
    # and normalized sums of two probe directions.
    D=len(U)
    def powers(X):
        r=X@U.T
        return (r[...,::2]**2+r[...,1::2]**2)
    A=np.eye(D)
    d=powers(A)
    Q=powers((A[None]+A[:,None])/np.sqrt(2))-(d[None]+d[:,None])/2
    return np.moveaxis(Q,2,0)


def modulation(Q,J):
    A=(Q-J.T@Q@J)/2
    w,V=np.linalg.eigh(A)
    u=V[:,:,-1]
    t=np.arange(3)*2*np.pi/3
    X=np.cos(t)[None,:,None]*u[:,None,:]+np.sin(t)[None,:,None]*(u@J.T)[:,None,:]
    vals=((X@Q)*X).sum(axis=-1)
    close(w[:,-1],2*abs(vals@np.exp(2j*t))/3)
    return max(w[:,-1])


def test(name,K,t,parameter):
    m=len(K)//2
    O=evolve(K,t)
    T=evolve(K,t/2)
    Q,W=lift(O),lift(T)
    candidates=[]
    defect=[]
    for tail in product([1,-1],repeat=m-1):
        J=np.kron(np.diag((1,)+tail),L)
        M=modulation(Q,J)
        future=modulation(W,J)
        d=np.linalg.norm(Q@J-J@Q)
        analytic=np.linalg.norm(K@J-J@K)
        defect.append(analytic)
        a=t*op(K)
        cap=.5
        if a<np.pi/2 and d<2*np.sqrt(2)*np.cos(a):
            cap=min(.5,d*a/np.sin(a)/4)
            assert analytic*t<=a/np.sin(a)*d+1e-8
            assert future<=cap+1e-8
        candidates.append((M,d,future,cap))
    M,d,future,cap=min(candidates)
    if name=="aligned":
        close([M,d,future,min(defect)],0.)
    if name=="mirror":
        close(O,np.cos(t)*np.eye(8)+np.sin(t)*K)
        assert min(defect)>1
        if abs(t-np.pi/2)<1e-10:
            close([M,d,future],[0.,0.,.5])
    return dict(case=name,arms=m,parameter=parameter,interval=t,rate=op(K),mod=M,
                residual=d,half=future,cap=cap,commutator=min(defect))


def main():
    close(G@G,-np.eye(8))
    x=(np.eye(4)[0]+B.T[:,0])/np.sqrt(2)
    pts=np.kron(x[:,None],np.eye(2))
    direct=expm(G*np.pi/4)@pts
    close((direct[:2]**2).sum(axis=0),[1.,0.])
    rows=[test("mirror",G,t,0.) for t in np.linspace(np.pi/48,np.pi,48)]
    for m in [2,3,4,5]:
        n=2*m
        S=np.kron(np.diag(rng.choice([-1,1],m)),L)
        A=rng.normal(size=(n,n))
        D=A-A.T
        P=(D-S@D@S)/2
        P/=op(P)
        N=(D+S@D@S)/2
        N/=op(N)
        for x in np.r_[0,np.geomspace(1e-6,.5,11)]:
            K=P+x*N
            rows.append(test("aligned" if x==0 else "tilt",K/op(K),.7,x))
    save("twotimes-data",rows)
    print(len(rows),rows[23],rows[22],rows[-1])


if __name__=="__main__":
    main()
