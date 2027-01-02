"""Optimal joint recovery after an external number record, for exact sender circuits."""
import numpy as np
from common import save
from repaid import tables
from thirds import matrices
from levelcycle import build as level
from tetraflow import build as tetra


def close(x,y):
    assert np.max(abs(x-y))<1.e-9


def cycle(L,d=2):
    S,_=tables(L,d)
    X=np.zeros((d,L,L,d+1))
    for (j,i),(a,n,m) in S.items():
        X[i,a,j,(d if n==L else m if n==1 else 0)]=1/np.sqrt(L*d)
    return X,np.arange(L),np.array([0]+[1]*(d-1)+[L]),1


def direct():
    X=np.zeros((2,1,1,3))
    X[0,0,0,1]=X[1,0,0,2]=1/np.sqrt(2)
    return X,np.array([0]),np.array([0,1,1]),1


def examples():
    yield "direct",direct()
    for L in [2,3,5,8,13]:
        yield "54M-"+str(L),cycle(L)
    O,_,_,_,levels,_=matrices(3,1)
    for code,T,k in [("54O",O,levels),("54P",*level()),("54Q",*tetra())]:
        yield code,(T,k,np.r_[0,np.full(T.shape[-1]-1,3)],2)


def gram(T):
    d,n=T.shape[:2]
    X=T.reshape(d*n,-1)
    Q=X@X.conj().T
    r=Q.diagonal().real.copy()
    close(Q,np.diag(r))
    close(r.reshape(d,n),r[:n][None,:])
    close(r.sum(),1)
    assert min(r)>0
    return r


def recovery(name,T,k,n,w,detail):
    d,N=T.shape[:2]
    r=gram(T)
    total=fixed=coarse=0.
    p0=f0=0.
    for j in sorted(set(n)):
        H=T[:,:,:,n==j].reshape(d*N,-1)
        prob=np.linalg.norm(H)**2
        if prob<1.e-14:
            continue
        # Positive square root on each block. Equivalent to the full formula.
        X=np.sqrt(r[:,None])*H
        amplitudes=[]
        polar=[]
        old=[]
        path=[]
        for a in sorted(set(k)):
            rows=np.tile(k==a,d)
            cols=np.repeat(k==a+j-w,int(sum(n==j)))
            Q=X[rows][:,cols]
            A=H[rows][:,cols]
            if (~cols).any():
                close(X[rows][:,~cols],0.)
            if not len(Q.T):
                continue
            lam=np.linalg.eigvalsh(Q@Q.conj().T)
            assert min(lam)>-1.e-12
            amplitudes.append(np.sqrt(lam[lam>1.e-13]).sum())
            # Independently implement the polar operation. Zero singular
            # values map to a failure flag in a separate auxiliary space.
            u,s,v=np.linalg.svd(Q,full_matrices=False)
            D=(u*(s>1.e-12))@v
            assert np.linalg.svd(D,compute_uv=False)[0]<=1+1.e-9
            state=A@D.T
            polar.append(np.sum(np.sqrt(r[rows])*np.diag(state)))
            old.append(np.linalg.norm(A)**2)
            path.append(np.sqrt(r[rows].sum())*np.linalg.norm(A))
        F=sum(amplitudes)**2
        close(F,sum(polar)**2)
        close(sum(old),prob)
        envelope=sum(path)**2
        assert prob**2<=F+1.e-9 and F<=envelope+1.e-9 and envelope<=prob+1.e-9
        if j==0:
            f0,p0=F,prob
        fixed+=prob**2
        total+=F
        coarse+=envelope
        detail.append(dict(code=name,energy=j,probability=prob,old=prob**2,corrected=F,
                           path_ceiling=envelope))
    assert f0<=1/d**2+1.e-9 and total<=1-p0+f0+1.e-9
    if name.startswith("54M") or name=="direct":
        close(fixed,total)
    return dict(code=name,vacuum=p0,unchanged=fixed,corrected=total,
                energy_ceiling=coarse,logical_ceiling=min(1,1-p0+1/d**2))


def main():
    details=[]
    results=[recovery(key,*args,details) for key,args in examples()]
    save("numberprint-data",results)
    save("numberprint-branches",details)
    print(results[-1])


if __name__=="__main__":
    main()
