"""A stationary register for a prescribed sequence of identical visits."""
import numpy as np
from scipy.linalg import expm
from common import save


def root(a):
    x,U=np.linalg.eigh(a)
    assert x[0]>-1e-12
    return (U*np.sqrt(np.maximum(x,0)))@U.conj().T


def run(n,r,kind,payment):
    a=n**(-.5)
    chi=np.array([np.sqrt(1-a*a),a])
    nu=.0 if kind=="blind" else .75
    split=float(kind=="split")
    freq=2*np.pi*n
    visits=r*n
    t=np.arange(visits+1)/visits
    k=np.arange(visits)%r
    err=comm=forbidden=0.
    paths=[]
    vote=0.
    for s in [1,-1]:
        D=np.array([[1,s*nu],[s*nu,1.]])
        H=np.array([[0,-.5j*s*nu],[.5j*s*nu,freq]])+nu/2*np.eye(2)
        M=D/2+1j*H
        K=expm(-M/visits)
        A=np.diag([8.,8.+split])
        forbidden=max(forbidden,np.linalg.norm(A@K-K@A))
        rho=np.outer(chi,chi)
        if split:
            rho=np.diag(chi**2)
            K=np.diag(np.exp(-np.array([.25,1.75])/(2*visits)))
            if s<0:
                K=K[::-1,::-1]
        I=np.eye(2)
        U=np.block([[K,-root(I-K@K.conj().T)],[root(I-K.conj().T@K),K.conj().T]])
        # Sector order is active with blank, spent with new mark.
        local=np.diag([8.,8.+split,8.-payment,8.+split-payment])
        cell=np.diag([0,0,payment,payment])
        B=local+cell
        comm=max(comm,np.linalg.norm(U@B-B@U))
        err=max(err,np.linalg.norm(U.conj().T@U-np.eye(4)))
        g=[]
        for j in k:
            out=U[:,:2]@rho@U[:,:2].conj().T
            g.append(np.trace(out[2:,2:]).real)
            rho=out[:2,:2]
        g=np.array(g)
        paths.append(g)
        if not split:
            z=-np.expm1(-1j*freq*t)/(1j*freq)
            survival=np.exp(-t)*(abs(chi[0]-s*nu*a*z)**2+a*a)
        else:
            rates=np.array([.25,1.75])[::s]
            survival=(chi**2)@np.exp(-np.outer(rates,t))
        err=max(err,max(abs(g+np.diff(survival))),abs(sum(g)+np.trace(rho).real-1))
        qtr=4*k//r
        mask=np.array([0,-1,0,1]) if s==1 else np.array([-1,0,1,0])
        vote+=mask[qtr]@g/2
    q=np.sum(paths)/2
    tally=np.r_[1-q,np.ravel(paths)/2]
    entropy=-tally@np.log(tally)
    tv=np.sum(abs(paths[0]-paths[1]))/4
    assert err<1.e-9 and comm<1.e-9
    if split:
        assert vote<=1.e-10 and forbidden>1.e-8
    return dict(n=n,r=r,model=kind,payment=payment,declared=q,mean_gain=q*payment,
                score=vote,TV=tv,entropy=entropy,charge_error=comm,
                unsplit_commutator_if_applied=forbidden,identity=err)


R=[run(n,r,k,p) for n in (4,16,32) for r in (4,16,64)
   for k in ("directed","blind","split") for p in (0.,1.,6.)]
save("markcell-data",R)
print(len(R),max(r["identity"] for r in R))
for x in R:
    if x["n"]==16 and x["payment"]==1 and x["r"]==64:
        print(x)
