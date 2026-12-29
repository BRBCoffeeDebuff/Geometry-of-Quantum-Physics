"""Calibrated optical phase pairings from vacuum, mixing, and reversal."""
from math import ceil,log
import numpy as np
from scipy.linalg import block_diag
from common import save


def real(U):
    # Real array with adjacent cosine/sine coordinates.
    return np.kron(U.real,np.eye(2))+np.kron(U.imag,[[0.,-1.],[1.,0.]])


def parts(A):
    a=A[::2,::2]+1j*A[1::2,::2]
    b=A[1::2,1::2]-1j*A[::2,1::2]
    return (a+b)/2,(a-b)/2


def unitary(rng,m):
    raw=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
    Q,R=np.linalg.qr(raw)
    return Q*(np.diag(R)/abs(np.diag(R)))


def active(gains):
    return np.diag(np.ravel([[h,1/h] for h in gains]))


def model(M,a=.5):
    return M,a*(M@M.T-np.eye(len(M)))


def inverse(device):
    M,B=device
    N=np.linalg.inv(M)
    return N,-N@B@N.T


def word(D,rotations):
    L,Y=D
    for U in rotations:
        P=D[0]@real(U)
        L,Y=P@L,D[1]+P@Y@P.T
    return L,Y


def quiet(A):
    if np.linalg.eigvalsh(A)[0]<=0:
        raise ValueError("nonpositive scan")
    return 2/np.sqrt(np.linalg.det(A))


def circuit(D,controls,u,v,t):
    # Start from blank and propagate through every reverse and forward stage.
    M,B=D
    n=len(M)
    I=np.eye(n+2)
    def extend(dev):
        return block_diag(dev[0],np.eye(2)),block_diag(dev[1],np.zeros((2,2)))
    beam=real(v[:,None])
    c,s=np.cos(t),np.sin(t)
    R=np.block([[np.eye(n)+(c-1)*beam@beam.T,s*beam],
                [-s*beam.T,c*np.eye(2)]])
    stages=[extend(D)]
    for U in controls:
        stages.extend([(block_diag(real(U),np.eye(2)),0.),extend(D)])
    A=np.zeros_like(I)
    # Track the smallest eigenvalue, including the intermediate compressed map.
    low=2.
    for L,Y in reversed(stages):
        Linv=np.linalg.inv(L)
        A=Linv@(A-Y)@Linv.T
        low=min(low,2+np.linalg.eigvalsh(A)[0])
    A=R@A@R.T
    total=R
    for L,Y in stages:
        A=L@A@L.T+Y
        Linv=np.linalg.inv(L)
        total=L@total@Linv
        low=min(low,2+np.linalg.eigvalsh(A)[0])
    out=np.hstack((real(u[:,None]).T,np.eye(2)))/np.sqrt(2)
    return quiet(out@(2*I+A)@out.T),low,total,out


def slope(device,u,v):
    M,B=device
    K=np.linalg.solve(M,B.T).T
    linear,other=parts(K)
    return -.5*np.real(np.vdot(u,linear@v)),np.linalg.norm(linear),np.linalg.norm(other)


def test():
    D=model(active([2.,1.4]))
    u=np.array([1.,0.])
    rows=[]
    for t in [0.,.01,-.01,.12,-.12,np.pi/4,-np.pi/4]:
        q,_,L,P=circuit(D,[],u,u,t)
        V=P@L@L.T@P.T
        direct=quiet(1.5*np.eye(2)+.5*V)
        # Independently add the two output rows of the scalar beam splitter.
        c,s=np.cos(t),np.sin(t)
        x=np.array([2.,.5])
        v=((c-s/x)**2+(c+x*s)**2)/2
        separate=2/np.sqrt(np.prod(1.5+.5*v))
        assert max(abs(q-direct),abs(q-separate))<1e-11
        rows.append(dict(angle=t,scan=q,quantum=direct,scalar=separate,
                         bypass=1.,ordinary=1.))
    save("pairing-data",rows)
    q=rows[-2]["scan"]
    gap=1-q
    assert gap/2>.003
    count=ceil(log(100)/(2*(gap/2-.003)**2))
    save("pairing-test",[dict(working=q,bypass=1.,gap=gap,
                              threshold=(q+1)/2,bias=.003,risk=.01,n=count)])


