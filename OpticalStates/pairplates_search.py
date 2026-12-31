"""Search a three-mode two-stage optical isometry with analytic derivatives."""
from itertools import combinations
import numpy as np
from scipy.optimize import least_squares

P=np.array([[0,0],[0,1],[0,2],[1,1],[1,2],[2,2]])
keep=np.array([0,1,3])
root=np.array([0,3,5])
F=np.exp(2j*np.pi*np.outer(np.arange(3),np.arange(3))/3)/np.sqrt(3)
eye=np.eye(3)
# Symmetric ket coefficients in first-quantized coordinates.
K=np.array([(np.outer(eye[i],eye[j])+np.outer(eye[j],eye[i]))/np.sqrt(2+2*(i==j))
            for i,j in P]).reshape(6,9)
miss=np.ones((6,3),bool)
miss[root,np.arange(3)]=False


def optical(x):
    X=eye.astype(complex)
    ds=[]
    for n,(i,j) in enumerate(combinations(range(3),2)):
        t,p=x[n*2:n*2+2]
        c,s,r=np.cos(t),np.sin(t),np.exp(1j*p)
        D=np.outer(eye[i],eye[i])+np.outer(eye[j],eye[j])
        T=r*np.outer(eye[i],eye[j])
        A=T-T.conj().T
        R=eye+(c-1)*D+s*A
        ds=[R@d for d in ds]+[(-s*D+c*A)@X,1j*s*(T+T.conj().T)@X]
        X=R@X
    return X,np.stack(ds)


def lift(V,d):
    T=lambda a,b: np.einsum("...ij,...kl->...ikjl",a,b).reshape(-1,9,9)
    return K@T(V,V)[0]@K.T,K@(T(d,V)+T(V,d))@K.T


def sequence(x):
    a=np.exp(1j*x[0]*np.arange(3))[:,None]*F
    D=(1j*np.arange(3)[:,None]*a)[None]
    for j in range(3):
        k=1+j*9
        U,d=lift(*optical(x[k:k+6]))
        if j==0:
            U,d=U[:,keep],d[:,:,keep]
        D=np.concatenate([U@D,d@a])
        a=U@a
        if j<2:
            T=np.ones(6,complex)
            T[root]=np.exp(1j*x[k+6:k+9])
            a=a*T[:,None]
            D=np.concatenate([T[:,None]*D,1j*np.eye(6)[root,:,None]*a])
    return a,D


def fit(seed,runs):
    rng=np.random.default_rng(seed)
    def compute(x):
        a,d=sequence(x)
        r=a[miss]
        J=d[:,miss].T
        return np.r_[r.real,r.imag],np.vstack([J.real,J.imag])
    for j in range(runs):
        x=rng.uniform(-np.pi,np.pi,25)
        res=least_squares(lambda x:compute(x)[0],x,jac=lambda x:compute(x)[1],method="lm",
                          ftol=1.e-13,xtol=1.e-13,gtol=1.e-13,max_nfev=450)
        J=compute(res.x)[1]
        singular=np.linalg.svd(J,compute_uv=False)
        yield j,res.x,res.nfev,np.linalg.norm(res.fun),singular[23],singular[24]

if __name__=="__main__":
    for j,x,n,e,s,t in fit(5208,24):
        print(j,n,e,s,t,flush=True)
        if e<1.e-8:
            print(repr((x+np.pi)%(2*np.pi)-np.pi),flush=True)
            break
