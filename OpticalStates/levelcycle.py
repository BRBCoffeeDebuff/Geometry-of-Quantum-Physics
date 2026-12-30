"""Three optical modes, two internal states per interior level, three ticks per photon."""
from itertools import product
import numpy as np
from scipy.optimize import linprog
from common import save


def close(A,B):
    e=float(np.max(abs(A-B)))
    assert e<1e-9,e
    return e


def necessary(g):
    """LP with unit sum of vacuum fluxes. Last variable is minimum level mass."""
    K=len(g)-1
    V=np.eye(K)[:-1]
    P=np.array([V[max(0,k-2):k+1].sum(axis=0) for k in range(K+1)])
    C=[]
    for k in range(K-1):
        C.extend([2*g[k]*V[k]-g[k+2]*P[k],
                  2*g[k+2]*V[k]-g[k]*P[k+2]])
    for row in -P:
        row[-1]=1
        C.append(row)
    ans=linprog(-np.eye(K)[-1],A_ub=C,b_ub=np.zeros(len(C)),
                A_eq=[V.sum(axis=0)],b_eq=[1],method="highs")
    assert ans.status in (0,2)
    return ans.success and -ans.fun>1.e-8


def shifts():
    rows=[]
    for K in range(2,13):
        masks=[(1,)+r+(1,) for r in product([1,2],repeat=K-1)]
        # Exhaust small widths, then use the full double interior as a control.
        trials=masks if K<=8 else [masks[-1]]
        choices=[g for g in trials if necessary(g)]
        rows.append(dict(K=K,tested=len(trials),pass_count=len(choices),
                         least_rank=min(map(sum,choices),default=0),
                         example="r"+"".join(map(str,min(choices,key=sum))) if choices else "none"))
    return rows


def build(broken=False):
    g=[1,2,2,2,2,2,1]
    k=np.repeat(np.arange(7),g)
    parts=[np.where(k==j)[0] for j in range(7)]
    T=np.zeros((2,len(k),len(k),4))
    # Vacuum at the five upward moves. Basis indices start at zero.
    for i in range(2):
        T[i,parts[2][i],parts[0][0],0]=1/np.sqrt(2)
        T[i,parts[6][0],parts[4][i],0]=1/np.sqrt(2)
        for j,v in [(1,1),(2,2),(3,1)]:
            T[i,parts[j+2][i],parts[j][i],0]=np.sqrt(v/2)
    # Downward moves, with the upper three determined by reflection.
    X=np.zeros((2,1,2,3))
    Y=np.zeros((2,2,2,3))
    Z=np.zeros_like(Y)
    for i in range(2):
        X[i,0,1-i,i]=1/np.sqrt(2)
        for a in range(2):
            Y[i,a,1-i,i^a]=1/np.sqrt(2)
    Z[0,1]=[[0,0,.5],[np.sqrt(.75),0,0]]
    Z[1,0]=[[0,np.sqrt(.75),0],[0,0,.5]]
    Z[0,0]=np.eye(2,3)/2
    Z[1,1]=Z[0,0]*(1 if broken else -1)
    for j,H in enumerate([X,Y,Z],1):
        T[:,parts[j-1][:,None],parts[j][None,:],1:]=H
        T[:,parts[6-j][:,None],parts[7-j][None,:],1:]=H.transpose(0,2,1,3)
    return T/np.sqrt(18),k


def marginals(T):
    return (np.einsum('iabm,jcbm->iajc',T,T),np.einsum('iabm,jacm->ibjc',T,T))


def main():
    T,k=build()
    N=len(k)
    ra,rb=marginals(T)
    w=np.einsum("iaia->a",ra)
    C=np.einsum('ij,ab->iajb',np.eye(2)/2,np.diag(w))
    err=max(close(ra,C),close(rb,C),close(w.sum(),1))
    bad,_=build(True)
    B1,B2=marginals(bad)
    defect=max(np.max(abs(B1-C)),np.max(abs(B2-C)))
    assert defect>.01
    close(abs(bad),abs(T))
    paths=[]
    for i,a,b,m in zip(*np.nonzero(T)):
        assert k[b]+2==k[a]+3*int(m>0)
        assert 6-k[b]+3*int(m>0)==6-k[a]+2
        paths.append(dict(input=i,source_index=b,residual_index=a,level_in=k[b],
                          level_out=k[a],mode=m,amplitude=T[i,a,b,m]))
    P=(T**2).sum(axis=(0,3))
    G=np.zeros((7,7))
    for a in range(N):
        for b in range(N):
            G[k[b],k[a]]+=P[a,b]
    p=G.sum(axis=1)
    M=G/p[:,None]
    steady=np.linalg.lstsq(np.vstack([M.T-np.eye(7),np.ones(7)]),np.r_[np.zeros(7),1],rcond=None)[0]
    close(p,steady)
    close(p,np.array([1,2,4,4,4,2,1])/18)
    E=T.transpose(1,3,0,2)*np.sqrt(2/w)
    D=T*np.sqrt(2/w)[None,:,None,None]
    U=E.reshape(-1,2*N)
    V=D.reshape(2*N,-1)
    close(U.T@U,np.eye(2*N))
    close(V@V.T,np.eye(2*N))
    data=[]
    initial=np.diag(np.sqrt(w))
    for angle in np.arange(17)*2*np.pi/17:
        wave=E.astype(complex)
        wave[:,1:]*=np.exp(1j*angle)
        out=np.einsum("amib,bc,qrcm->qiar",wave,initial,D,optimize=True)
        A=np.einsum("iiar,ar->",out,initial)/2
        exact=(1+2*np.exp(1j*angle))/3
        close(A,exact)
        data.append(dict(phase=angle,target=abs(A)**2,analytic=abs(exact)**2,
                         branch_defect=defect,gram_error=err))
    close(np.mean([x["target"] for x in data]),5/9)
    # Retain all previous logical registers and their references on each use.
    state=initial[None,None,:,:]
    for n in range(1,5):
        state=np.einsum("amib,xybc,qrcm->xqyiar",E,state,D,optimize=True)
        state=state.reshape(2**n,2**n,N,N)/np.sqrt(2)
        close(state,np.einsum("ij,ar->ijar",np.eye(2**n)/np.sqrt(2**n),initial))
    scan=shifts()
    save("levelcycle-data",data)
    save("levelcycle-flows",[dict(k=j,p=p[j],vacuum=G[j,j+2] if j<5 else 0.,
                                  photon=G[j,j-1] if j>0 else 0.,stationary=steady[j]) for j in range(7)])
    save("levelcycle-entries",paths)
    save("levelcycle-scan",scan)
    print(err,defect,scan[4],len(paths))


if __name__=="__main__":
    main()
