"""A spectral optimization, two coherent tests and noncommuting controls."""
import numpy as np
from itertools import product
from scipy.linalg import expm
from scipy.optimize import linprog
from common import save

alpha=2*np.pi/3
a=(2+1.5/(alpha*np.sin(alpha)))/3
eye=np.eye(3)
P=np.array([np.outer(u,u) for u in eye])
F=np.exp(1j*alpha*np.outer(np.arange(3),np.arange(3)))/np.sqrt(3.)
psi=F[:,0]
bits=np.array(list(product([0,1],repeat=3)))
W=(-1.)**(bits@bits.T)/np.sqrt(8)
theta=np.array([.842,-1.64,1.108])


def close(x,y,tol=1e-8):
    assert np.max(abs(np.asarray(x)-y))<tol,(x,y)


def f(t,b):
    return b*(1-np.cos(alpha*t))+(1-b)*(1-np.cos(2*alpha*t))


def check_law(x):
    gap=np.abs(x-np.roll(x,1,axis=1))
    g=1.5*gap-f(gap,a)
    D=np.minimum(np.minimum(gap**2,(gap-1)**2),1/3)
    assert np.min(g-.75*D)>-1e-8
    L=np.abs(x).sum(axis=1)-f(gap,a).mean(axis=1)
    z=1-f(gap,2/3).mean(axis=1)
    r=np.sin(np.pi*x/2)**2
    q=1-sum(r[:,j]*(1-r[:,j-1])*(1-r[:,j-2]) for j in range(3))
    assert np.max(q-z-18*L)<1e-8 and min(L)>-1e-8
    return L,z,q


def analyze(case,k,A,v=psi):
    def apply(t):
        return expm(1j*np.einsum("i,ijk->jk",t,A))@v
    reader=F.conj() if case=="negative" else F
    score=np.zeros(3)
    for h,b in product(range(3),repeat=2):
        out=apply(alpha*((b+h*np.arange(3)+1)%3-1))
        score[h]+=abs(np.vdot(reader[:,h],out))**2/3
    p=max(0.,1-score.mean())
    flag=abs(W@np.array([apply(np.pi*b) for b in bits])/np.sqrt(8))**2
    close(flag.sum(),1.)
    q=flag[bits.sum(axis=1)!=1].sum()
    B=0.
    for X in A:
        d,U=np.linalg.eigh(X)
        B+=abs(d)@(abs(U.conj().T@v)**2)
    if case=="coupled":
        close(p,0.)
        assert np.linalg.eigvalsh(A).min()>-1e-8
        close(B,2/(3*k+2))
    else:
        x=A.diagonal(axis1=1,axis2=2).T.real
        L,z,w=check_law(x)
        close(w@abs(v)**2,q)
        close(np.sum(abs(x),axis=1)@abs(v)**2,B)
        assert B+3.11*np.sqrt(p)>=1-1e-8
        assert q<=18*(B-1)+58.56*np.sqrt(p)+1e-8
    held=abs(reader.conj().T@apply(theta))**2
    ideal=abs(F.conj().T@(np.exp(1j*theta)*psi))**2
    if case in ("positive","negative"):
        close(p,0.)
        close(held,ideal)
        close(q,0.)
    return dict(case=case,parameter=k,price=B,word_error=p,flag_error=q,
                zero=flag[0].sum(),fresh_TV=abs(ideal-held).sum()/2,
                commutator=np.linalg.norm(A[0]@A[1]-A[1]@A[0]),grid_dual="")


def lp(n):
    x=np.linspace(0,2,n+1)
    req=np.array([np.ones_like(x),np.cos(alpha*x),np.cos(2*alpha*x)])
    opt=linprog(x,A_eq=req,b_eq=[1,0,0],method="highs",bounds=(0,None))
    assert opt.success
    close(req@opt.x,[1.,0.,0.])
    assert opt.fun>=2/3-1e-8
    close(opt.fun,opt.eqlin.marginals[0])
    if n%2==0:
        close(opt.fun,2/3)
    return dict(case="single_gap_LP",parameter=n,price=opt.fun,
                word_error="",flag_error="",zero="",fresh_TV="",commutator="",
                grid_dual=opt.eqlin.marginals[0])


def main():
    rows=[analyze("positive",1,P),analyze("negative",-1,-P)]
    rows.append(analyze("wrong_reader",-1,-P))
    close(rows[-1]["word_error"],2/3)
    for j in np.arange(-10,11):
        rows.append(analyze("offset",j/10,P+(j/10)*eye))
        rows.append(analyze("scale",1+j/20,P*(1+j/20)))
    rows.append(analyze("extra",3.,P+3*eye))
    # Equality for a pair of signed sectors with orthogonal label supports.
    for b in np.linspace(0,1,11):
        for t in [theta,np.array([0.,alpha,-alpha])]:
            pair=np.array([np.sqrt(b)*psi*np.exp(1j*t),np.sqrt(1-b)*psi*np.exp(-1j*t)])
            read=abs(F.conj().T@pair[0])**2+abs(F.T@pair[1])**2
            close(read,abs(F.conj().T@(np.exp(1j*t)*psi))**2)
    R=np.outer(psi,psi.conj())
    for k in [.1,.25,.5,1.,2.,4.,8.,16.,32.,64.,128.]:
        w=2/(9*k+6)
        rows.append(analyze("coupled",k,P+(w-1/3)*R+k*(eye-R)))
    for n in [8,9,17,33,65,129,257,513,1025,2049]:
        rows.append(lp(n))
    rng=np.random.default_rng(55513)
    for scale in [.0003,.1,.5,1.,10.]:
        for center in [np.zeros(3),np.array([1.,0.,0.])]:
            check_law(center+scale*rng.normal(size=(10000,3)))
    # Removing the comparison to the negative step can underprice a single gap.
    t=1.1
    lower=t/(1-np.cos(alpha*t))
    assert lower<2/3 and abs(1-f(t,0.)*lower/t)>.1
    print(len(rows),rows[-11],rows[-1],lower)
    save("oneorder-data",rows)


if __name__=="__main__":
    main()
