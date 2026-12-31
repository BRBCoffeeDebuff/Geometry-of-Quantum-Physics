"""45Y. Two passes, one setting, and the spectrum of an attenuator."""
from math import exp,pi,cos,sqrt,log
import numpy as np
from numpy.polynomial import Polynomial
from common import save


def polynomial(s):
    z=Polynomial([0.,1.])
    return (1-z)*(z-s*s)*(z-s)**2


def optical(rng,n,k,s):
    # Use a rotated subspace in the laboratory basis.
    def rand(d):
        return rng.normal(size=d)+1j*rng.normal(size=d)
    V=np.linalg.qr(rand((n,k)))[0]
    P=V@V.conj().T
    Q=np.eye(n)-P
    H=P+sqrt(s)*Q
    U=sqrt(s)*P+Q
    T=np.kron(H.conj(),H)
    D=T@T
    sig,basis=np.linalg.eigh(D)
    roots=np.array([1.,s,s*s])
    delta=np.abs(sig[:,None]-roots)
    idx=delta.argmin(axis=1)
    eigerr=delta.min(axis=1).max()
    assert np.array_equal(np.bincount(idx,minlength=3),[k*k,2*k*(n-k),(n-k)**2])
    rev=np.linalg.norm(np.kron(U.conj(),U)@T-s*np.eye(n*n))
    mass=moment=weight=limit=affinity=0.
    for j in range(42):
        def pure():
            v=rand(n)
            return v/np.linalg.norm(v)
        x,y=pure(),pure()
        if j in (0,1):
            x=(P if j==0 else Q)@x
            x/=np.linalg.norm(x)
        rho=np.outer(x,x.conj()).reshape(-1,order="F")
        a=basis.conj().T@rho
        p=np.linalg.norm(P@x)**2
        q=np.linalg.norm(P@y)**2
        w=np.bincount(idx,weights=abs(a)**2,minlength=3)
        weight=max(weight,np.max(abs(w-[p*p,2*p*(1-p),(1-p)**2])))
        d=x.copy()
        terms=[]
        for m in range(5):
            target=p+s**m*(1-p)
            mass=max(mass,abs(np.linalg.norm(d)**2-target))
            # Direct optical return after 2m traversals
            back=abs(np.vdot(x,np.linalg.matrix_power(H,2*m)@x))**2
            terms.append(back)
            moment=max(moment,abs(back-np.dot(sig**m,abs(a)**2)))
            d=H@d
        moment=max(moment,abs(polynomial(s).coef@terms))
        end=basis[:,idx==0]@a[idx==0]
        px=P@x
        limit=max(limit,np.linalg.norm(end.reshape((n,n),order="F")-np.outer(px,px.conj())))
        affinity=max(affinity,abs(np.vdot(x,y))**2-(sqrt(p*q)+sqrt(max(0.,(1-p)*(1-q))))**2)
    assert max(rev,eigerr,weight,mass,moment,limit,affinity)<1e-9
    return dict(n=n,k=k,s=s,states=42,reverse=rev,eigen=eigerr,mass=mass,
                moment=moment,weight=weight,shutter=limit,affinity=max(0.,affinity))


def realmap(s,theta=0.,visibility=1.,swap=False):
    # Trace coordinates followed by sqrt(2) times the real and imaginary coherence.
    c,d=np.cos(theta),np.sin(theta)
    A=np.diag([1.,s,0.,0.])
    A[2:,2:]=sqrt(s)*visibility*np.array([[c,-d],[d,c]])
    if swap:
        J=np.eye(4)[[1,0,2,3]]
        J[3,3]=-1.
        A=J@A@J
    return A


def examples():
    s=1/3
    rows=[]
    x=np.array([.5,.5,sqrt(.5),0.])
    for name,theta,v in [("ordinary",0.,1.),("sign",pi,1.),
                         ("logphase",pi/4,1.),("hidden_mark",0.,.8)]:
        T=realmap(s,theta,v)
        U=realmap(s,theta,v,True)
        R=realmap(sqrt(s),theta/2,sqrt(v))
        assert np.linalg.norm(R@R-T)<1.e-12
        d=T@T
        gains=np.array([x@np.linalg.matrix_power(d,j)@x for j in range(5)])
        row=dict(case=name,phase=theta,phase_per_log=theta/log(s),visibility=v,
                 reverse_error=np.linalg.norm(U@T-s*np.eye(4)),
                 asymmetric=np.linalg.norm(T.T-T),one=x@T@x,same=x@d@x,
                 opposite=x@U@T@x,power=(d@x)[:2].sum(),
                 moment_test=polynomial(s).coef@gains)
        rows.append(row)
    assert abs(rows[2]["same"]-5/18)<1.e-12
    assert rows[3]["moment_test"]>0 and rows[3]["reverse_error"]>.1
    save("twodimmers-controls",rows)
    rows=[]
    for s in (1/30,.2,1/3,.6,.9,.99,.999):
        h=(s-s*s)/4
        f=polynomial(s)
        # Evaluate the small denominators in factored form.
        lo=min((1-t)*(t-s*s)*(t-s)**2 for t in (s*s+h,s-h,s+h,1-h))
        factor=np.sum(abs(f.coef[1:]))/lo
        rows.append(dict(s=s,width=h,minimum=lo,factor=factor,
                         allowance_for_one_percent=.01/factor))
    save("twodimmers-stability",rows)


def rail():
    rows=[]
    for p in (.25,.5,.8,1.):
        x=np.sqrt([p,1-p])
        s=1/3
        for theta in (0.,pi/6,pi/4,pi/2,pi):
            h=sqrt(s)*np.exp(1j*theta)
            A=np.diag([1.,h])
            B=np.diag([h,1.])
            for kind,H in [("same",A),("opposite",B)]:
                y=H@(A@x)
                back=abs(np.vdot(x,y))**2
                power=np.linalg.norm(y)**2
                want=s if kind=="opposite" else p*p+s*s*(1-p)**2+2*p*(1-p)*s*cos(2*theta)
                assert abs(back-want)<1.e-12
                rows.append(dict(p=p,phase=theta,placement=kind,returned=back,
                                 other=power-back,lost=1-power))
    save("twodimmers-rail",rows)
    # Independent tolerance on the extra common phase error in the pair.
    null_lo=(.49+.51*.332)**2-.334-.5*.334*(1-cos(.03))
    alt_hi=.51**2+(.334*.51)**2+.5*.334*.03-.332
    lower=.8*null_lo-.01
    upper=.8*alt_hi+.01
    cut=.03
    assert lower>cut>upper
    save("twodimmers-test",[dict(n=n,total=2*n,lower=lower,upper=upper,cut=cut,
              size=exp(-n*(lower-cut)**2),miss=exp(-n*(upper-cut)**2))
              for n in (1800,2400,2600,2800,3000,3200)])


if __name__=="__main__":
    rng=np.random.default_rng(4525)
    save("twodimmers-data",[optical(rng,n,k,s) for n,k in ((2,1),(4,2),(7,3),(9,7))
                            for s in (.2,1/3,.9,.999)])
    examples()
    rail()
