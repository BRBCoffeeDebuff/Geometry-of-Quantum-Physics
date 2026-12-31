"""Unequal full-mode calibrations and the largest consistent single-output noise."""
import itertools
import numpy as np
from common import save
rng=np.random.default_rng(55724)
rows=[]


def uni(n):
    Q,R=np.linalg.qr(rng.standard_normal((n,n))+1j*rng.standard_normal((n,n)))
    return Q*(np.diag(R)/abs(np.diag(R)))


def simulate(U,w,b):
    n,d=len(U),len(w)
    V=U[:,:d]
    P=V@V.conj().T
    T=(V*w)@V.conj().T
    # Evaluate all occupied patterns with squared minors, adding a continuous
    # residual to each record, not generating records from their covariance.
    Z=[]
    pr=[]
    base=abs(V)**2@(w-b)
    for S in itertools.combinations(range(n),d):
        Z.append(base+b*np.isin(np.arange(n),S))
        pr.append(abs(np.linalg.det(V[list(S)]))**2)
    Z=np.array(Z)
    pr=np.array(pr)
    assert abs(pr.sum()-1)<1e-10
    assert Z.min()>-1e-10 and max(abs(Z.sum(1)-sum(w)))<1e-10
    avg=pr@Z
    cov=((Z-avg).T*pr)@(Z-avg)
    goal=b*b*(np.diag(P.diagonal().real)-abs(P)**2)
    err=max(max(abs(avg-T.diagonal().real)),np.max(abs(cov-goal)))
    assert err<1e-9
    return Z,pr,avg,cov,err,np.real(P[0,0])


def trial(name,U,w,b,k):
    n,d=len(U),len(w)
    Z,p,avg,C,err,a=simulate(U,w,b)
    B=U.copy()
    B[2:]=uni(n-2)@B[2:]
    Y,q,_,_,_,_=simulate(B,w,b)
    def seen(R,prob):
        # Direct distribution of the unchanged pair, including collisions.
        bins={}
        for row,value in zip(R,prob):
            key=tuple(np.round(row[:2],10))
            bins[key]=bins.get(key,0)+value
        return bins
    L=seen(Z,p)
    R=seen(Y,q)
    mismatch=sum(abs(z-R.get(i,0)) for i,z in L.items())/2
    assert mismatch<1e-9
    sd=np.sqrt(C[0,0])
    frac=2*sd/w.mean()
    assert 2*sd<=min(w)+1e-9
    assert max(w)<=sum(w)-(d-1)*2*sd+1e-9
    rows.append(dict(case=name,index=k,n=n,d=d,small=min(w),large=max(w),
                     unit=w.mean(),step=b,share=a,mean=avg[0],sd=sd,
                     ratio=frac,implied_max=sum(w)-(d-1)*2*sd,
                     moment_error=err,pair_error=mismatch))


def tilt(n,d,p,i):
    U=np.eye(n,dtype=complex)
    U[np.ix_([0,d],[0,d])]=[[np.sqrt(p),np.sqrt(1-p)],[-np.sqrt(1-p),np.sqrt(p)]]
    if i:
        U[:,[0,i]]=U[:,[i,0]]
    return U


for factor in [1.,4.]:
    for j in [0,1]:
        for t in [0,.3,.7,1.]:
            for p in [.5,.7]:
                trial("split",tilt(4,2,p,j),factor*np.array([1.,1.6]),t*factor,j)
for weights,n in [([1.,1.],4),([1.,1.6],4),([.8,1.1,2.],4),
                  ([.25,.7,1.,1.3],7),([1.,1.,1.,1.,1.],8)]:
    d=len(weights)
    w=np.array(weights)
    for j in range(30):
        V=uni(n)
        if j==0:
            V=np.eye(n,dtype=complex)
            V[:d,:d]=uni(d)
        for frac in [0,.62,1]:
            trial("frame",V,w,frac*min(w),j)
for d in [2,3,5]:
    for k,m in enumerate(np.linspace(0,1,41)):
        w=np.array([m]*(d-1)+[d-(d-1)*m])
        trial("frontier",tilt(d+1,d,.5,d-1),w,m,k)
        assert abs(rows[-1]["implied_max"]-max(w))<1e-9
save("commonheight-data",rows)
print(len(rows),"rows")
print(max(r["moment_error"] for r in rows),max(r["pair_error"] for r in rows))
