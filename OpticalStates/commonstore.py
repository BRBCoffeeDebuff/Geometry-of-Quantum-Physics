"""Shared sharp energy. Check decoupling on both sides and actual decoding."""
import numpy as np
from scipy.linalg import null_space
from common import save


def one_step(d):
    # Reference R and internal sender and receiver indices a,b.
    C=np.zeros((2*d,d,d,d))
    for i in range(d):
        for j in range(d):
            C[j,i,i,j]=1
            C[d+j,i,j,i]=1
    K=null_space(C.reshape(2*d,-1))
    assert K.shape[1]==d**3-2*d
    p=1/(1+d*d)
    out=[]
    # Tuple: logical component, residual A, receiver B, mode, amplitude.
    for i in range(d):
        out.extend([(i,(0,i),(1,0),0,np.sqrt(p/d)),
                    (i,(1,0),(0,i),0,np.sqrt(p/d))])
    y=K.reshape(d,d,d,-1)*np.sqrt((1-2*p)/K.shape[1])
    for i,a,b,j in zip(*np.nonzero(abs(y)>1.e-14)):
        out.append((i,(0,a),(0,b),j+1,y[i,a,b,j]))
    return out


def bulk(d,L):
    # Initial labels (k,r), equally likely. Nonzero mode means one photon.
    out=[]
    for k in range(1,L+1):
        for r in range(d):
            for i in range(d):
                if i==r and k<L:
                    a,j=(k,r),0
                elif i==r:
                    a,j=(k-1,d),d+i
                elif k==1:
                    a,j=(0,0),r*(d-1)+(i-r)%d
                else:
                    a,j=(k-1,r),(i-r)%d
                out.append((i,a,(L-k,r),j,1/(d*np.sqrt(L))))
    return out


def check(d,L,out,kind):
    A=sorted({a for _,a,_,_,_ in out})
    B=sorted({b for _,_,b,_,_ in out})
    m=max(t[3] for t in out)
    T=np.zeros((d,len(A),len(B),m+1))
    for i,a,b,j,z in out:
        assert a[0]+b[0]+int(j>0)==L
        T[i,A.index(a),B.index(b),j]+=z
    assert abs(np.linalg.norm(T)-1)<1e-10
    eye=np.eye(d)/d
    # RB is the initial encoder test, RA is the final decoder test.
    RA=np.einsum("iabm,jcbm->iajc",T,T,optimize=True)
    RB=np.einsum("iabm,jacm->ibjc",T,T,optimize=True)
    pB=np.einsum("ibib->b",RB)
    qA=np.einsum("iaia->a",RA)
    assert np.max(abs(RA-np.einsum("ij,ac->iajc",eye,np.diag(qA))))<1e-9
    assert np.max(abs(RB-np.einsum("ij,bc->ibjc",eye,np.diag(pB))))<1e-9
    # Rebuild an encoder from the RB factorization and propagate an input pair.
    enc=T.transpose(1,3,0,2)/np.sqrt(pB/d)
    enc=enc.reshape(-1,d*len(B))
    assert np.max(abs(enc.T@enc-np.eye(d*len(B))))<1e-9
    joint=enc.reshape(len(A),m+1,d,len(B))*np.sqrt(pB/d)
    W=joint.transpose(2,0,3,1).reshape(d,len(A),-1)
    # Decoder bras on the occupied support, orthogonal remainder flags failure.
    D=W/np.sqrt(qA[None,:,None]/d)
    def overlap(X):
        return np.sum(np.einsum("iaz,icz->ac",D,X,optimize=True)**2)/d
    F=overlap(W)
    assert abs(F-1)<1e-9
    # Dephase by initial source energy, keeping the same energy populations.
    energies=np.repeat([L-b[0] for b in B],m+1)
    damaged=sum(overlap(W*(energies==k)) for k in range(L+1))
    p=np.bincount([L-b[0] for b in B],weights=pB,minlength=L+1)
    q=np.bincount([a[0] for a in A],weights=qA,minlength=L+1)
    v=np.bincount([a[0] for a in A],weights=(T[:,:,:,0]**2).sum(axis=(0,2)),minlength=L+1)
    bound=np.sqrt(p*q)/d
    assert np.max(v-bound)<1e-9
    mean=(T[:,:,:,1:]**2).sum()
    assert abs(mean-np.arange(L+1)@(p-q))<1e-9
    floor=(d**2-np.sqrt(d**2-(d**2-1)/L**2))/(d**2+1/L**2)
    assert floor<=mean+1e-9
    if kind=="edge":
        assert abs(mean-floor)<1e-9
    else:
        assert abs(mean-(1-(L-1)/(d*L)))<1e-9
    return (dict(d=d,L=L,model=kind,modes=m,source_rank=len(B),mean=mean,
                 vacuum=v.sum(),floor=floor,overlap=F,dephased=damaged),
            [dict(d=d,L=L,model=kind,k=k,initial=p[k],residual=q[k],
                  vacuum=v[k],ceiling=bound[k]) for k in range(L+1)])


def main():
    rows=[]
    levels=[]
    for d in [2,3,4]:
        for L in [1,2,3,5,8,13,32]:
            if L==1:
                ans,detail=check(d,L,one_step(d),"edge")
            else:
                ans,detail=check(d,L,bulk(d,L),"chain")
            rows.append(ans)
            levels.extend(detail)
    # Reproduce both discarded top-mode collisions at d=L=2.
    for label in (1,2):
        bad=[(i,a,b,label if a==(1,2) and i==0 else j,z)
             for i,a,b,j,z in bulk(2,2)]
        # label 1 collides with a regular output. Label 2 is the corrected
        # value, so instead shift the regular photon to label 2 as in v2.
        if label==2:
            bad=[(i,a,b,2 if a==(1,0) and j==1 else j,z) for i,a,b,j,z in bad]
        try:
            check(2,2,bad,"chain")
        except AssertionError:
            continue
        raise RuntimeError("mode collision not detected")
    print(rows[0],rows[4])
    save("commonstore-data",rows)
    save("commonstore-levels",levels)


if __name__=="__main__":
    main()
