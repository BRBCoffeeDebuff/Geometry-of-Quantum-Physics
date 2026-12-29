"""40H. Finite accuracy, a dark port and a conserved supply."""
from math import sqrt,exp,expm1,pi
import numpy as np
from scipy.stats import binom
from anglecost import coefficients,cost
from common import save

ts=[.05,.1,.01,.001,.00001,.025,.0001]


def inputs(t):
    P=-expm1(-t)
    L=t*exp(-t)
    U=P+(1-t)*L
    return P,U,L


def threshold(P,U,L):
    return P+(1-P)*(U-P)/(U-P+L)


def dark_bound(s,P,U,L):
    # Use P as upper, U and L as lower. Valid on the decreasing branch.
    if s<U:
        return float("inf")
    assert P<U and s<=threshold(P,U,L)+1.e-13
    if 1-s<L:
        return float("inf")
    return .25*((L/(sqrt(1-s)+sqrt(max(0,1-s-L))))**2+
                ((U-P)/(sqrt(s-P)+sqrt(max(0,s-U))))**2)


def first(a,b,f,cap):
    if f(a)<=cap:
        return a
    for j in range(80):
        m=(a+b)*.5
        if f(m)>cap:
            a=m
        else:
            b=m
    return b


def lower(t,eps):
    P,U,L=inputs(t)
    P+=eps
    U-=eps
    L-=eps
    if P>=U or L<=0:
        return max(0.,U)
    z=threshold(P,U,L)
    if eps==0:
        return z
    d=exp(-t)*t*t/4
    assert dark_bound(z,P,U,L)<=d+eps+1.e-14
    return first(U,z,lambda s:dark_bound(s,P,U,L),d+eps)


def gap(s,P,U,L):
    # Half diamond distance from a pure loss of no-change coherence.
    h=sqrt(max(0,s-P)*max(0,1-s-L))+sqrt(max(0,s-U)*(1-s))
    det=((1-s)*(U-P)-(s-P)*L)/h
    c=sqrt(max(0,(s-P)*(s-U)))+sqrt((1-s)*(1-s-L))
    return det*det/(2*(sqrt((1-P)*(1-U-L))+c))


def design(t,eps):
    P,U,L=inputs(t)
    z=threshold(P,U,L)
    s=z if not eps else first(U,z,lambda s:gap(s,P,U,L),eps)
    return s,t+(s-P)/(1-t),gap(s,P,U,L) if eps else 0.


def limit(lam):
    return .5/(1+4*lam+sqrt(4*lam*(1+4*lam)))


def build():
    rows=[]
    for t in ts:
        P,U,L=inputs(t)
        for tag,eps in [("exact",0.),("tight",t**3),("small",t*t/16),
                        ("quarter",t*t/4),("unit",t*t),("loose",t**1.5)]:
            s,mean,err=design(t,eps)
            low=lower(t,eps)
            assert err<=eps+1.e-14 and low<=s+1.e-12 and s<=mean+1.e-12
            if not eps:
                assert abs(mean-cost(t))<1.e-13
            actual=dark_bound(s,P,U,L)
            assert abs(actual-err-exp(-t)*t*t/4)<1.e-11
            rows.append(dict(t=t,law=tag,eps=eps,lam=eps/t**2,lower=low,
                        nonempty=s,mean=mean,error=err,dark=actual,
                        ideal_dark=exp(-t)*t*t/4,profile=limit(eps/t**2),exact=cost(t),
                        counts=t+L,counts_error=gap(U,P,U,L),omit_lower=U+L,
                        random_mix_lower=max(0.,1-mean/cost(t))*(U+L)))
    save("accuracy-data",rows)
    out=[]
    for t in [.05,.005,.00005]:
        for lam in np.logspace(-3,1,81):
            s,mean,err=design(t,t*t*lam)
            out.append(dict(t=t,lam=lam,profile=limit(lam),lower=lower(t,t*t*lam),mean=mean))
    save("accuracy-curve",out)


