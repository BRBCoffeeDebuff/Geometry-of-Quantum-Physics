"""41M. Count matched occupations in six orbitals with every spectator traced out."""
from itertools import combinations
from math import sqrt,pi,exp,ceil,log
import numpy as np
from scipy.linalg import block_diag
from common import save


def frames():
    j,l=np.indices((3,3))
    return [np.eye(3,dtype=complex)]+[np.exp(2j*pi*(k*j*j+j*l)/3)/sqrt(3)
                                   for k in range(3)]


def test_operator(A,B):
    # A acts on occupied orbitals, B on empty. K -> B^* K A.
    vec=np.stack([np.outer(B[:,l],A[:,l].conj()).ravel() for l in range(3)])
    return vec.T@vec.conj()


def rotations(U):
    return np.vstack((np.diag(np.cos(U)),np.diag(np.sin(U))))


def direct(V):
    # Rows 0..2 occupied at reference, 3..5 empty, remaining rows unobserved.
    # Leave the empty orbital in the vacated determinant slot for the sign.
    d,n=V.shape
    out=[]
    for hidden in combinations(range(6,d),n-3):
        K=np.empty((3,3),complex)
        for i in range(3):
            for j in range(3):
                rows=[0,1,2]+list(hidden)
                rows[j]=i+3
                K[i,j]=np.linalg.det(V[rows,:])
        out.append(K.ravel())
    K=np.array(out)
    return K.T@K.conj()


def via_occupations(V,A,B):
    # Reduced one-body correlation matrix in the selected detector basis.
    Z=block_diag(A,B).conj().T@V[:6,:]
    C=Z@Z.conj().T
    vals=[]
    for i in range(3):
        for j in range(3):
            bits=np.array([1,1,1,0,0,0])
            bits[j]=0
            bits[3+i]=1
            vals.append(-np.linalg.det(C-np.diag(1-bits)).real)
    a=np.array(vals).reshape(3,3)
    return np.trace(a),a.sum()


def check():
    bases=frames()
    O=np.stack([test_operator(U,U) for U in bases])
    W=(np.eye(3)/sqrt(3)).ravel()
    P=np.outer(W,W)
    assert np.linalg.norm(O.sum(axis=0)-np.eye(9)-3*P)<1.e-10
    rows=[]
    samples=[]
    rng=np.random.default_rng(4113)
    for d,n in [(6,3),(8,3),(8,4),(10,5),(10,6)]:
        for rep in range(100):
            V=np.linalg.qr(rng.normal(size=(d,n))+1j*rng.normal(size=(d,n)))[0]
            T=direct(V)
            p=np.trace(T).real
            F=np.vdot(W,T@W).real
            rates=np.einsum("lij,ji->l",O,T).real
            err=max(abs((4*rates.mean()-p)/3-F),F-4/9)
            for h,U in enumerate(bases):
                hit,mass=via_occupations(V,U,U)
                err=max(err,abs(hit-rates[h]),abs(mass-p),rates[:h+1].mean()-(h+3)/(3*(h+1)))
            assert err<1.e-9
            samples.append(dict(d=d,n=n,rep=rep,valid=p,matched=rates.mean(),fidelity=F,
                                inferred=(4*rates.mean()-p)/3,error=err))
    save("six-data",samples)
    def record(label,T):
        p=np.trace(T).real
        F=np.vdot(W,T@W).real
        scores=np.einsum("lij,ji->l",O,T).real
        for k in range(1,5):
            hit=scores[:k].mean()
            rows.append(dict(source=label,frames=k,valid=p,matched=hit,nonmatch=p-hit,
                    other=1-p,conditional=hit/p if p>1.e-14 else "",local=F,free_cap=(k+2)/(3*k)))
    record("target",P)
    record("target_hidden_excitation",P)
    record("incoherent",np.diag(W**2))
    record("uniform_pairs",np.eye(9)/9)
    record("single_swap",direct(rotations([pi/2,0,0])))
    record("three_rotations",direct(rotations(np.full(3,np.arcsin(1/sqrt(3))))))
    record("reference",direct(rotations(np.zeros(3))))
    record("two_swaps",direct(rotations([pi/2,pi/2,0.])))
    record("target_95",.95*P)
    save("six-sources",rows)
    scan=[]
    for x in np.linspace(.0,1.,101):
        V=rotations(np.full(3,np.arcsin(sqrt(x))))
        T=direct(V)
        hit=np.mean([via_occupations(V,U,U)[0] for U in bases])
        p=np.trace(T).real
        assert max(abs(hit-3*x*(1-x)**2),abs(hit-p))<1.e-9
        scan.append(dict(prob=x,valid=p,score=hit,kept=hit/p if p>1.e-12 else ""))
    save("six-curve",scan)


def controls():
    W=(np.eye(3)/sqrt(3)).ravel()
    ref=np.mean([test_operator(U,U) for U in frames()],axis=0)
    rows=[]
    for phase in [0.,.01,.02,.05,.2,.5,pi/2,pi]:
        R=np.diag([np.exp(1j*phase),1,1])
        for kind in ["upper","both","conjugate","lost_choice"]:
            ops=[]
            for i,U in enumerate(frames()):
                A,B=U,U
                if kind=="upper" and i==2:
                    B=R@U
                if kind=="both" and i==2:
                    A=B=R@U
                if kind=="conjugate":
                    A=U.conj()
                if kind=="lost_choice":
                    A=B=np.eye(3)
                ops.append(test_operator(A,B))
            S=np.mean(ops,axis=0)
            delta=np.linalg.norm(S-ref,ord=2)
            rows.append(dict(error_kind=kind,phase=phase,target=np.vdot(W,S@W).real,
                        swap=S[0,0].real,bias_bound=delta))
    save("six-errors",rows)
    rows=[]
    rng=np.random.default_rng(4114)
    for name,hit,other in [("target",1.,0.),("mixture",.5,.5),("rotations",4/9,0.)]:
        draws=rng.choice([1,2,3],p=[hit,other,1-hit-other],size=100000)
        for n in [100,1000,10000,100000]:
            test=draws[:n]
            p=np.mean(test==1)
            q=np.mean(test<=2)
            rows.append(dict(source=name,n=n,true_score=hit,observed=p,error=abs(p-hit),
                   conditional=p/q if q else "",nominal_sd=sqrt(hit*(1-hit)/n)))
    save("six-sampling",rows)
    a,b=.5,.95
    t=(a+b)/2
    gap=(b-a)/2-.02
    n=ceil(log(100)/(2*gap**2))
    save("six-test",[dict(low=a,high=b,midpoint=t,bias=.02,n=n,cut=int(n*t)+1,
                  risk=exp(-2*n*gap**2),previous=exp(-2*(n-1)*gap**2))])


if __name__=="__main__":
    check()
    controls()
