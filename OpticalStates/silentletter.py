"""Reversible light channel with a degenerate source. No selected trials."""
import numpy as np
from scipy.linalg import null_space
from common import save


def close(a,b):
    assert np.max(abs(a-b)) < 1.e-9


def complete(T):
    # Complete the occupied columns and check both sides of unitarity.
    U=np.column_stack((T,null_space(T.conj().T)))
    close(U.conj().T@U,np.eye(len(U)))
    close(U@U.conj().T,np.eye(len(U)))
    return U


def run(d):
    # Columns logical i and internal index r. Rows Bell labels (shift,phase).
    M=d*d
    W=np.zeros((M,d,d),complex)
    for s in range(d):
        for t in range(d):
            for i in range(d):
                W[s*d+t,i,(i+s)%d]=np.exp(2j*np.pi*i*t/d)/np.sqrt(d)
    W=W.reshape(M,M)
    close(W@W.conj().T,np.eye(M))
    V=W.reshape(M,d,d).transpose(2,0,1)/np.sqrt(d)
    # Determine source amplitudes from the actual energy projections.
    states=[]
    for block in [V[:,:1,:],V[:,1:,:]]:
        A=block.reshape(-1,d)
        p=(np.linalg.norm(A)**2/d)
        close(A.conj().T@A,p*np.eye(d))
        U=complete(A/np.sqrt(p))
        states.append(np.sqrt(p)*U[:,:d].reshape(block.shape))
    T=np.concatenate(states,axis=1)
    close(T,V)
    # Include an explicit Bell reference j. Unobserved battery r.
    pair=np.einsum('roi,ij->roj',T,np.eye(d)/np.sqrt(d))
    close(np.einsum('roj,soj->rs',pair,pair.conj()),np.eye(d)/d)
    close(np.einsum('roj,sok->rjsk',pair,pair.conj()).reshape(M,M),np.eye(M)/M)
    prob=np.sum(abs(pair)**2,axis=(0,2))
    close(prob,np.ones(M)/M)
    returned=pair[:,0,:]/np.sqrt(prob[0])
    close(returned,np.eye(d)/np.sqrt(d))
    def fidelity(amp):
        recovered=np.einsum('io,roj->rij',W.conj().T,amp).reshape(d,d,d,d)
        return float(np.linalg.norm(np.einsum('risi->rs',recovered))**2/d)
    zero=pair.copy()
    zero[:,1:,:]=0
    F=fidelity(pair)
    broken=fidelity(zero)+fidelity(pair-zero)
    close(F,1)
    close(broken,1-2/M+2/M**2)
    return dict(d=d,modes=M-1,vacuum=prob[0],mean=prob[1:].sum(),Bell=F,
                counted_Bell=broken,source_Bell_given_zero=abs(np.trace(returned))**2/d)


def random_geometry(rng,d,r,h):
    # Vacuum projected on orthogonal ranges, with h additional directions.
    # Any row of a unitary is feasible. Normalize complex Gaussians.
    n=256
    Z=rng.normal(size=(n,r*d+h))+1j*rng.normal(size=(n,r*d+h))
    Z/=np.linalg.norm(Z,axis=1)[:,None]
    q=rng.dirichlet(np.full(r,.6),n)
    H=Z[:,:r*d].reshape(n,d,r)*np.sqrt(q[:,None,:])
    A=H@H.conj().transpose(0,2,1)
    spec=np.linalg.eigvalsh(A)
    weak=spec[:,0].max()
    tr=np.sqrt(np.maximum(0,spec)).sum(axis=1).max()
    s=np.linalg.svd(H,compute_uv=False).sum(axis=1)
    assert s.max()<=1+1e-10 and weak<=(0 if r<d else 1/d**2)+1e-10
    # Compare eigenvalue and SVD calculations via the squared singular values,
    # avoiding loss of precision when r<d.
    if r>=d:
        assert abs(s.max()-tr)<1e-8
    return dict(d=d,rank=r,extra=h,trials=n,max_minimum=weak,max_sum_singular=s.max())


def main():
    rng=np.random.default_rng(54010)
    data=[run(d) for d in range(2,8)]
    check=[random_geometry(rng,d,r,h) for d in range(2,8)
           for r in [1,d-1,d,d+1,d+3] if not (r==1 and d==2) for h in [0,3]]
    check.extend(random_geometry(rng,2,1,h) for h in [0,3])
    save("silentletter-data",data)
    save("silentletter-geometry",check)
    print(data[0],sum(x["trials"] for x in check),"vacuum tests")


if __name__=="__main__":
    main()
