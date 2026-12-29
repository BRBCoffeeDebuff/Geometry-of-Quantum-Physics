"""41N. Collective second moments on the entire fermion register."""
from itertools import combinations
from math import comb,log,ceil,exp,sqrt
import numpy as np
from scipy.linalg import block_diag
from common import save


def exterior(V):
    # Evaluate all minors independently in the sorted occupation basis.
    d,n=V.shape
    out=np.zeros(2**d,complex)
    rows=np.array(list(combinations(range(d),n)),int)
    out[(1<<rows).sum(axis=1)]=np.linalg.det(V[rows])
    return out


def counts(r):
    ids=np.arange(4**r)
    a=np.array([(m>>r).bit_count() for m in ids])
    n=np.array([m.bit_count() for m in ids])
    return a,n


def matrices(r):
    a,n=counts(r)
    D=len(n)
    plus=np.zeros((D,D),complex)
    for m in range(D):
        for i in range(r):
            if (m>>i)&1 and not ((m>>(i+r))&1):
                j=m^(1<<i)
                sign=(-1)**((j&((1<<(i+r))-1)).bit_count()+(m&((1<<i)-1)).bit_count())
                plus[j^(1<<(i+r)),m]=sign
    X=(plus+plus.T)/2
    Y=(plus-plus.T)/(2j)
    Z=np.diag(a-n*.5)
    assert np.linalg.norm(X@Y-Y@X-1j*Z)<1e-11
    W=X@X+Y@Y-np.diag(.5*n+(r-1)*(a-1)**2)
    return plus,X,Y,W


def settings(r):
    I=np.eye(r)
    return [np.block([[I,I],[-I,I]])/sqrt(2),np.block([[I,I],[1j*I,-1j*I]])/sqrt(2),
            np.eye(2*r)]


def components(r):
    a,n=counts(r)
    t=(a-.5*n)**2-.25*n
    return np.array([t,t,-(r-1)*(a-1)**2])


def spin_spectrum(r,W):
    a,n=counts(r)
    rows=[]
    for u in range(r+1):
        for v in range(r+1):
            sel=np.flatnonzero((a==u)&(n-a==v))
            vals=np.linalg.eigvalsh(W[np.ix_(sel,sel)])
            j=min(u+v,2*r-u-v)/2
            m=(u-v)/2
            hi=j*(j+1)-m*m-(u+v)/2-(r-1)*(u-1)**2
            assert abs(hi-vals[-1])<1e-9
            rows.append(dict(pairs=r,upper=u,lower=v,dim=len(sel),maxspin=j,
                    expected=hi,measured=vals[-1],multiplicity=int(sum(abs(vals-hi)<1e-9))))
    full=np.linalg.eigvalsh(W)
    assert abs(full[-1]-(r-1))<1e-9 and abs(full[-2]-(r-2))<1e-9
    return rows


def random_checks():
    rng=np.random.default_rng(4115)
    rows=[]
    spec=[]
    for r in (2,3,4):
        a,n=counts(r)
        _,X,Y,W=matrices(r)
        spec+=spin_spectrum(r,W)
        values=components(r)
        for h in (0,2):
            d=2*r+h
            rotations=[block_diag(U.conj().T,np.eye(h)) for U in settings(r)]
            for rep in range(70):
                k=rep%(d+1)
                V=np.linalg.qr(rng.normal(size=(d,k))+1j*rng.normal(size=(d,k)))[0]
                f=exterior(V).reshape(-1,4**r)
                score=np.einsum("hi,ij,hj->",f.conj(),W,f).real
                freq=np.array([np.sum(abs(exterior(R@V).reshape(-1,4**r))**2,axis=0)
                               for R in rotations])
                measured=np.sum(freq*values)
                C=V[:2*r]@V[:2*r].conj().T
                B,A,D=C[:r,:r],C[r:,r:],C[r:,:r]
                mean=np.trace(A).real
                var=np.trace(A-A@A).real
                t=abs(np.trace(D))**2-np.trace(A@B).real
                predicted=t-(r-1)*(var+(mean-1)**2)
                Z=a-n*.5
                vz=freq[2]@(Z**2)-(freq[2]@Z)**2
                err=max(abs(score-predicted),abs(score-measured),abs(mean-freq[2]@a),
                    abs(var-(freq[2]@(a**2)-mean**2)),t-(r-1)*var,t-(r-1)*vz,
                    abs((freq[0]@Z**2)-np.linalg.norm(X@f.T)**2),
                    abs((freq[1]@Z**2)-np.linalg.norm(Y@f.T)**2))
                assert err<1.e-9
                rows.append(dict(pairs=r,hidden=h,particles=k,rep=rep,mean=mean,var=var,
                    transverse=t,slack=(r-1)*var-t,fock=score,counts=measured,wick=predicted,error=err))
    save("totals-data",rows)
    save("totals-sectors",spec)


