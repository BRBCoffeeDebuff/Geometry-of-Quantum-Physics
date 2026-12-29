"""40F. Minimal input-independent stock for number-only displacement tests."""
from math import pi,exp,log,sqrt,sinh,sin,cos,ceil
import numpy as np
from scipy.special import eval_genlaguerre,gammaln
from scipy.linalg import eigh_tridiagonal
from scipy.stats import binom
from common import save

sizes=[0,1,2,4,8,16,32,64,128,256,512,1024]
radii=[0.,.5,1.,1.5]
epsilons=[0.,.05,.25,.5]


def cutoff(r,M):
    return ceil(r*r*(exp(1)-1)+4*r*sqrt(M)*sinh(.5)+42)


def tail(r,M,K):
    # MGF at 1 bounds the missing sum of all positive tails.
    return exp(r*r*(exp(1)-1)+4*r*sqrt(M)*sinh(.5)-K)/(exp(1)-1)


def analytic(r,M,K):
    n=np.arange(M+1)[:,None]
    k=np.arange(1,K+1)[None,:]
    if not r:
        return np.zeros((M+1,K))
    l=eval_genlaguerre(n,k,r*r)
    with np.errstate(divide="ignore"):
        p=np.exp(-r*r+2*k*log(r)+gammaln(n+1)-gammaln(n+k+1)+2*np.log(abs(l)))
    assert np.isfinite(p).all() and np.max(p.sum(axis=1))<1.
    return p


def upper(p):
    return p[:,::-1].cumsum(axis=1)[:,::-1]


def exact_matrix(r,M,K,phase=0.):
    size=M+K+1
    val,U=eigh_tridiagonal(np.zeros(size),np.sqrt(np.arange(1,size)))
    d=(U*np.exp(-1j*r*val))@U[:M+1].T
    # Transformed back from the real Jacobi basis.
    z=np.exp(1j*(pi/2+phase)*np.arange(size))
    d=z[:,None]*d*z[None,:M+1].conj()
    return abs(d.T)**2


def mean_ideal(r,eps):
    return 2*r/pi*(1-sin(pi*min(.5,eps)))


def build():
    data=[]
    detail=[]
    for r in radii:
        K=cutoff(r,max(sizes))
        t=upper(analytic(r,max(sizes),K))
        for M in sizes:
            a=t[:M+1]
            env=a.max(axis=0)
            largest=a[-1]
            for eps in epsilons:
                b=np.maximum(0,env-eps)
                # A hard capacity computed after numerical truncation
                # is not valid at zero error, where the tail is infinite.
                cap="infinite" if eps==0 and r else int(np.count_nonzero(b))
                mean=b.sum()
                data.append(dict(r=r,M=M,eps=eps,K=K,net=r*r,minimum=mean,
                                 last=np.maximum(0,largest-eps).sum(),cap=cap,
                                 scaled=mean/sqrt(M) if M else "",
                                 limit=mean_ideal(r,eps),tail=tail(r,M,K)))
                if r==1 and M==16 and eps in (0.,.05):
                    for j in range(24):
                        detail.append(dict(eps=eps,k=j+1,n=np.argmax(a[:,j]),required=b[j],
                                   untrimmed=env[j],largest=largest[j],atom_at_k=b[j]-b[j+1]))
    save("reserve-data",data)
    save("reserve-tail",detail)


def direct():
    rows=[]
    for M in [0,1,16,64,256]:
        for r in radii:
            K=cutoff(r,M)
            p=analytic(r,M,K)
            for extra in [ceil(2*r*sqrt(M))+3,K,K+16]:
                full=exact_matrix(r,M,extra)
                n=np.arange(M+1)
                k=1+np.arange(extra)
                y=full[n[:,None],n[:,None]+k[None,:]]
                err=np.max(abs(p[:,:min(K,extra)]-y[:,:min(K,extra)]))
                mean=np.max(abs(full@np.arange(full.shape[1])-n-r*r))
                var=np.max(abs(np.sum(full*(np.arange(full.shape[1])-n[:,None]-r*r)**2,axis=1)
                                 -r*r*(2*n+1)))
                diff=abs(upper(p).max(axis=0).sum()-upper(y).max(axis=0).sum())
                rows.append(dict(M=M,r=r,extra=extra,prob_error=err,stock_error=diff,
                                 mean_error=mean,var_error=var))
                if extra>=K:
                    assert max(err,diff,mean,var)<1e-8
    save("reserve-grid",rows)


def distribution(t):
    # t[j] = P(X >= j+1), for a nonnegative integer X
    return -np.diff(np.r_[1.,t,0.])


def verify():
    # Construct ordered couplings from the actual finite propagated matrix,
    # including downward changes, and read back every output law.
    M=16
    K=cutoff(1.,M)
    n=np.arange(M+1)
    p=exact_matrix(1.,M,K)
    mixed=(p+exact_matrix(1.,M,K,1.37))/2
    shift=np.arange(p.shape[1])[None,:]-n[:,None]
    q=p[n[:,None],n[:,None]+np.arange(1,K+1)]
    # retain the full finite propagated table, extending each row by zeros
    up=upper(np.array([np.r_[row[i+1:],np.zeros(i)] for i,row in enumerate(p)]))
    assert abs(upper(q).max(axis=0).sum()-up.max(axis=0).sum())<1.e-11
    out=[]
    for eps in [0.,.05]:
        stock=distribution(np.maximum(up.max(axis=0)-eps,0.))
        S=np.r_[0.,np.cumsum(stock)]
        for i,row in enumerate(p):
            trim=distribution(np.maximum(up[i]-eps,0.))
            target=row.copy()
            target[i+1:]=trim[1:len(row)-i]
            target[i]+=1-target.sum()
            T=np.r_[0.,np.cumsum(target)]
            joint=np.maximum(0.,np.minimum(S[1:,None],T[None,1:])-
                                    np.maximum(S[:-1,None],T[None,:-1]))
            bad=joint[shift[i,None,:]>np.arange(len(stock))[:,None]].sum()
            tv=abs(joint.sum(axis=0)-row).sum()/2
            err=max(abs(joint.sum(axis=0)-target).max(),abs(joint.sum(axis=1)-stock).max())
            phase=abs(mixed[i]-row).max()
            assert max(bad,err,phase,tv-eps)<1.e-11
            out.append(dict(eps=eps,n=i,stock=stock@np.arange(len(stock)),tv=tv,
                        forbidden=bad,marginal_error=err,phase_error=phase))
    save("reserve-coupling",out)


if __name__=="__main__":
    build()
    direct()
    verify()
    from reserve_cert import enclose,test
    enclose()
    test()