def channel(t,s,m):
    # Array of Choi columns, one for each stock and actual number change.
    a=coefficients(t,m-2)
    p,q=(a*a).T
    h=(s-p[2:].sum())/sum(q[2:]-p[2:])
    b=p[2:]+h*(q[2:]-p[2:])
    assert np.all(b>=q[2:]-1.e-12)
    blocks=[]
    for j in range(m-1):
        weight=1-s if j==0 else b[j-1]
        k=-1 if j==0 else j
        z=np.zeros((m,2),complex)
        for n in range(2):
            if k+n>=0:
                z[k+n,n]=a[k+1,n]
        blocks.append(z.ravel())
        rest=weight-(a[k+1]**2)
        assert min(rest)>-1.e-12
        z=np.zeros((m,2),complex)
        z[0,0],z[1,1]=np.sqrt(np.maximum(rest,0))
        blocks.append(z.ravel())
    Y=np.array(blocks)
    return Y.T@Y.conj(),np.arange(1,m-1)@b


def propagated(t,m,angles):
    # Independent small oscillator, exponentiated separately by drive angle.
    from scipy.linalg import expm
    a=np.diag(np.sqrt(np.arange(1,m)),1)
    Y=[]
    for j in range(angles):
        z=sqrt(t)*np.exp(2j*pi*j/angles)
        Y.append(expm(z*a.T-z.conjugate()*a)[:,:2].ravel())
    Y=np.array(Y)
    return Y.T@Y.conj()/angles


def check():
    out=[]
    for t in ts:
        for m,n in [(6,4),(6,32),(14,8),(14,32),(22,64)]:
            B=propagated(t,m,n)
            for lam in [1/16,1]:
                s,mean,err=design(t,t*t*lam)
                C,mu=channel(t,s,m)
                # Output-reference basis uses input-label reference indices.
                dark=np.zeros(2*m)
                dark[0],dark[3]=.5,-.5
                actual=(dark@C@dark).real
                target=(dark@B@dark).real
                dist=[]
                for x in [0.,.1,.25,.5,.7,1.]:
                    for ov in [0.,.6,1.]:
                        R=np.array([[sqrt(x),sqrt(1-x)*ov],[0.,sqrt((1-x)*(1-ov*ov))]])
                        P=np.kron(np.eye(m),R)
                        D=P@(C-B)@P.T
                        dist.append(abs(abs(np.linalg.eigvalsh(D)).sum()/2-2*err*sqrt(x*(1-x))))
                d=max(dist)
                bias=max(abs(mu-mean),abs(actual-err-exp(-t)*t*t/4),
                         abs(target-exp(-t)*t*t/4),d)
                if m==22:
                    assert bias<1.e-8,(t,lam,bias)
                out.append(dict(t=t,lam=lam,levels=m,angles=n,dist_error=d,ideal=target,
                                actual=actual,mean=mu,max_error=bias))
    save("accuracy-grid",out)


def test():
    s=.18
    P,U,L=inputs(.05)
    D=exp(-.05)*.05**2/4
    bound=dark_bound(s,.052,.09,.045)
    assert bound>.0009
    # Upper or lower one-sided rate tests as appropriate.
    out=[]
    for name,x,y,b,n,high in [("P",.052,P,.0005,300000,False),
            ("U",.09,U,.0005,300000,True),("L",.045,L,.0005,300000,True),
            ("dark",.0009,D,.00005,500000,False)]:
        if high:
            cut=int(binom.isf(.05/4,n,x+b))+1
            risk=binom.sf(cut-1,n,x+b)
            miss=binom.cdf(cut-1,n,y-b)
        else:
            cut=int(binom.ppf(.05/4,n,x-b))-1
            risk=binom.cdf(cut,n,x-b)
            miss=binom.sf(cut,n,y+b)
        out.append(dict(name=name,n=n,bias=b,comparison=x,ideal=y,
                direction="at_least" if high else "at_most",cut=cut,size=risk,miss=miss,bound=bound))
    save("accuracy-test",out)
    print("risk and miss sums",sum(r["size"] for r in out),sum(r["miss"] for r in out))


if __name__=="__main__":
    build()
    check()
    test()
