"""Single-use qubit code with an exact repeated two-tick receipt.
Amplitudes use a three-tick photon, and a returned reserve of five ticks.
"""
import numpy as np
from common import save
from commonstore import one_step


def err(x,y):
    e=float(np.max(np.abs(x-y)))
    assert e<1e-9, e
    return e


def lme(n,copies=1):
    """Bryan et al., Eqs. (2.10) and (2.11)."""
    z=np.zeros((2,n,n+1))
    for k in range(n):
        z[0,k,k]=np.sqrt((n-k)/(n*(n+1)))
        z[1,k,k+1]=np.sqrt((k+1)/(n*(n+1)))
    z=np.kron(z,np.eye(copies)/np.sqrt(copies))
    for j,m in enumerate(z.shape):
        Q=np.moveaxis(z,j,0).reshape(m,-1)
        err(Q@Q.T,np.eye(m)/m)
    return z


def factor(A):
    w,u=np.linalg.eigh(A)
    assert w.min()>-1.e-10
    return u[:,w>1.e-11]*np.sqrt(w[w>1.e-11])


def split(V):
    """The descending leg j=2. The reverse gives j=1."""
    _,a,b=V.shape
    assert b%2==0
    V=V*np.sqrt(.3)
    RB=V.transpose(0,2,1).reshape(2*b,a)
    RA=V.reshape(2*a,b)
    L=factor(np.eye(2*b)*(.8/(2*b))-RB@RB.T)
    H=factor(np.eye(2*a)*(.5/(2*a))-RA@RA.T)
    r=b//2
    ml,mh=a*L.shape[1],r*H.shape[1]
    T=np.zeros((2,2*a,b+r,max(ml,mh)+1))
    T[:,a:,:b,0]=V
    # Orthogonal labels in the opposite system allow the mode list to be reused.
    T[:,:a,:b,1:1+ml]=np.einsum('ibr,ak->iabkr',
                                    L.reshape(2,b,-1),np.eye(a)/np.sqrt(a)).reshape(2,a,b,ml)
    T[:,a:,b:,1:1+mh]=np.einsum('iar,bk->iabkr',
                                    H.reshape(2,a,-1),np.eye(r)/np.sqrt(r)).reshape(2,a,r,mh)
    return T


def wrap(copies):
    T=np.zeros((2,3*copies,3*copies,5))
    for i,(ea,a),(eb,b),m,z in one_step(2):
        for k in range(copies):
            T[i,(a+2*ea)*copies+k,(b+1-eb)*copies+k,m]=z/np.sqrt(copies)
    return T


def matrices(n,copies):
    V=lme(n,copies)
    _,a,b=V.shape
    T=split(V)
    reverse=T.transpose(0,2,1,3)[:,::-1,::-1,:]
    blocks=[wrap(b//2),reverse,T]
    dims=[(b//2,b),(a,a),(b,b//2)]
    levels=np.concatenate([np.repeat([j,j+3],ds) for j,ds in enumerate(dims)])
    rank=len(levels)
    m=max(t.shape[-1] for t in blocks)-1
    X=np.zeros((2,rank,rank,m+1))
    for j,T in enumerate(blocks):
        left=np.where(levels%3==(j-1)%3)[0]
        right=np.where(levels%3==j)[0]
        X[:,left[:,None],right[None,:],:T.shape[-1]]=T/np.sqrt(3)
    for _,a0,b0,mode in zip(*np.nonzero(X)):
        assert levels[b0]+2==levels[a0]+3*int(mode>0)
        assert 5-levels[b0]+3*int(mode>0)==5-levels[a0]+2
    # Infer the stationary reserve on both sides rather than enforcing it.
    ra=np.einsum("iabm,jcbm->iajc",X,X,optimize=True)
    rb=np.einsum("iabm,jacm->ibjc",X,X,optimize=True)
    w=np.einsum('ibib->b',rb)
    target=np.einsum('ij,ab->iajb',np.eye(2)/2,np.diag(w))
    defect=max(err(ra,target),err(rb,target),err(w.sum(),1))
    E=X.transpose(1,3,0,2)*np.sqrt(2/w)
    D=X*np.sqrt(2/w)[None,:,None,None]
    U=E.reshape(-1,2*rank)
    W=D.reshape(2*rank,-1)
    defect=max(defect,err(U.T@U,np.eye(2*rank)),err(W@W.T,np.eye(2*rank)))
    return X,E,D,w,levels,defect


def operate(E,D,state,sign=1):
    # state is a matrix of amplitudes on the two shares.
    z=E.copy()
    z[:,1:]*=sign
    return np.einsum("amib,bc,qrcm->qiar",z,state,D,optimize=True)


def trial(n,copies,rng):
    X,E,D,w,k,e=matrices(n,copies)
    G=np.diag(np.sqrt(w))
    ideal=np.einsum('qi,ar->qiar',np.eye(2),G)
    first=operate(E,D,G)
    e=max(e,err(first,ideal))
    for i in range(2):
        e=max(e,err(operate(E,D,first[i,i]),ideal))
    # Independent full reference input, directly using the pure tensor.
    oracle=X.reshape(2,len(w),-1)@D.reshape(2*len(w),-1).T
    e=max(e,err(oracle.reshape(2,len(w),2,len(w)).transpose(2,0,1,3),
                ideal/np.sqrt(2)))
    weight=(X**2).sum(axis=(0,1,2))
    p=weight[0]
    amp=np.vdot(ideal,operate(E,D,G,-1))/2
    shuffled=np.diag(np.sqrt(w)*np.exp(2j*np.pi*rng.random(len(w))))
    Fs=abs(np.vdot(ideal,operate(E,D,shuffled))/2)**2
    e=max(e,err(amp,2*p-1),err(p,1/3),err(weight[1:].sum(),2/3))
    assert Fs<1-1.e-6
    energies=[dict(n=n,copies=copies,k=j,rank=int((k==j).sum()),weight=w[k==j].sum(),
                   vacuum=np.sum(X[:,:,k==j,0]**2),
                   photon=np.sum(X[:,:,k==j,1:]**2)) for j in range(6)]
    return dict(n=n,copies=copies,rank=len(w),modes=len(weight)-1,empty=p,
                receipt=2/3,dephased=(1+abs(amp)**2)/2,shuffled=Fs,max_error=e),energies


def main():
    rng=np.random.default_rng(54015)
    scan=[]
    for a in range(1,15):
        for b in range(1,19):
            cap=min(.8*a/(2*b),.5*b/(2*a))
            scan.append(dict(a=a,b=b,cap=cap,feasible_by_rank=int(cap>=.3-1e-12)))
    data,levels=[],[]
    for n,copies in [(3,1),(5,1),(4,2),(3,2)]:
        ans,detail=trial(n,copies,rng)
        data.append(ans)
        levels.extend(detail)
    assert not any(t["feasible_by_rank"] for t in scan if t["b"]==t["a"])
    save("thirds-data",data)
    save("thirds-levels",levels)
    save("thirds-rank",scan)
    print(data[0])


if __name__=="__main__":
    main()
