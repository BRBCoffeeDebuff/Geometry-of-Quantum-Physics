"""Two modes from overlapping triplet marginals. The first two energy
labels are one-dimensional; each of the middle three is two-dimensional.
"""
from itertools import product,combinations
import numpy as np
from scipy.optimize import linprog
from levelcycle import build as earlier
from common import save


def check(x,y):
    e=float(np.max(abs(x-y)))
    assert e<1e-9,e
    return e


def state():
    A=np.zeros((2,2,2,2))
    A[0,0,0,0]=1/np.sqrt(3)
    for j in range(4):
        z=[1]*4
        z[j]=0
        A[tuple(z)]=1/np.sqrt(6)
    swap=np.eye(4)[[0,2,1,3]]
    for i,j in combinations(range(4),2):
        M=np.moveaxis(A,(i,j),(0,1)).reshape(4,4)
        check(M@M.T,(np.eye(4)+swap)/6)
    return A


def build():
    levels=np.repeat(np.arange(7),[1,1,2,2,2,1,1])
    groups=[np.where(levels==k)[0] for k in range(7)]
    T=np.zeros((2,len(levels),len(levels),3))
    for i in range(2):
        for j in (0,1):
            T[i,groups[j+2][1-i],groups[j][0],0]=(-1)**i/np.sqrt(2)
            T[i,groups[6-j][0],groups[4-j][1-i],0]=(-1)**i/np.sqrt(2)
        T[i,groups[4][i],groups[2][i],0]=1
        T[i,groups[0][0],groups[1][0],1+i]=1/np.sqrt(2)
        T[i,groups[5][0],groups[6][0],1+i]=1/np.sqrt(2)
        T[i,groups[1][0],groups[2][1-i],1+i]=1
        T[i,groups[4][1-i],groups[5][0],1+i]=1
    for j in (3,4):
        T[:,groups[j-1][:,None],groups[j][None,:],1:]=np.sqrt(3)*state()
    return T/np.sqrt(18),levels


def verify(T,k):
    n=len(k)
    p=np.array([1,2,4,4,4,2,1])/18
    w=p[k]/np.bincount(k)[k]
    A=np.einsum("iabm,jcbm->iajc",T,T)
    B=np.einsum("iabm,jacm->ibjc",T,T)
    C=np.einsum("ij,ab->iajb",np.eye(2)/2,np.diag(w))
    check(A,C)
    check(B,C)
    entries=[]
    for i,a,b,m in zip(*np.nonzero(T)):
        assert k[b]+2==k[a]+3*int(m>0)
        assert 6-k[b]+3*int(m>0)==6-k[a]+2
        entries.append(dict(i=i,a=a,b=b,m=m,k_in=k[b],k_out=k[a],coefficient=T[i,a,b,m]))
    for l in range(7):
        for h in range(7):
            z=T[:,k==l][:,:,k==h].reshape(2,-1)
            check(z@z.T,np.linalg.norm(z)**2*np.eye(2)/2)
    E=T.transpose(1,3,0,2)*np.sqrt(2/w)
    D=T*np.sqrt(2/w)[None,:,None,None]
    U=E.reshape(-1,2*n)
    V=D.reshape(2*n,-1)
    check(U.T@U,np.eye(2*n))
    check(V@V.T,np.eye(2*n))
    return E,D,np.diag(np.sqrt(w)),entries


def repeated(E,D,G,uses,rng):
    # Reference dimension three. All input qubits are prepared together.
    size=2**uses
    psi=rng.normal(size=(3,size))+1j*rng.normal(size=(3,size))
    psi/=np.linalg.norm(psi)
    Z=np.einsum("ij,ab->ijab",psi,G)
    n=len(G)
    for _ in range(uses):
        # Read first bit, append the output bit at the end. One full circuit
        # of the queue restores the original bit order.
        Z=np.einsum("amib,rijbc,qscm->rjqas",E,Z.reshape(3,2,-1,n,n),D,optimize=True)
        Z=Z.reshape(3,size,n,n)
    return check(Z,np.einsum("ij,ab->ijab",psi,G))


def ranks(g):
    """Rows and columns of the classical transportation table plus
    a separate test when an edge has only one direction at both ends."""
    K=len(g)-1
    v=np.eye(K)[:-1]
    p=[sum(v[max(0,i-2):i+1],start=np.zeros(K)) for i in range(K+1)]
    C=[]
    for j in range(K-1):
        C.extend([2*v[j]*g[j]-p[j]*g[j+2],2*v[j]*g[j+2]-p[j+2]*g[j]])
        if g[j]==g[j+2]==1:
            C.append(v[j])
    for t in p:
        z=-t
        z[-1]=1
        C.append(z)
    a=linprog(-np.eye(K)[-1],A_ub=C,b_ub=np.zeros(len(C)),
              A_eq=[v.sum(axis=0)],b_eq=[1],method="highs")
    assert a.status in [0,2]
    return a.success and -a.fun>1.e-8


def graph(K,allowed):
    edges=[(b,a) for b in range(K+1) for a in range(K+1) if b+2-a in allowed]
    incidence=np.zeros((2*K+2,len(edges)))
    for j,(b,a) in enumerate(edges):
        incidence[b,j]=incidence[K+1+a,j]=1
    return len(edges)-np.linalg.matrix_rank(incidence)


def main():
    rng=np.random.default_rng(54017)
    T,k=build()
    E,D,G,entries=verify(T,k)
    data=[]
    for uses in (1,2,3,4,7,9):
        err=repeated(E,D,G,uses,rng)
        data.append(dict(uses=uses,max_error=err,labels=len(k),occupied_modes=T.shape[-1]-1))
    old=earlier()[0]
    controls=[]
    for name,Z in [("54P",old),("54Q",T)]:
        w=(Z**2).sum(axis=(0,1,2))
        check(w[0],1/3)
        check(w[1:].sum(),2/3)
        w=np.pad(w,(0,4-len(w)))
        for j in (1,2,3):
            sign=Z.copy()
            if j<Z.shape[-1]:
                sign[:,:,:,j]*=-1
            target=np.vdot(Z,sign)**2
            check(target,(1-2*w[j])**2)
            controls.append(dict(model=name,phase_flipped=j,port=w[j],joint=target))
    scan=[]
    for K in range(2,13):
        cases=[(1,)+r+(1,) for r in product([1,2],repeat=K-1)] if K<=8 else [(1,)+(2,)*(K-1)+(1,)]
        good=[g for g in cases if ranks(g)]
        dim=graph(K,{0,3})
        assert dim==0
        scan.append(dict(K=K,cases=len(cases),passing=len(good),minimum=min(map(sum,good),default=0),
                         two_edge_nullity=dim,extra_photon_nullity=graph(K,{0,3,6})))
    assert not ranks([1,1,2,1,2,1,1]) and ranks([1,1,2,2,2,1,1])
    save("tetraflow-data",data)
    save("tetraflow-ranks",scan)
    save("tetraflow-entries",entries)
    save("tetraflow-controls",controls)
    print(data[-1],controls[2],controls[-1],scan[4])


if __name__=="__main__":
    main()