def transform(U):
    # Extend an orbital unitary to every particle sector.
    d=len(U)
    M=np.zeros((2**d,2**d),complex)
    for m in range(2**d):
        M[:,m]=exterior(U[:,[i for i in range(d) if m>>i&1]])
    return M


def examples():
    r=3
    a,n=counts(r)
    plus,X,Y,W=matrices(r)
    ref=np.eye(64)[7]
    target=plus@ref/sqrt(3)
    assert np.linalg.norm(W@target-2*target)<1.e-10
    bases=[transform(U.conj().T) for U in settings(3)]
    O=components(r)
    m=O.min(axis=1)
    widths=np.ptp(O,axis=1)
    prob=widths/widths.sum()
    rewards=m.sum()+(O-m[:,None])/prob[:,None]
    rows=[]
    samples=[]
    noisy=[]
    rng=np.random.default_rng(4116)
    def rho(v):
        return np.outer(v,v.conj())
    def record(name,T):
        dist=np.array([np.diag(R@T@R.conj().T).real for R in bases])
        observed=(dist*O).sum(axis=1)
        p=np.maximum(0.,prob[:,None]*dist)
        p/=p.sum()
        score=(rewards*p).sum()
        F=(target.conj()@T@target).real
        assert max(abs(score-np.trace(T@W).real),abs(score-observed.sum()),score-1-F)<1.e-10
        rows.append(dict(source=name,x=observed[0],y=observed[1],z=observed[2],
               score=score,fidelity=F,lower=max(score-1,0.),no_penalty=observed[:2].sum(),
               repeat_x=2*observed[0]+observed[2],sd=sqrt(max(0.,(p*rewards**2).sum()-score**2))))
        if name in ("wave","incoherent","equal","promise"):
            draw=rng.choice(rewards.ravel(),p=p.ravel(),size=100000)
            for size in [100,625,1000,10000,100000]:
                v=draw[:size]
                samples.append(dict(source=name,n=size,mean=v.mean(),ideal=score,
                        error=abs(v.mean()-score),se=rows[-1]["sd"]/sqrt(size)))
            for loss in (0.,.001,.005,.01,.03,.05,.1):
                # Each occupied mode can be reported empty. Keep all triggers.
                eta=1-loss
                j2=(a-.5*n)**2
                x=eta**2*j2+eta*loss*n/4-eta*n/4
                z=-2*((eta*a-1)**2+eta*loss*a)
                shifted=(dist*np.array([x,x,z])).sum()
                noisy.append(dict(source=name,loss=loss,ideal=score,observed=shifted,
                        shift=shifted-score,missing_zero=(1-loss)*score))
    record("wave",rho(target))
    record("incoherent",np.diag(abs(target)**2))
    record("reference",rho(ref))
    record("promise",.95*rho(target)+.05*rho(ref))
    record("empty",rho(np.eye(64)[0]))
    record("full",rho(np.eye(64)[-1]))
    record("two_particles",rho(plus@np.eye(64)[3]/sqrt(2)))
    curve=[]
    for x in np.linspace(0,1,121):
        v=exterior(np.vstack([np.sqrt(1-x)*np.eye(r),np.sqrt(x)*np.eye(r)]))
        g=(v.conj()@W@v).real
        t=np.linalg.norm(X@v)**2+np.linalg.norm(Y@v)**2-r/2
        assert abs(g+2*(3*x-1)**2)<1.e-9
        curve.append(dict(x=x,score=g,sans_penalty=t,variance=3*x*(1-x),
                          one_promotion=3*x*(1-x)**2))
        if abs(x-1/3)<1.e-12:
            record("equal",rho(v))
    save("totals-sources",rows)
    save("totals-sampling",samples)
    save("totals-loss",noisy)
    save("totals-curve",curve)
    span=np.ptp(rewards)
    mid=.9
    gap=mid-.05
    size=ceil(log(100)*span**2/(2*gap**2))
    save("totals-test",[dict(px=prob[0],py=prob[1],pz=prob[2],low=rewards.min(),
        high=rewards.max(),mid=mid,bias=.05,n=size,risk=exp(-2*size*(gap/span)**2),
        previous=exp(-2*(size-1)*(gap/span)**2))])


if __name__=="__main__":
    random_checks()
    examples()
