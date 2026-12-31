"""First dates in fixed subspaces. Cost here is launch mean phase h<G>."""
import numpy as np
from common import save


def law(N,q,kind):
    t=np.arange(N+1)/N
    if kind=="exponential":
        return q*(-np.expm1(-t))/(-np.expm1(-1.))
    if kind=="uniform":
        return q*t
    if kind=="last":
        return np.r_[np.zeros(N),q]
    raise ValueError(kind)


def bounds(N,q,kind):
    Q=law(N,q,kind)
    m=np.arange(1,N+2)
    d=Q[::-1]
    k=(m+1)//2
    Z=k*(2.*k*k+1)/3
    # Shifted fourth-power kernel, and a separate nonnegative degree-one test.
    lower=np.maximum(np.where(m>=2,d,0.),np.pi*d-(4*np.pi/3)*Z**(-.25))
    upper=np.pi*q*N/(N+1)
    assert lower.max()<=upper+1.e-10
    return dict(N=N,q=q,kind=kind,lower=lower.max(),best_m=m[lower.argmax()],
                upper=upper,coefficient=np.pi*q)


def check(N,q,kind):
    Q=law(N,q,kind)
    p=np.diff(Q)
    C=N+1
    # Cyclic clock advanced by the exponential of its folded generator.
    j=np.arange(C)
    W=np.exp(2j*np.pi*np.outer(j,j)/C)/np.sqrt(C)
    spectrum=2*np.pi*j/C
    U=(W*np.exp(-1j*spectrum))@W.conj().T
    hG=(W*spectrum)@W.conj().T
    X=np.zeros((N,C),complex)
    X[:,0]=np.sqrt(p)
    dark=np.sqrt(1-q)
    live=[]
    orbit=[]
    err=abs(q*hG[0,0]-np.pi*q*N/C)
    read=np.where(j[None,:]>=(j[1:,None]),j[1:,None],0)
    for k in range(C):
        y=np.r_[dark,X.ravel()]
        orbit.append(y)
        live.append(np.r_[dark,(X*(read==0)).ravel()])
        hist=np.bincount(read.ravel(),weights=(abs(X)**2).ravel(),minlength=C)
        hist[0]+=dark**2
        target=np.r_[1-Q[k],np.where(j[1:]<=k,p,0)]
        err=max(err,max(abs(hist-target)))
        X=X@U.T
    A=np.array(orbit).T
    L=np.array(live).T
    T=A.conj().T@A
    B=L.conj().T@L
    err=max(err,np.max(abs(B-T+np.diag(Q))))
    # Compare a scalar age clock with the same exponential probability law.
    age=0.
    if kind=="exponential" and abs(q+np.exp(-1)-1)<1.e-9:
        moments=np.exp(-abs(j[:,None]-j[None,:])/(2*N))
        age=np.linalg.eigvalsh(moments-np.diag(Q))[0]
        if N>=4:
            assert age<0.
    assert err<1.e-9
    return dict(N=N,q=q,kind=kind,identity=err,smallest_live=np.linalg.eigvalsh(B)[0],
                age_minimum=age,return_error=np.linalg.norm(X[:,0]-np.sqrt(p)))


q0=-np.expm1(-1.)
R=[bounds(2**j,q,k) for k in ("uniform","exponential","last")
   for q in (0.,.25,q0,1.) for j in range(2,17)]
T=[check(N,q,k) for N in (4,9,16,32) for k in ("uniform","exponential","last")
   for q in (0.,.25,q0,1.)]
# Refute the discarded shortcut from T >= d I to a scaled uniform minorant.
d=.5
z=(1-d)*np.exp(-.1j)
w=abs(1-z)**2/(2*(1-z.real))
theta=2*np.arctan2(1-z.real,-z.imag)
assert abs(1-w+w*np.exp(-1j*theta)-z)<1.e-14 and w*theta<np.pi*d/2
print("invalid lower estimate",w*theta,np.pi*d/2)
save("lastingdate-data",R)
save("lastingdate-checks",T)
print(len(R),len(T),max(r["identity"] for r in T),max(r["return_error"] for r in T))
print(next(r for r in R if r["N"]==16384 and r["q"]==q0 and r["kind"]=="exponential"))
