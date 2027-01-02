"""48N. Compare a common phase against separately randomized delayed pieces."""
from itertools import permutations,product
from math import pi,sqrt,factorial
from collections import defaultdict
import numpy as np
from scipy.stats import binom
from common import save


def C(m,phi):
    B=np.eye(m+1,m,dtype=complex)
    B[1:]+=np.diag(np.exp(1j*np.r_[phi,0.]))
    return B/2


def power(T,k):
    out=T
    for j in range(k-1):
        out=np.kron(out,T)
    return out


def antisymmetric(m,k):
    F=np.zeros((m,)*k)
    for t in permutations(range(k)):
        inv=sum(u>v for i,u in enumerate(t) for v in t[i+1:])
        F[t]=(-1)**inv/sqrt(factorial(k))
    return F.ravel()


def compare(m,k):
    blocks=defaultdict(list)
    for i,t in enumerate(product(range(m),repeat=k)):
        blocks[tuple(sorted(t))].append(i)
    base=C(m,np.zeros(m-1))
    H=power(base.conj().T@base,k)
    target=np.zeros_like(H)
    V=np.zeros((m**k,len(blocks)))
    evidence=[]
    for r,(t,idx) in enumerate(blocks.items()):
        s=np.ix_(idx,idx)
        V[idx,r]=1/sqrt(len(idx))
        target[s]=H[s]
        A=H[s]
        a=np.linalg.eigvalsh(A)[0]
        h=A.sum().real/len(idx)
        det=float(np.linalg.det((base.conj().T@base)[np.ix_(t,t)]).real)
        permanent=float(sum(np.prod([(base.conj().T@base)[i,j] for i,j in zip(t,u)])
                            for u in set(permutations(t))).real)
        assert abs(permanent-h)<1.e-10
        assert a>=(k+1)/4**k-1.e-10 and h>=.5**k-1.e-10
        evidence.append(dict(M=m,k=k,slots=str(t),least=a,symmetric=h,repeated_det=det))
    rows=[]
    psi=antisymmetric(m,k)
    for rule in ['constant','signs','short','full']:
        q=dict(constant=k+1,signs=2,short=k,full=k+1)[rule]
        A=np.zeros_like(H)
        n=0
        for angles in product(range(q),repeat=(1 if rule=='constant' else m-1)):
            ph=np.array(angles)*2*pi/q
            B=C(m,np.broadcast_to(ph,(m-1,)))
            A+=power(B.conj().T@B,k)
            n+=1
        A/=n
        a=np.linalg.eigvalsh(A)[0]
        h=np.linalg.eigvalsh(V.T@A@V)[0]
        if rule=="full":
            assert abs(h-.5**k)<1.e-8 and abs(a-(k+1)/4**k)<1.e-8
            assert np.max(abs(A-target))<1.e-8
        if rule in ("signs","short"):assert h<.5**k-1.e-9
        assert abs(psi@A@psi-(k+1)/4**k)<1.e-8
        rows.append(dict(M=m,k=k,rule=rule,patterns=n,any_label=a,single_label=h,
                         error=np.max(abs(A-target)),antisymmetric=(psi@A@psi).real))
    rng=np.random.default_rng(4814+10*k+m)
    for ph in rng.uniform(-pi,pi,(10,m-1)):
        B=power(C(m,ph),k)
        assert abs(np.linalg.norm(B@psi)**2-(k+1)/4**k)<1.e-8
    return rows,evidence


def test():
    rows=[]
    for model,bound in [("unspecified",4/64),("single",1/8)]:
        a=.001
        b=bound*.9**3-.001
        for n in range(1,1000):
            cut=int(binom.ppf(.99,n,a))+1
            alpha=binom.sf(cut-1,n,a)
            beta=binom.cdf(cut-1,n,b)
            if max(alpha,beta)<.01:break
        assert max(alpha,beta)<.01
        rows.append(dict(model=model,n=n,cut=cut,alpha=alpha,beta=beta,low=a,high=b))
    save("slotphase-test",rows)


if __name__=="__main__":
    rows=[]
    blocks=[]
    for m,k in [(2,2),(4,2),(3,3),(4,3),(4,4)]:
        a,b=compare(m,k)
        rows.extend(a)
        blocks.extend(b)
    save("slotphase-data",rows)
    save("slotphase-blocks",blocks)
    save("slotphase-bounds",[dict(k=k,common=2/4**k,arbitrary=(k+1)/4**k,
                                  symmetric=1/2**k) for k in range(2,11)])
    test()
