"""52G. A layer of arbitrary occupation phases with two passive mixers."""
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize
from scipy.stats import binom
from common import save

phi=np.arange(3)*2*np.pi/3
theta=np.arange(6)*np.pi/3
F=np.exp(1j*np.outer(np.arange(3),phi))/np.sqrt(3)
psi=np.array([3,np.sqrt(6),1])[:,None]*np.exp(1j*np.outer(np.arange(3),theta))/4
ok=(np.cos(theta[None,:]-phi[:,None])>0).astype(float)
gap=(4-np.sqrt(7))*np.sqrt(6)/48
ideal=.5+np.sqrt(6)/6


def lift(U):
    i,j=np.triu_indices(len(U))
    a,b=np.triu_indices(U.shape[1])
    return ((U[i[:,None],a]*U[j[:,None],b]+U[i[:,None],b]*U[j[:,None],a])
            /np.sqrt((1.+(i==j)[:,None])*(1.+(a==b))))


def scores(W,n):
    i,j=np.triu_indices(n)
    group=np.arange(n)%3
    M=np.array([(group[i]==k)&(group[j]==k) for k in range(3)]).astype(float)
    p=M@(abs(W@F)**2)
    f=np.trace(p)/3
    s=np.sum((M@(abs(W@psi)**2))*ok)/6
    assert ideal-s>=gap*3*(1-f)-1.e-10
    return f,s


def mass(A,n):
    i,j=np.triu_indices(n)
    C=A@F
    W=np.eye(n)
    mats=np.einsum("ik,il,im->mkl",C.conj(),C,(W[i]+W[j])/2)
    return mats,sum(np.linalg.norm(B-np.diag(np.diag(B))) for B in mats)


def evaluate(U,h,V):
    n=len(U)
    A=lift(U[:,:2])
    B=h[:,None]*A
    C=lift(V)@B
    err=abs(C.conj().T@C-np.eye(3)).max()
    pre,L=mass(A,n)
    post,_=mass(B,n)
    resid=abs(pre-post).max()
    f,s=scores(C,n)
    assert max(err,resid)<1.e-9 and L>=np.sqrt(2/3)-1.e-10
    assert L<=6*np.sqrt(max(0.,1-f))+1.e-9
    assert f<=1-1/54+1.e-10
    return dict(fourier=f,whole=s,offdiag=L,moment_error=resid,isometry_error=err)


def unit(x):
    M=x.reshape(3,3)
    R=np.triu(M,1)+1j*np.tril(M,-1).T
    return expm(1j*(np.diag(np.diag(M))+R+R.conj().T))


def unpack(x):
    return unit(x[:9]),np.exp(1j*x[9:15]),unit(x[15:])


def local(x,k):
    U,h,V=unpack(x)
    return -scores(lift(V)@(h[:,None]*lift(U[:,:2])),3)[k]


def main():
    rng=np.random.default_rng(5207)
    random=[]
    for n in [3,4,5,6,9]:
        def draw():
            return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        for i in range(60):
            h=np.exp(2j*np.pi*rng.random(n*(n+1)//2))
            random.append(dict(n=n,trial=i,**evaluate(draw(),h,draw())))
    save("phasewall-data",random)
    search=[]
    for k in [0,1]:
        for i in range(4):
            x=rng.normal(size=24)
            result=minimize(local,x,args=(k,),method="BFGS",options=dict(gtol=5.e-7,maxiter=150))
            search.append(dict(criterion=k,trial=i,converged=int(result.success),
                               **evaluate(*unpack(result.x))))
    save("phasewall-search",search)
    control=[]
    for key,U in [("identity",np.eye(3)),("passive",F)]:
        C=lift(U[:,:2])
        f,s=scores(C,3)
        control.append(dict(case=key,fourier=f,whole=s,moment=mass(C,3)[1]))
    for key,ix in [("joint_whole",[0,3,5]),("joint_split",[4,2,1])]:
        W=np.zeros((6,3),complex)
        W[ix]=F.conj().T
        f,s=scores(W,3)
        assert abs(np.trace(abs((W@F)[ix])**2)/3-1)<1.e-10
        control.append(dict(case=key,fourier=f,whole=s,moment=mass(W,3)[1]))
    save("phasewall-controls",control)
    tests=[]
    for N in [500,1000,2000,4000]:
        p=1-1/54+.003
        k=int(binom.isf(.025,N,p))+1
        tests.append(dict(n=N,reject_at=k,size=binom.sf(k-1,N,p),
                          power_995=binom.sf(k-1,N,.995),power_99=binom.sf(k-1,N,.99)))
    save("phasewall-power",tests)
    print(max(x["fourier"] for x in search),max(x["whole"] for x in search),
          ideal-gap/18,tests[2])


if __name__=="__main__":
    main()
