"""Continuous validation of phase conventions compared with a digital clock."""
from itertools import product
import numpy as np
from scipy.linalg import expm
from common import save
L=np.array([[0.,-1.],[1.,0.]])
B=np.array([[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]])/np.sqrt(3)
G=np.kron(B,np.diag([1.,-1.]))
delta=.01


def close(x,y):
    assert np.max(abs(np.array(x)-y))<1e-8,(x,y)


def trial(case,K,x,n=2048):
    m=len(K)//2
    turns=np.array([np.kron(np.diag((1,)+s),L) for s in product([1,-1],repeat=m-1)])
    scale=1 if case!="ripple" else x
    t=np.arange(n)/n
    # A full quarter exchange at the crest of the nonautonomous ripple.
    if case=="ripple":
        t=np.maximum(1-abs(t-.5)/scale,0.)
    w,Q=np.linalg.eigh(-1j*K)
    V=(Q[None]*np.exp(1j*t[:,None,None]*w))@Q.conj().T
    close(V.imag,0.)
    V=V.real
    for k in [0,n//7,n//2,n-1]:
        close(expm(t[k]*K),V[k])
    E=np.array([np.diag(np.repeat(a,2)) for a in np.eye(m)])
    err=[]
    dist=[]
    for J in turns:
        C=V@J@V.transpose(0,2,1)
        off=C.reshape(n,m,2,m,2)*(1-np.eye(m))[None,:,None,:,None]
        d=np.linalg.norm(off.reshape(n,-1),axis=1)*np.sqrt(2)
        r=np.linalg.norm((C-J).reshape(n,-1),axis=1)
        i=n//7
        A=V[i].T@E@V[i]
        close(d[i],np.linalg.norm(A@J-J@A))
        # Independent angular response at the strongest port for a fixed time.
        v,U=np.linalg.eigh((A-J.T@A@J)/2)
        j=v[:,-1].argmax()
        a=U[j,:,-1]
        phi=2*np.pi*np.arange(3)/3
        Y=np.cos(phi)[:,None]*a+np.sin(phi)[:,None]*(J@a)
        P=((Y@V[i].T)[:,2*j:2*j+2]**2).sum(axis=1)
        close(2*abs(P@np.exp(2j*phi))/3,v[j,-1])
        err.append(d)
        dist.append(r)
    err=np.stack(err)
    dist=np.stack(dist)
    p=(err.min(axis=0)<=delta).mean()
    fixed=(err[0]<=delta).mean()
    least=dist.max(axis=1).min()
    if case=="fast":
        close(dist[0],np.sqrt(8*m)*abs(np.sin(np.linalg.norm(K,ord=2)*t)))
    if case=="alias":
        close(err[0],0.)
    if case=="tilt":
        assert p==fixed==1
        assert dist[0].max()<=4*delta
    if case=="ripple":
        assert p>.75 and least>1
    return dict(case=case,parameter=x,ticks=n,accepted=p,fixed=fixed,
                best_full=least,first_full=max(dist[0]),best_residual=err.min(axis=0).max(),
                slope=min(np.linalg.norm(K@J-J@K) for J in turns))


def main():
    rows=[]
    for r in [1,4,16,64]:
        K=np.pi*r*G/2
        rows.append(trial("alias",K,r,r))
        for n in [1024,4096,16384]:
            rows.append(trial("fast",K,r,n))
    P=np.zeros((4,4))
    P[:2,:2]=L
    A=np.zeros_like(P)
    A[0,2]=.0005
    R=expm(A-A.T)
    for f in range(0,7):
        w=2*np.pi*10**f
        rows.append(trial("tilt",w*R@P@R.T,w,997))
    for h in [.1,.02,.005,.001]:
        rows.append(trial("ripple",np.pi*G/4,h,4096))
    save("turntimes-data",rows)
    print(len(rows),rows[15],rows[-5],rows[-1])


if __name__=="__main__":
    main()
