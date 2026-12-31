"""Test the dimension threshold using real effects and direct power inputs."""
import numpy as np
from scipy.linalg import null_space, block_diag
from common import save

rng=np.random.default_rng(55526)
L=np.array([[0.,-1.],[1.,0.]])


def close(x,y):
    assert np.max(abs(np.asarray(x)-y))<1e-8,(x,y)


def readings(E,X):
    return np.einsum("...i,aij,...j->...a",X,E,X)


def test(name,E,predict,partner=None,delta=0.):
    m,d,_=E.shape
    R=np.linalg.qr(rng.normal(size=(d,d)))[0]
    Q=R@E@R.T
    close(sum(Q),np.eye(d))
    eig,V=np.linalg.eigh(Q)
    assert min(eig.ravel())>-1e-8
    X=rng.normal(size=(128,d))
    X/=np.linalg.norm(X,axis=1,keepdims=True)
    Y=X@R.T
    close(readings(Q,Y),predict(X))
    close(readings(Q,V[:,:,-1]).diagonal(),eig[:,-1])
    if partner is not None:
        Z=partner(X)
        close(readings(Q,Z@R.T),predict(X))
        close(np.linalg.norm(Z,axis=1),1.)
        close((X*Z).sum(axis=1),0.)
        close(eig[:,-1],eig[:,-2])
    C=eig[:,-1].min()
    S=max(0.,m-eig[:,-1].sum())
    e=b=""
    if d==2*m and S<1:
        W=np.hstack([U[:,-2:]*np.sqrt(l[-1]) for U,l in zip(V,eig)])
        A,_,B=np.linalg.svd(W)
        O=A@B
        P=np.array([Z@Z.T for Z in np.hsplit(O,m)])
        e=max(np.linalg.norm(U-T,2) for U,T in zip(P,Q))
        b=S+2*(1-np.sqrt(1-S))
        assert e<=b+1e-8
        close(sum(P),np.eye(d))
    if d<2*m and partner is not None:
        assert S>=1-1e-8
    return dict(case=name,ports=m,dimension=d,parameter=delta,certainty=C,
                total_defect=S,largest_gap=max(eig[:,-1]-eig[:,-2]),
                fitted_error=e,guarantee=b)


def main():
    rows=[]
    for m in range(2,10):
        P=np.array([np.diag(np.repeat(e,2)) for e in np.eye(m)])
        J=np.kron(np.eye(m),L)

        def power(x):
            return (x*x).reshape(len(x),m,2).sum(axis=-1)

        def pair(x):
            return x@J.T

        rows.append(test("paired",P,power,pair))
        single=np.array([np.diag(e) for e in np.eye(m)])
        rows.append(test("one_real",single,lambda x:x*x))
        R=np.kron(null_space(np.ones((1,m))),np.eye(2))
        E=R.T@P@R
        Z=R.T@J@R
        for extra in [0,1]:
            if not extra:
                r=test("short_two",E,lambda x:power(x@R.T),lambda x:x@Z.T)
            else:
                F=np.array([block_diag(a,1/m) for a in E])
                t=2*np.pi*np.arange(m)/m
                v=np.column_stack((np.cos(t),np.sin(t))).ravel()/np.sqrt(m)
                u=R.T@v
                close(np.linalg.norm(u),1.)
                close(readings(F,np.r_[u,0.]),readings(F,np.eye(2*m-1)[-1]))
                # Rotate the active part. For this check construct a distinct
                # partner; it need not be orthogonal on the extra coordinate.
                r=test("short_one",F,lambda x:power(x[:,:-1]@R.T)+x[:,-1:]**2/m)
                X=rng.normal(size=(24,2*m-1))
                Y=X@block_diag(Z,1.).T
                close(readings(F,X),readings(F,Y))
                assert min(np.linalg.norm(X-Y,axis=1))>.01
            close(r["certainty"],1-1/m)
            rows.append(r)
        # One excess dimension absorbed by the first outcome.
        F=np.array([block_diag(a,float(i==0)) for i,a in enumerate(P)])
        def larger(x):
            z=power(x[:,:-1])
            z[:,0]+=x[:,-1]**2
            return z
        def orthogonal(x):
            z=np.zeros_like(x)
            z[:,:-1]=pair(x[:,:-1])
            j=[0,1,-1]
            y=x[:,j]
            v=np.cross(y,rng.normal(size=y.shape))
            z[:,j]=v*(np.linalg.norm(y,axis=1)/np.linalg.norm(v,axis=1))[:,None]
            return z
        rows.append(test("extra",F,larger,orthogonal))
        for r in [.0001,.001,.01,.1,.5,.9]:
            A=np.linalg.qr(rng.normal(size=(m,m))+1j*rng.normal(size=(m,m)))[0]
            O=np.kron(A.real,np.eye(2))+np.kron(A.imag,L)
            h=r/m
            F=(1-h)*P+h*(O.T@P@O)
            rows.append(test("blurred",F,lambda x:(1-h)*power(x)+h*power(x@O.T),pair,h))
    save("leastpairs-data",rows)
    print(len(rows),rows[2],rows[-1])


if __name__=="__main__":
    main()
