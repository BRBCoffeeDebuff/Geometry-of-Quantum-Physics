"""Setting count for an unresolved two-particle splitter. Reproduce from the repository root."""
from math import acos, factorial, pi, sqrt
import numpy as np
import mpmath as mp
from scipy.linalg import expm
from scipy.stats import unitary_group
from free import save

TOL=1e-10
SEED=250005


def phase_orbit(d,t):
    S = np.diag(np.ones(d-1),-1)
    mixer=expm(t*(S-S.T))
    out=[]
    for j in range(2*d-1):
        phase=np.exp(2j*pi*j*np.arange(d)/(2*d-1))
        out.append(phase[:,None]*mixer*phase[None,:])
    return out


def weyl(d):
    base=np.eye(d)
    return [np.roll(base,r,axis=0)*np.exp(2j*pi*s*np.arange(d)/d)[None,:]
            for r in range(d) for s in range(d)]


def design(d):
    if d==2:
        return [np.eye(2),np.eye(2)[::-1],np.diag([1.,-1.])]
    return phase_orbit(d,acos(3/5)/sqrt(2) if d==3 else .5)


def comparison(ops):
    """Operator from ordinary unitary conjugation of the swap."""
    d=len(ops[0])
    swap=np.eye(d*d).reshape(d,d,d,d).transpose(1,0,2,3).reshape(d*d,d*d)
    mats=[np.kron(np.eye(d),op) for op in ops]
    return sum(A.conj().T@swap@A for A in mats)/len(mats)


def precise(d,t):
    """Different method. Real high-precision block matrices, no complex phase samples."""
    S=mp.matrix(d,d)
    for k in range(1,d):
        S[k,k-1]=1
        S[k-1,k]=-1
    U=mp.expm(t*S)
    candidates=[]
    for r in range(-d+1,d):
        a=max(0,r)
        b=max(0,-r)
        n=d-abs(r)
        B=mp.matrix(n,n)
        for j in range(n):
            for k in range(n):
                B[j,k]=U[j+a,k+b]*U[k+a,j+b]
        candidates.append(mp.eigsy(B,eigvals_only=True)[0])
    return min(candidates)


def margins():
    mp.mp.dps=65
    rows,designs,asym=[],[],[]
    for d in range(2,9):
        for val in ("0","0.1","0.25","0.5","0.8","1.2"):
            x=mp.mpf(val)
            M=comparison(phase_orbit(d,float(x)))
            high=precise(d,x)
            low=np.linalg.eigvalsh(M)[0]
            err=float(abs(high-low))
            assert err<TOL
            rows.append(dict(modes=d,t=float(x),settings=2*d-1,high=mp.nstr(high,18),
                             double=low,error=err,wrong_sign=int(np.sign(low)!=int(mp.sign(high)))))
        for name,test in (("minimal",design(d)),("drop",design(d)[:-1]),("complete",weyl(d))):
            M=comparison(test)
            vals=np.linalg.eigvalsh(M)
            n=len(test)
            g=vals[0]
            cap=(n-d)/(n*(d-1))
            if name=="minimal":
                if d==2:
                    assert abs(g-1/3)<TOL
                if d==3:
                    assert abs(g-.04)<TOL
            if name=="complete":
                assert np.max(abs(M-np.eye(d*d)/d))<TOL
            if name=="drop":
                assert g<TOL
            assert g<=cap+TOL
            designs.append(dict(modes=d,name=name,count=n,margin=g,
                                max_eigen=vals[-1],cap=cap,trace=np.trace(M).real,
                                purity=np.sum(abs(M)**2)))
        # Check the small-angle limit of every block without diagonalizing the full system.
        for r in range(d):
            n=d-r
            leading=np.array([[0 if abs(j-k)>r else
                              1/(factorial(r+j-k)*factorial(r+k-j))
                              for k in range(n)] for j in range(n)])
            lo=np.linalg.eigvalsh(leading)[0]
            assert lo>0
            for x in (mp.mpf(".01"),mp.mpf(".001")):
                S=mp.matrix(d,d)
                for k in range(1,d):
                    S[k,k-1]=1
                    S[k-1,k]=-1
                V=mp.expm(x*S)
                block=np.array([[float(V[j+r,k]*V[k+r,j]/x**(2*r))
                                 for k in range(n)] for j in range(n)])
                asym.append(dict(modes=d,r=r,t=float(x),leading_min=lo,
                                 max_entry_error=np.max(abs(block-leading))))
    save("exchange-margins",rows)
    save("exchange-designs",designs)
    save("exchange-limit",asym)
    print("Full matrix vs 65-digit blocks",max(r["error"] for r in rows))
    print("Signs disagree",[(r["modes"],r["t"]) for r in rows if r["wrong_sign"]])


