"""Compare a direct energy measurement with the sum after a balanced split."""
from functools import lru_cache
from math import ceil, log
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.special import digamma, polygamma, comb
from common import save


def pulse(z,L):
    a=np.ones(L,complex)
    a[1:]=np.cumprod(z/np.sqrt(np.arange(1,L)))
    return np.exp(-abs(z)**2/2)*a


@lru_cache(None)
def roots(m):
    # Positive eigenvalues of the form extension, one per interval.
    def f(x):
        return 1+np.euler_gamma+digamma(1-x)
    return np.array([brentq(f,j+1e-8,j+1-1e-8,xtol=1e-14) for j in range(m)])


def extended(L,s,m=36):
    energy=roots(m)
    a=1/(np.arange(1,L)[:,None]-energy)
    a/=np.sqrt(polygamma(1,1-energy))
    matrix=np.zeros((L,L))
    matrix[0,0]=1.
    matrix[1:,1:]=(a*np.exp(-s*energy))@a.T
    return matrix


def galerkin(K,s):
    n=np.arange(1,K+1,dtype=float)
    G=np.eye(K+1)
    G[:-1,-1]=G[-1,:-1]=1/n
    G[-1,-1]=np.pi**2/6
    E,B=eigh(np.diag(np.r_[n,1.]),G)
    F=(G@B)[:-1]
    M=np.zeros((K+1,K+1))
    M[0,0]=1
    M[1:,1:]=(F*np.exp(-s*E))@F.T
    return M


def scores(L,s):
    n=np.arange(L)
    base=np.exp(-s*n)
    even=base.copy()
    even[1::2]*=np.cosh(s)
    R=np.eye(L)
    t=.2
    R[1:3,1:3]=[[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]]
    return {'unit':np.diag(base),'extended':extended(L,s),
            'zero or two':np.diag(((1+np.exp(-2*s))/2)**n),
            'exponential':np.diag((1/(1+s))**n),
            'round odd':np.diag(even),'threshold':np.diag(np.where(n==0,1,np.exp(-s))),
            'tilted':R.T@np.diag(base)@R,
            'loss 20%':np.diag((.2+.8*np.exp(-s))**n)}


def direct_split(M,z):
    L=len(M)
    a=pulse(z,L)
    b=pulse(z/np.sqrt(2),L)
    direct=(a.conj()@M@a).real
    product=(b.conj()@M@b).real**2
    # Evolve a single occupied input in the two-mode number basis.
    r,k=np.indices((L,L))
    keep=r+k<L
    h=(r+k)[keep]
    C=np.zeros((L,L),complex)
    C[keep]=a[h]*np.sqrt(comb(h,r[keep])*2.**(-h))
    split=np.vdot(C,M@C@M.T).real
    return direct,product,split


def study():
    rows=[]
    primary=None
    probes=[('real',1.),('imaginary',1j),('reverse',-1.),('faint',.25),('bright',2.)]
    for s in [1.,2.]:
        for L in [8,16,32,64]:
            for name,M in scores(L,s).items():
                for label,z in probes:
                    a,b,c=direct_split(M,z)
                    if L==64:
                        assert abs(c-b)<1e-9
                        if name in ['unit','exponential','zero or two','loss 20%']:
                            assert abs(a-np.exp(abs(z)**2*(M[1,1]-1)))<1e-9
                            assert abs(a-c)<1e-9
                        if name=='extended' and s==1 and label=='real':
                            primary=a-c
                    rows.append(dict(rate=s,L=L,meter=name,input=label,direct=a,
                                     product=b,split=c,difference=a-c,split_error=abs(c-b)))
    save('split-data',rows)
    margin=abs(primary)/2-.001
    N=ceil(log(100)/margin**2) if margin>0 else ''
    save('split-test',[dict(usual=0,alternate=primary,threshold=primary/2,bias=.001,
                            risk=.01,per_setting=N)])
    rows=[]
    for s in [1.,2.]:
        exact=extended(64,s)
        for k in [8,16,32,64,128,256]:
            M=galerkin(k,s)
            for label,z in probes[:3]:
                a,b,c=direct_split(M[:64,:64],z)
                r,t,_=direct_split(exact,z)
                rows.append(dict(rate=s,K=k,input=label,direct=a,split=b,
                                 residual=a-b,target=r-t,error=abs((a-b)-(r-t))))
    save('split-grid',rows)


def fixed():
    rows=[]
    for name,M in scores(20,1.).items():
        # Matrix of vacuum splitting, contracted with measured effects.
        L=len(M)
        V=np.zeros((L*L,L))
        for n in range(L):
            k=np.arange(n+1)
            V[k*L+n-k,n]=np.sqrt(comb(n,k)*2.**(-n))
        projected=V.T@np.kron(M,M)@V
        for n in [1,2,4,8,16,19]:
            r=np.s_[:n+1,:n+1]
            error=np.linalg.norm((projected-M)[r],ord=2)
            ref=np.diag(M[1,1]**np.arange(n+1))
            rows.append(dict(meter=name,level=n,vacuum=M[0,0],one=M[1,1],
                             operator_error=error,diagonal_target=np.linalg.norm(M[r]-ref,ord=2)))
    save('split-operator',rows)
    rows=[]
    for mu in [.5,1.,2.]:
        for phi in [0.,np.pi/4,np.pi/2]:
            # A classical directional compound Poisson device with the right mean.
            t=np.cos(phi)**2
            lap=t*np.exp(-1)+(1-t)*.5
            g=np.exp(mu*(lap-1))
            # Shared calibration noise across both split outputs, same one-arm laws.
            same=.5*(1+np.exp(mu*(np.exp(-2)-1)))
            independent=.25*(1+np.exp(.5*mu*(np.exp(-2)-1)))**2
            rows.append(dict(mu=mu,angle=phi,classical=g,
                             split_same_phase=np.exp(.5*mu*(lap-1))**2,
                             shared=same,independent=independent))
    save('split-controls',rows)


if __name__=="__main__":
    study()
    fixed()