def trials():
    rng=np.random.default_rng(3702)
    diag=active([2.,1.,1.])
    S,B=model(diag)
    swap=np.eye(3)[[1,0,2]]
    x=np.array([1.,0.,0.])
    Z=np.diag([1.,-1.]*3)
    E=np.zeros((6,6))
    E[0,2]=E[2,0]=.03
    label=np.diag([1.,1.,1.5,1.5,1/1.5,1/1.5])
    cases={"ideal":(S,B),"volume":(S@label,B),"labels":(S@label,0*B),
           "cross":(S,B+E),"partial":(S@np.diag([1,-1,1,1,1,1]),B),
           "conjugate":(S@Z,B)}
    scans=[]
    tap=[]
    cuts=[]
    for name,D in dict(cases,lower=(S@label,.5*B)).items():
        for n in (1,2,3):
            U=[swap]*(n-1)
            M,Y=word(D,U)
            if name in ("volume","lower"):
                for direction,(_,Yw) in [("forward",(M,Y)),("inverse",inverse((M,Y)))]:
                    for j in range(3):
                        V=np.eye(2)+Yw[2*j:2*j+2,2*j:2*j+2]
                        A=np.eye(2)+V
                        tap.append(dict(rule=name,direction=direction,passes=n,mode=j+1,
                                        xx=V[0,0],pp=V[1,1],det=np.linalg.det(V),
                                        quiet=quiet(A),slope=quiet(A)*(1-np.trace(np.linalg.inv(A)))))
            J=real(1j*np.eye(3))
            predicted,linear,anti=slope((M,Y),x,x)
            for t in np.arange(-10,11)*.01:
                q,low,_,_=circuit(D,U,x,x,t)
                scans.append(dict(rule=name,passes=n,angle=t,quiet=q,
                                  minimum_scan_eigen=low,det=np.linalg.det(M),
                                  defect=np.linalg.norm(M.T@J@M-J),
                                  linear=linear,conjugate=anti,slope=predicted))
            for d in [1e-2,1e-3,1e-4,1e-5]:
                hi=circuit(D,U,x,x,d)[0]
                lo=circuit(D,U,x,x,-d)[0]
                numeric=(hi-lo)/(2*d)
                cuts.append(dict(rule=name,passes=n,step=d,predicted=predicted,
                                 numeric=numeric,error=abs(numeric-predicted)))
            assert abs(numeric-predicted)<1e-8
            if name=="volume":
                assert abs(np.linalg.det(M)-1)<1e-12
                if n<3:
                    assert linear<1e-11
                else:
                    assert abs(predicted)>.1
    save("pairing-tap",tap)
    save("pairing-words",scans)
    save("pairing-step",cuts)
    random=[]
    for name,D in list(cases.items())+[
            ("held",model(active([3.,1.3,1.]))),
            ("equal",model(active([1.4,1.4,1.4])))]:
        for i in range(18):
            n=i%3+1
            left,right=real(unitary(rng,3)),real(unitary(rng,3))
            A=left@D[0]@right,left@D[1]@left.T
            u,v=unitary(rng,3)[:,:2].T
            U=[unitary(rng,3) for j in range(n-1)]
            W=word(A,U)
            exact,L,H=slope(W,u,v)
            d=5e-6
            hi=circuit(A,U,u,v,d)[0]
            lo=circuit(A,U,u,v,-d)[0]
            err=abs((hi-lo)/(2*d)-exact)
            assert err<1e-8, (name,i,err)
            if name in ("held","equal","ideal","labels"):
                assert L<1e-10
            random.append(dict(rule=name,trial=i,passes=n,linear=L,conjugate=H,
                               slope=exact,numeric=(hi-lo)/(2*d),error=err))
    save("pairing-random",random)


if __name__=="__main__":
    test()
    trials()
