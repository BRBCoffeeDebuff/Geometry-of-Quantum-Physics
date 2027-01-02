"""Sharp vacuum and variance controls for a nondegenerate coherent store."""
import numpy as np
from scipy.optimize import linprog
from common import save


def relaxed(L):
    # Variables: p_1,...,p_L and twice vacuum probabilities at b=1,...,L-1.
    A=[]
    for i in range(L-1):
        for j in (i,i+1):
            a=np.zeros(2*L-1)
            a[L+i],a[j]=1,-1
            A.append(a)
    result=linprog(np.r_[np.zeros(L),-np.ones(L-1)/2],A_ub=A,b_ub=np.zeros(len(A)),
                   A_eq=[np.r_[np.ones(L),np.zeros(L-1)]],b_eq=[1.],method="highs")
    assert result.success and max(abs(result.x[:L]-1/L))<1e-8
    return -result.fun


def encoder(L):
    # Optical basis v, a, b, c. c has L photons. Axes are initial energy,
    # residual energy, optical state, logical input. Known phases chosen positive.
    A=np.zeros((L,L,4,2))
    for k in range(1,L+1):
        if k<L:
            A[k-1,k,0,0]=1
        else:
            A[k-1,0,3,0]=1
        A[k-1,k-1,1 if k==1 else 2,1]=1
    n=np.array([0,1,1,L])
    for k,b,i,j in zip(*np.nonzero(A)):
        assert b+n[i]==k+1
    assert np.allclose(A.reshape(L,-1,2).transpose(0,2,1)@A.reshape(L,-1,2),np.eye(2))
    return A,n


def verify(A,n):
    # Recombine the two disjoint optical subspaces without resolving their number.
    L=len(A)
    T=A.sum(axis=0)/np.sqrt(L)
    gram=np.einsum("bdi,cde->bcie",T,T)
    sigma=np.trace(gram,axis1=-2,axis2=-1)/2
    assert np.max(abs(gram-np.einsum("bc,ie->bcie",sigma,np.eye(2))))<1e-10
    assert np.max(abs(np.diag(sigma)-1/L))<1e-10
    decoder=[np.eye(4)[[0,2]],np.eye(4)[[3,1]]]
    F=sum(np.trace(D@B)**2 for D in decoder for B in T)/4
    no_phase=sum(np.trace(D@B)**2 for D in decoder for blocks in A for B in blocks)/(4*L)
    assert abs(F-1)<1e-10 and abs(no_phase-.5)<1e-10
    q=(T**2).sum(axis=(0,2))/2
    assert abs(q@n-1)<1e-10
    return q,F,no_phase,np.linalg.eigvalsh(sigma)[-1]


def main():
    scan=[]
    distributions=[]
    for L in range(2,65):
        A,n=encoder(L)
        q,F,broken,largest=verify(A,n)
        r=relaxed(L)
        var=q@((n-1)**2)
        assert abs(q[0]-r)<1e-8 and abs(var-(L-1)/2)<1e-9
        scan.append(dict(L=L,vacuum=q[0],relaxation=r,one=q[1]+q[2],burst=q[3],
                         variance=var,Bell=F,dephased=broken,largest_store_eigenvalue=largest))
        if L in (2,3,4,5,8,13,32):
            for k,b,i,j in zip(*np.nonzero(A)):
                distributions.append(dict(L=L,k=k+1,b=b,input=j,number=n[i],path="vabc"[i],probability=1/(2*L)))
    save("vacuumcap-data",scan)
    save("vacuumcap-events",distributions)
    # Broken degeneracy control: two orthogonal isometries at the SAME
    # residual energy, with their vacuum projections pointing in different directions.
    T=np.zeros((2,4,2))
    T[0,:,0]=[.5,.5,0,0]
    T[0,2,1]=1/np.sqrt(2)
    T[1,:,1]=[.5,-.5,0,0]
    T[1,3,0]=1/np.sqrt(2)
    assert np.allclose(np.einsum("bdi,cde->bcie",T,T),np.einsum("bc,ie->bcie",np.eye(2)/2,np.eye(2)))
    low=T[:,0,:].T@T[:,0,:]
    high=np.einsum("bdi,bde->ie",T[:,1:],T[:,1:])
    assert np.allclose(low,np.eye(2)/4) and np.allclose(high,3*np.eye(2)/4)
    save("vacuumcap-extra",[dict(b=1,micro=i,number=int(n!=0),optical=n,logic=j,
                                  amplitude=T[i,n,j]) for i,n,j in zip(*np.nonzero(T))])
    print("L=8",scan[6],"degenerate mean",np.trace(high)/2)


if __name__=="__main__":
    main()
