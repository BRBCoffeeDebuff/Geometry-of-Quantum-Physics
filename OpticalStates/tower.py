"""40I. Does an observed coherence transfer require a connected spectrum?"""
from math import exp,sqrt,pi,log1p,expm1
from fractions import Fraction as F
from math import factorial
import numpy as np
from scipy.linalg import expm
from scipy.stats import binom
from common import save

settings=[.5,0.,1.,.25,.35,.75]


def shift(t,m):
    a=exp(-t)
    c=[]
    for k in range(m-1):
        c.append(a*(k+1-t)/sqrt(k+1))
        a*=t/(k+1)
    return np.diag(c,-1)


def score(A,n):
    X=np.linalg.matrix_power(A,n)
    return np.vdot(X,X).real


def pulse(t,m,angles):
    a=np.diag(np.sqrt(np.arange(1,m)),1)
    A=np.zeros((m,m),complex)
    for j in range(angles):
        z=sqrt(t)*np.exp(2j*pi*j/angles)
        V=expm(z*a.T-z.conjugate()*a)
        A+=np.outer(V[:,1],V[:,0].conj())/angles
    return A


def joint(t,m,angles):
    # Independent column construction by a displaced vacuum series and
    # raising. Sample the joint controller angles by integrating each copy
    # before applying the permutation. Build the four-copy cross block.
    a=np.zeros((m,m),complex)
    for j in range(angles):
        z=sqrt(t)*np.exp(2j*pi*j/angles)
        v=np.empty(m,complex)
        v[0]=exp(-t/2)
        for k in range(1,m):
            v[k]=v[k-1]*z/sqrt(k)
        w=np.r_[0,v[:-1]*np.sqrt(np.arange(1,m))]-z.conjugate()*v
        a+=np.outer(w,v.conj())/angles
    # Contract with the cyclic shift by reading only elements that survive.
    ix=np.indices((m,)*4).reshape(4,-1)
    y=np.ones(ix.shape[1],complex)
    for j,A in enumerate([a,a,a.conj().T,a.conj().T]):
        y*=A[ix[j],ix[(j+1)%4]]
    return y.sum().real


def build():
    out=[]
    grid=[]
    for t in settings:
        A=shift(t,48)
        ref=score(A,2)
        for n in range(1,9):
            x=score(A,n)
            out.append(dict(t=t,n=n,levels=n+1,value=x,excess_over_half=x/2))
        for m,j in [(6,4),(6,32),(12,6),(12,32),(22,64)]:
            a=pulse(t,m,j)
            u=score(a,2)
            v=joint(t,m,j)
            d=np.linalg.norm(a-shift(t,m),2)
            err=max(abs(u-ref),abs(v-ref))
            if m==22:
                assert max(d,err)<1.e-9
            grid.append(dict(t=t,m=m,angles=j,direct=u,cycle=v,score_error=err,op_error=d))
    save("tower-data",out)
    save("tower-grid",grid)


def finite():
    rows=[]
    t=.5
    c=np.diag(shift(t,42),-1)
    gaps=np.array([min(abs(x-y) for j,y in enumerate(c) if i!=j)
                   for i,x in enumerate(c)])
    # The high indices have strictly decreasing ratios < 1/2.
    for n in range(2,14):
        prior=min(gaps[:n-1])
        last=c[n-1]
        # Conservative sufficient threshold for the first n-1 singular
        # pairs and then the final link by projecting onto label n.
        def ok(delta):
            if 4*delta>=prior:
                return False
            b=2*delta/(prior-delta)
            return last*sqrt(1-b*b)>delta
        a,b=0.,last
        for _ in range(80):
            x=(a+b)/2
            if ok(x):
                a=x
            else:
                b=x
        # Cut every nth link, not just the first break. A single broken link
        # still leaves an infinite connected tail.
        first=0 if n==2 else n-1
        cut=max(c[first::n])
        w=np.diag(c.copy(),-1)
        for j in range(first,len(c),n):
            w[j+1,j]=0
        assert score(w,n)==0.
        assert abs(cut-np.linalg.norm(shift(t,42)-w,2))<1.e-14
        norm=max(c)
        telescoping=norm*expm1(log1p(np.prod(c[:n]/norm))/n)
        # One intact path beyond the first missing link. Its square can
        # underflow, so retain a lower bound in logarithmic units.
        log_tail=2*np.sum(np.log10(c[n:2*n]))
        rows.append(dict(n=n,prior_gap=prior,last=last,svd=a,telescoping=telescoping,
                         sufficient=max(a,telescoping),broken=cut,
                         ratio=max(a,telescoping)/cut,log10_tail_term=log_tail))
    save("tower-stability",rows)


def counter():
    # Input energies 0,1. Output label energies 0,1,3.
    # Environment coordinates (remaining stock, neutral tag).
    env=np.array([0.,2.,2.])
    energy=np.array([0.,1.,3.])
    U=np.zeros((3,3,2,2))
    U[1,0,0,0]=1.
    U[0,1,0,1]=1.
    U[0,2,1,0]=1.
    U[1,1,1,1]=U[2,0,1,1]=1/sqrt(2)
    V=U.reshape(9,4)
    assert np.linalg.norm(V.T@V-np.eye(4))<1.e-14
    assert np.linalg.norm((energy[:,None]+env[None,:]).reshape(-1,1)*V-V*[1,2,2,3])<1.e-14
    out=[]
    for r in [0.,.2,.5,.8,1.]:
        rho=np.array([[1.,r],[r,1.]])/2
        A=np.einsum("iej,jk,fek->if",U[:,:,1,:],rho,U[:,:,0,:])
        W=score(A,2)
        assert abs(W-r*r/64)<1.e-14
        out.append(dict(r=r,first=A[1,0],second=A[2,1],W=W,plus=(1+W)/2))
    save("tower-controller",out)
    A=shift(.5,20)
    a=A.copy()
    a[2,1]=0.
    P=A[::-1,::-1]
    assert abs(score(P,2)-score(A,2))<1.e-14
    separated=np.kron(np.array([[0.,0.],[1.,0.]]),A)
    rows=[]
    for label,M in [("full",A),("broken",a),("reversed_basis",P),
                    ("independent_pairs",separated),("counts_only",np.zeros_like(A))]:
        rows.append(dict(label=label,norm2=score(M,1),W=score(M,2)))
    save("tower-controls",rows)


def bound():
    # t=1/2, W2 is e^-2 times a positive rational sum.
    def c2(k):
        return F((2*k+1)**2,4**(k+1)*(k+1)*factorial(k)**2)
    u=sum(c2(k)*c2(k+1) for k in range(12))
    tail=2*c2(12)*c2(13)
    v=sum(F((-2)**j,factorial(j)) for j in range(32))
    w=v+F(2**32,factorial(32))
    M=10**13
    low=(u*v*M//1)/1.e13
    high=(-(-(u+tail)*w*M//1))/1.e13
    save("tower-bound",[dict(t=.5,terms=12,tail=float(tail),lower=low,upper=high)])
    n=600000
    bias=.0005
    p=.5+bias
    q=.5+low/2-bias
    cut=int(binom.isf(.01,n,p))+1
    save("tower-test",[dict(blocks=n,uses=4*n,bias=bias,cut=cut,size=binom.sf(cut-1,n,p),
                      miss=binom.cdf(cut-1,n,q))])


if __name__=="__main__":
    build()
    finite()
    counter()
    bound()
