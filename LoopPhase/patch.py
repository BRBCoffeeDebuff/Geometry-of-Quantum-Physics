"""29R. A cyclic recorder, a missing patch and unrestricted common recovery."""
from math import pi,cos,sin,sqrt
import numpy as np
from scipy.linalg import block_diag
from scipy.stats import unitary_group
from common import save
from null_cost import gate

SEED=2912181
TOL=1.e-9


def norm1(a):
    return np.linalg.svd(a,compute_uv=False).sum()


def right_optimum(M):
    l,_,r=np.linalg.svd(M)
    return (l@r).conj().T


def example(n,f):
    a=cos(pi/n)
    # Rows are inaccessible coordinates E, columns belong to accessible A.
    # Use the same dimensions and phase operator for all cases.
    Z=np.diag([1.,-1.,1.,-1.])
    t=(f-a)/(1-a)
    p=1. if f==a else (1+sqrt(max(0.,1-f*f))/sin(pi/n))/2
    H=np.array([[1.,1.],[1.,-1.]])/sqrt(2)
    hi=block_diag(H@np.diag(np.sqrt([p,1-p]))@H.T,np.zeros((2,2)))
    lo=block_diag(np.ones((2,2))*sqrt(1-t)/2,np.eye(2)*sqrt(t/2))
    return Z,lo,hi


def instrument(n,Z,M):
    # M is a normalized amplitude matrix. rho_E = M M*, not M* M.
    I=np.eye(len(Z))
    P,Q=(I+Z)/2,(I-Z)/2
    phase=np.exp(2j*pi/n)
    U=P+phase*Q
    X=M.conj().T@Z@M
    v,W=np.linalg.eigh(X)
    V=(W*np.where(v>=0,1.,phase.conjugate()))@W.conj().T
    raw=np.array([np.linalg.matrix_power(U,j)@M for j in range(n)])
    out=np.array([r@np.linalg.matrix_power(V,j) for j,r in enumerate(raw)])
    F=norm1(M.conj().T@U@M)
    D=norm1(X)
    a=cos(pi/n)
    if abs(F-a)<1.e-14 and D<1.e-13:
        F=a  # avoid taking a square root of the roundoff at the balanced endpoint
    optimum=a*a+(1-a*a)*D
    lo=(1+a)*F-a
    hi=a*a+sin(pi/n)*sqrt(max(0.,(F-a)*(F+a)))
    assert lo<=optimum+TOL and optimum<=hi+TOL,(n,F,D,lo,hi,optimum)
    return raw,out,dict(pair=F,D=D,common=optimum,lower=lo,upper=hi)


def contrast(M):
    n=len(M)
    return sum(np.vdot(M[j],M[(j+1)%n]).real for j in range(n))/n


def gram(M):
    h=M.reshape(len(M),-1)
    return h.conj()@h.T


def direct(M):
    # Propagate all four phases, discard both auxiliary registers, then analyze.
    n=len(M)
    out=[]
    for j in range(n):
        k=(j+1)%n
        for z in (1.,1j,-1.,-1j):
            psi=(np.eye(n)[j]+z*np.eye(n)[k])/sqrt(2)
            wave=psi[:,None,None]*M
            rho=np.einsum("abc,dbc->ad",wave,wave.conj())
            assert abs(np.trace(rho)-1)<TOL
            other=psi.copy()
            other[k]*=-1
            out.append((psi.conj()@rho@psi-other.conj()@rho@other).real)
    return float(np.mean(out))


def tagged(M):
    v=[]
    n=len(M)
    for j in range(n):
        k=(j+1)%n
        a=M[j].conj().T@M[k]
        v.append(direct(np.array([M[j],M[k]@right_optimum(a)])))
    return np.mean(v)


