"""53B. Finite phase plates with zero lifted determinant."""
import numpy as np
from scipy.stats import binom
from common import save


def codes(m):
    L=2*m+1
    total=m*(m+1)//2
    target=(total-(total%2)*L)//2
    k=np.arange(1,m+1)
    for j in reversed(range(1,m+1)):
        if j<=target:
            k[j-1]=-j
            target-=j
    assert target==0
    k[-1]-=k.sum()
    assert k.sum()==0
    assert len(set(np.r_[k,-k]%L))==2*m
    return k


def masks(m):
    k=codes(m)
    L=2*m+1
    return np.exp(2j*np.pi*np.outer(np.arange(L),np.r_[k,-k])/L)


def random_unitary(m,rng):
    return np.linalg.qr(rng.normal(size=(m,m))+1j*rng.normal(size=(m,m)))[0]


def signed(m,rng):
    D=masks(m)
    U=random_unitary(m,rng)
    R=random_unitary(2*m,rng)
    A=np.kron(np.diag([1,0]),U)+np.kron(np.diag([0,1]),U.conj())
    v=rng.normal(size=2*m)+1j*rng.normal(size=2*m)
    v/=np.linalg.norm(v)
    middle=A@(D*v).T
    # Sum squared waves one plate setting at a time.
    actual=np.mean([np.mean(abs(R@(d[:,None]*middle))**2,axis=1) for d in D],axis=0)
    diag=abs(R)**2@((abs(A)**2)@(abs(v)**2))
    shared=np.mean(abs(R@(D.T*middle))**2,axis=1)
    err=max(abs(actual-diag))
    assert err<1.e-9
    return dict(m=m,settings=len(D),error=err,shared_tv=sum(abs(shared-diag))/2)


def leaked(m,rng):
    # A physical extra sector: Sym^2 embedded in the tensor square.
    # Use a second copy of the forward tensor factor. No output projection onto it.
    D=masks(m)[:,:m]
    rho=.003
    U=random_unitary(m,rng)
    R=random_unitary(m+m*m,rng)
    A=np.zeros_like(R)
    A[:m,:m]=U
    A[m:,m:]=np.kron(U,U)
    V=np.zeros(len(A),complex)
    V[0]=np.sqrt(1-rho)
    # Choose a deliberately aliased symmetric input with the SAME mask frequency.
    k=codes(m)
    i,j=next((i,j) for i in range(m) for j in range(i,m)
             if (k[i]+k[j]-k[0])%(2*m+1)==0)
    V[m+i*m+j]=np.sqrt(rho if i==j else rho/2)
    V[m+j*m+i]=V[m+i*m+j]
    P=np.array([np.r_[d,np.kron(d,d)] for d in D])
    C=P.T@P.conj()/len(P)
    q=C*np.outer(V,V.conj())
    middle=A@q@A.conj().T
    Y=R@(C*middle)@R.conj().T
    waves=A@(P*V).T
    actual=np.mean([np.mean(abs(R@(d[:,None]*waves))**2,axis=1) for d in P],axis=0)
    err=max(abs(actual-np.diag(Y)))
    assert err<1e-9
    assert np.linalg.norm((C*middle)[:m,m:])>1.e-6
    return dict(m=m,channel_error=float(err),cross=float(np.linalg.norm((C*middle)[:m,m:])),
                trace=float(sum(actual)))


def fault(m):
    a=np.r_[np.ones(m//2),np.zeros(m//2)]/np.sqrt(m//2)
    b=np.r_[np.zeros(m//2),np.ones(m//2)]/np.sqrt(m//2)
    w=(a-b)/np.sqrt(2)
    H=np.eye(m)-2*np.outer(w,w)
    D=masks(m)[:,:m]
    out=abs(H@(D*a).T)**2
    p=out[m//2:].sum(axis=0)
    assert abs(p.mean()-2/m)<1e-9
    assert abs(p[0]-1)<1e-9
    return dict(m=m,bare=p[0],random=p.mean(),cal=1-abs(H[0,0])**2)


def main():
    rng=np.random.default_rng(5302)
    cap=[]
    for m in range(3,257):
        k=codes(m)
        f=np.r_[k,-k]
        L=2*m+1
        H=masks(m)
        err=np.max(abs(H.conj().T@H/L-np.eye(2*m)))
        assert err<1e-9
        cap.append(dict(m=m,settings=L,zero=int(sum(k)),largest=int(max(abs(f))),error=float(err)))
    save("phaseguard-data",cap)
    tests=[signed(m,rng) for m in [3,4,5,7,17,128]]
    save("phaseguard-signs",tests)
    save("phaseguard-extra",[leaked(m,rng) for m in [3,4,5,7]])
    rows=[fault(m) for m in [4,6,8,16,32,64,128]]
    save("phaseguard-fault",rows)
    trials=[]
    H=np.array([[1,1],[1,-1]])/np.sqrt(2)
    for e in np.logspace(-8,-1,15):
        v=np.sqrt([1-e,e])
        q=abs(H@v)**2
        x=np.r_[v,0]
        D=masks(3)[:,:3]
        y=np.mean(abs(H@(D*x)[:,:2].T)**2,axis=1)
        assert abs(q[0]-.5-np.sqrt(e*(1-e)))<1e-9 and abs(y[0]-.5)<1e-9
        trials.append(dict(error=e,output_only=q[0]-.5,both=abs(y[0]-.5)))
    save("phaseguard-input",trials)
    N=2000
    p=2/128+.005
    cut=int(binom.isf(.025,N,p))+1
    design=dict(n=N,threshold=cut,upper=p,size=binom.sf(cut-1,N,p),power=binom.sf(cut-1,N,.995))
    save("phaseguard-power",[design])
    print(max(r["error"] for r in cap),tests[-1],rows[-1],design)


if __name__=="__main__":
    main()
