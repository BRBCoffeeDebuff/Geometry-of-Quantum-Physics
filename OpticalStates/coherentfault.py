"""46P. Fully coherent input error, compressed observables and sign patterns."""
from math import ceil,log,log2,pi,sin,cos,sqrt,log1p
import numpy as np
from scipy.stats import binom,hypergeom
from scipy.spatial.distance import pdist
from common import save
from crowding import C


def masks(d):
    rng=np.random.default_rng(461600+d)
    m=ceil(6*log2(d+1))
    for attempt in range(50000):
        R=np.array([rng.permutation([0,1]*(d//2)) for _ in range(m)])
        rho=np.min(pdist(np.vstack([R.T,np.zeros(m)]),'hamming'))
        if rho>=.25:
            return R,rho
    raise ArithmeticError


def constants(d,rho,b=.5):
    k=ceil(log(sqrt(d))/-log1p(-rho))
    L=2*k+1/rho
    u=4/sqrt(b*d)
    a=(sqrt(C)+8*sqrt(2))/rho+L*u
    h=4*L*sqrt(2*u)
    K=((h+sqrt(h*h+4*a))/2)**2
    return L,K


def states(d):
    a=np.zeros(d)
    a[:d//2]=sqrt(2/d)
    return a,a[::-1]


def rotation(d,theta):
    a,b=states(d)
    R=np.eye(d)+(cos(theta)-1)*(np.outer(a,a)+np.outer(b,b))
    return R+sin(theta)*(np.outer(b,a)-np.outer(a,b))


def optics(R,Y):
    d=len(R)
    raw=[]
    alt=[]
    for c in Y:
        # Prepare a reference copy, store, shift and recover the optical system.
        D=1.+(1j-1)*c
        psi=R@(np.eye(d)/sqrt(d))
        returned=R.T@(D[:,None]*psi)
        target=np.diag(D)/sqrt(d)
        raw.append(1-abs(np.vdot(target,returned))**2)
        cut=(c[:,None]!=c[None,:])
        alt.append(1-(1-np.sum(R[cut]**2)/d)**2)
    assert np.max(np.abs(np.subtract(raw,alt)))<1.e-9
    return np.mean(raw)/2,np.mean(alt)/2


def complete(d,theta):
    # Average over every balanced cut, grouped by ones in the first half.
    n=d//2
    a=np.arange(n+1)
    off=4*a*(n-a)*((1-cos(theta))/n)**2
    off+=2*(a**2+(n-a)**2)*(sin(theta)/n)**2
    return hypergeom.pmf(a,d,n,n)@(1-(1-off/d)**2)/2


def studies():
    rows=[]
    words=[]
    precision=[]
    for d in (4,6,8,16,18,32,64):
        Y,rho=masks(d)
        for i,r in enumerate(Y):
            words.append(dict(d=d,row=i,pattern=''.join(map(str,r))))
        L,K=constants(d,rho)
        q=.25/(d*K*K)
        n=ceil(log(.01)/log1p(-q))
        precision.append(dict(d=d,rows=len(Y),rho=rho,L=L,K=K,floor=q,
                              zero_bias_n=n,log_pass=n*log1p(-q)))
        a,b=states(d)
        for theta in (.001,.01,.1,pi/6,pi/2):
            R=rotation(d,theta)
            wrong=1-min(R.diagonal()**2)
            worst=np.linalg.norm(R.T@np.diag(a>0)@R-np.diag((a>0)*1.),ord=2)
            assert abs(worst-sin(theta))<1.e-9
            assert abs(wrong-(1-(1-2*(1-cos(theta))/d)**2))<1.e-9
            f,g=optics(R,Y)
            all_cuts=complete(d,theta)
            check=0.
            for k in range(d//2+1):
                z=np.zeros(d)
                z[:k]=1
                z[d//2:d-k]=1
                check+=hypergeom.pmf(k,d,d//2,d//2)*optics(R,[z])[0]
            assert abs(check-all_cuts)<1.e-9
            assert worst<=K*sqrt(d*max(0.,f))+1.e-9
            # Deterministic fraction w goes to spill from the first path.
            # All other paths have the correct storage eigenvalue.
            split=2*(d-1)/d**2*np.mean(np.sin(pi/4*worst*Y[:,0])**2)
            rows.append(dict(d=d,theta=theta,calibration=wrong,whole=worst,
                             input_a=np.linalg.norm((R@a)[d//2:])**2,miss=f,cut=g,
                             complete=all_cuts,spill_same_distance=split,
                             blind=optics(R,[np.zeros(d)])[0]))
    save('coherentfault-data',rows)
    save('coherentfault-bits',words)
    save('coherentfault-precision',precision)
    f=next(x['miss'] for x in rows if x['d']==16 and x['theta']==pi/2)
    h=.0002
    for n in range(1,10000):
        k=int(binom.ppf(.99,n,h))+1
        a=binom.sf(k-1,n,h)
        b=binom.cdf(k-1,n,f-h)
        if max(a,b)<=.01:
            break
    else:
        raise ArithmeticError
    save('coherentfault-test',[dict(failure=f,bias=h,n=n,cut=k,alpha=a,beta=b)])


def iso(rng,p,q):
    Z=rng.normal(size=(p,q))+1j*rng.normal(size=(p,q))
    return np.linalg.qr(Z,mode='reduced')[0]


def env(A,D):
    d=len(D)
    f=np.einsum('jej,j->e',A.reshape(d,-1,d),np.conj(D))/d
    e=1-np.linalg.norm(f)**2
    f=f/np.linalg.norm(f)
    J=np.kron(np.diag(D),f[:,None])
    assert np.linalg.norm(A-J,'fro')<=sqrt(2*max(0.,e)*d)+1.e-9
    return f,J,e


def dilation():
    rng=np.random.default_rng(4616)
    rows=[]
    for d in (4,6,16,18):
        Y,rho=masks(d)
        for scale in (.001,.1,.5,1.):
            # Extra d orthogonal storage states have continuous fractions incl. spill.
            X=np.vstack([np.eye(d),rng.dirichlet(np.ones(d+1),size=d)[:,:d]])
            V=np.vstack([sqrt(1-scale**2)*np.eye(d),scale*iso(rng,d,d)])
            W0=np.eye(2*d)[:,np.r_[0:2*d:2,1:2*d:2]]
            W=np.linalg.qr(W0+.4*scale*iso(rng,2*d,2*d))[0]
            W*=np.sign(np.real(np.diag(W0.T@W)))
            A=W@V
            f0,J0,e0=env(A,np.ones(d))
            # Real 1-Lipschitz function on joint fractions including spill.
            fun=X[:,::2].sum(axis=1)
            M=(W*fun)@W.conj().T
            B=A.conj().T@M@A
            K=M@A-A@B
            residual=[]
            scores=[]
            for c in Y:
                D=np.diag(1.+(1j-1)*c)
                Ar=W@(np.exp(.5j*pi*(X@c))[:,None]*V)
                fr,Jr,er=env(Ar,np.diag(D))
                Kr=M@Ar-Ar@B
                g=np.vdot(f0,fr)
                E=A.conj().T@Ar-g*D
                G=Ar-A@D
                diff=B-D.conj().T@B@D
                lhs=g*diff
                rhs=G.conj().T@Kr+D.conj().T@K.conj().T@G
                rhs+=-D.conj().T@E@B+D.conj().T@B@E
                residual.append(np.linalg.norm(lhs-rhs))
                assert abs(1-g)<=2*(sqrt(2*e0)+sqrt(2*er))+1.e-9
                assert np.linalg.norm(Ar.conj().T@M@Ar-B)<1.e-9
                scores.append(er)
            assert max(residual)<1.e-9
            total=(e0+np.mean(scores))/2
            err=np.linalg.norm(B-np.diag(fun[:d]),2)
            assert err<=constants(d,rho)[1]*sqrt(d*total)+1.e-9
            rows.append(dict(d=d,scale=scale,miss=total,observable_error=err,
                             maximum_residual=max(residual)))
    save('coherentfault-env',rows)


if __name__=="__main__":
    studies()
    dilation()