def devices():
    rows=[]
    for n in (3,4,5,8,13,32):
        a=cos(pi/n)
        for t in (0.,.05,.25,.5,.9,1.):
            f=a+(1-a)*t
            Z,lo,hi=example(n,f)
            for name,M in (("lower",lo),("upper",hi)):
                raw,out,row=instrument(n,Z,M)
                assert abs(row["pair"]-f)<TOL
                assert abs(row["common"]-row[name])<TOL
                if name=="lower":
                    before=gram(raw)
                else:
                    assert np.max(abs(gram(raw)-before))<TOL
                restored=np.repeat(M[None,:,:],n,axis=0)
                d=direct(out)
                b=tagged(raw)
                assert abs(b-f)<TOL and abs(d-row["common"])<TOL and abs(direct(restored)-1)<TOL
                rows.append(dict(n=n,t=t,case=name,**row,raw=direct(raw),tagged=b,propagated=d,
                                 all_access=direct(restored),gap=f-d))
    save("patch-data",rows)


def random_checks():
    rng=np.random.default_rng(SEED)
    rows=[]
    for n in (3,4,5,8,13):
        for d in (2,3,4,7):
            for j in range(12):
                Z=np.diag(2*(np.arange(d)<=j%(d-1)).astype(float)-1)
                r=1+j%d
                M=rng.normal(size=(d,r))+1j*rng.normal(size=(d,r))
                M/=np.linalg.norm(M)
                raw,out,row=instrument(n,Z,M)
                H=unitary_group.rvs(d,random_state=rng)
                W=unitary_group.rvs(r,random_state=rng) if r>1 else np.array([[1j]])
                flipped=instrument(n,-H@Z@H.conj().T,H@M@W)[2]
                err=max(abs(row[k]-flipped[k]) for k in ("common","pair","D"))
                assert err<TOL and abs(contrast(out)-row["common"])<TOL
                if r==1:
                    assert abs(row["upper"]-row["common"])<1.e-8
                b=tagged(raw)
                assert abs(b-row["pair"])<TOL
                # An arbitrary phase convention on each accessible part can be undone.
                phases=np.exp(2j*pi*rng.random(n))
                rotated=out*phases[:,None,None]
                assert abs(contrast(rotated*phases[:,None,None].conj())-row["common"])<TOL
                rows.append(dict(n=n,d=d,rank=r,run=j,**row,symmetry_error=err,check_pair=b,
                                 raw=contrast(raw),uncorrected_phase=contrast(rotated)))
    save("patch-random",rows)


def test():
    Z,lo,hi=example(3,5/8)
    raw,out,row=instrument(3,Z,hi)
    _,other,_=instrument(3,Z,lo)
    c=direct(out)
    q=direct(other)
    # Unobserved perfect record of j with probability r, or independent phase noise.
    def copy(r):
        flag=np.column_stack((np.full(3,sqrt(1-r)),sqrt(r)*np.eye(3)))
        return (out[:,:,:,None]*flag[:,None,None,:]).reshape(3,len(Z),-1)
    full=direct(copy(1))
    early=direct(copy(.25))
    same=direct(copy(1-q/c))
    # Random roots of unity on each slot implement a dephasing channel.
    phases=np.exp(2j*pi*np.outer(np.arange(3),np.arange(3))/3)
    noise=np.mean([direct(out*u[:,None,None]) for u in phases])
    assert abs(noise)<TOL and abs(full)<TOL and abs(same-q)<TOL
    values={"upper":c,"lower":q,"untouched_copy":full,"quarter_record":early,
            "matched_record":same,"ignore_A":direct(raw),"pair_leak":tagged(raw),
            "random_phase":noise,"quarter_phase":.75*c+.25*noise,"all_access":1.}
    assert abs(early-values["quarter_phase"])<TOL
    def measured(v):
        return .5+.90*(1-2*.02)*v/2
    b=.003
    g=gate("upper_vs_quarter_record",measured(early)+b,measured(c)-b,.01,.95,b)
    save("patch-cost",[g])
    rng=np.random.default_rng(SEED+1)
    rows=[]
    for key,v in values.items():
        y=rng.binomial(g["launches"],measured(v),size=20000)
        rows.append(dict(control=key,contrast=v,ideal=(1+v)/2,measured=measured(v),
                         batches=len(y),simulated=y.mean()/g["launches"],
                         pass_fraction=np.mean(y>=g["cutoff"])))
    save("patch-trials",rows)


if __name__=="__main__":
    devices()
    random_checks()
    test()