def physical(c,U,sigma,T):
    """Two labeled slots. Form a (anti)symmetric input in the full path x mode space."""
    d=len(U)
    waves=np.zeros((2*d,2*d),complex)
    waves[:d,d:]=c/sqrt(2)
    waves[d:,:d]=sigma*c.T/sqrt(2)
    change=np.eye(2*d,dtype=complex)
    change[d:,d:]=U
    splitter=np.kron([[sqrt(T),1j*sqrt(1-T)],[1j*sqrt(1-T),sqrt(T)]],np.eye(d))
    G=splitter@change
    out=abs(G@waves@G.T)**2
    if sigma==-1:
        assert max(np.diag(out))<TOL
    counts=out.reshape(2,d,2,d).sum(axis=(1,3))
    ans=np.array([counts[0,0],counts[0,1]+counts[1,0],counts[1,1]])
    assert abs(ans.sum()-1)<TOL
    return ans


def random_vec(n,rng):
    z=rng.normal(size=n)+1j*rng.normal(size=n)
    return z/np.linalg.norm(z)


def particles():
    rng=np.random.default_rng(SEED)
    rows,hidden=[],[]
    pair=np.array([[0.,1.],[-1.,0.]])/sqrt(2)
    for d in (2,3,4):
        tests=design(d)
        M=comparison(tests)
        worst=np.linalg.eigh(M)[1][:,0].reshape(d,d)
        cases=[("minimum",[(1.,worst)])]
        for j in range(32):
            cases.append((f"trial{j}",[(1.,random_vec(d*d,rng).reshape(d,d))]))
        cases.append(("product",[(1.,np.outer(random_vec(d,rng),random_vec(d,rng)))]))
        cases.append(("mixed",[(w,random_vec(d*d,rng).reshape(d,d))
                              for w in rng.dirichlet([1,1,1])]))
        R=unitary_group.rvs(d,random_state=rng)
        for label,ensemble in cases:
            for T in (.5,.58):
                for sign in (1,-1):
                    total=np.zeros(3)
                    maxerr=0.
                    for u,U in enumerate(tests):
                        pred=sum(w*np.vdot(c.ravel(),comparison([U])@c.ravel()).real
                                 for w,c in ensemble)
                        expected=np.array([T*(1-T)*(1+sign*pred),
                                           T*T+(1-T)**2-2*T*(1-T)*sign*pred,
                                           T*(1-T)*(1+sign*pred)])
                        actual=sum(w*physical(c,U,sign,T) for w,c in ensemble)
                        changed=sum(w*physical(R@c@R.T,R@U@R.conj().T,sign,T)
                                    for w,c in ensemble)
                        other=sum(w*physical(np.kron(c,pair),np.kron(U,np.eye(2)),-sign,T)
                                  for w,c in ensemble)
                        err=max(abs(other-actual))
                        maxerr=max(maxerr,max(abs(actual-expected)),max(abs(actual-changed)),err)
                        total+=actual/len(tests)
                        if label=="minimum" and T==.5 and sign==1:
                            hidden.append(dict(modes=d,setting=u,original=actual[1],
                                               reversed_with_pair=other[1],record_error=err))
                    assert maxerr<TOL
                    g=np.linalg.eigvalsh(M)[0]
                    assert (1-2*total[1])*sign>=g-TOL if T==.5 else True
                    rows.append(dict(modes=d,case=label,T=T,sign=sign,both_left=total[0],
                                     split=total[1],both_right=total[2],max_error=maxerr))
    save("exchange-outputs",rows)
    save("exchange-hidden",hidden)
    print("Max two-particle error",max(r["max_error"] for r in rows))


if __name__=="__main__":
    margins()
    particles()
