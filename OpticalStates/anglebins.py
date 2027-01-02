"""51V. Distinguish the optimal quantization of one angle from a direct detector."""
from math import pi
import numpy as np
from scipy.linalg import eigh
from scipy.special import roots_legendre
from scipy.optimize import brentq
from common import save


def trial(n,m,k,B,compressed=True):
    j=np.arange(n)
    d=j[:,None]-j
    S=np.sinc(d/m)/m
    if compressed:
        S*=np.sinc(d/k)
    else:
        assert n<=k
    W=np.eye(n)-S
    def solve(t):
        v,F=eigh(np.diag(j)+t*W,subset_by_index=[0,0])
        c=F[:,0]
        return (c*c)@j,c,v[0]
    t=brentq(lambda t:solve(t)[0]-B+1.e-10,0.,32.)
    value,c,R=solve(t)
    assert value<=B and R<n
    upper=c@W@c
    low=None
    if compressed:
        low=(eigh(np.diag(j)+t*W-t*t*(W-W@W)/(n-R),subset_by_index=[0,0],
                  eigvals_only=True)[0]-B)/t
        assert low<=upper+1.e-10
    return c,dict(m=m,k=k,n=n,budget=B,t=t,mean=value,upper=upper,lower=low)


def direct(c,m,k):
    n=len(c)
    d=np.arange(n)[:,None]-np.arange(n)
    S0=np.outer(c,c)*np.sinc(d/m)/m
    theta=2*pi/k
    S1=S0*np.exp(1j*d*theta)
    M0=np.sinc(d/k)/k
    M1=M0*np.exp(1j*d*theta)
    C=M0+M1
    l,U=eigh(C)
    assert l[0]>-1.e-10
    root=(U*np.sqrt(np.maximum(0,l)))@U.conj().T
    gain=eigh(root@(S0-S1)@root,eigvals_only=True)
    improvement=np.sum(np.maximum(0,gain))-np.trace(M0@(S0-S1)).real
    assert improvement>0
    # Keeping the center decoder fixed, change two boundaries in opposite directions.
    def score(shift):
        bounds=(2*pi*np.arange(k+1)-pi)/k
        bounds[1]+=shift
        bounds[2]-=shift/2
        total=0.
        for h,(l,r) in enumerate(zip(bounds,bounds[1:])):
            meas=np.sinc(d*(r-l)/(2*pi))*(r-l)/(2*pi)*np.exp(1j*d*(l+r)/2)
            total+=np.sum(meas.conj()*(S0*np.exp(1j*d*h*theta))).real
        return total
    # Independently integrate the overlap trapezoid.
    x,w=roots_legendre(2*n+32)
    a,b=pi/m,pi/k
    e=0.
    for l,r in [(a-b,a+b),(a+b,pi)]:
        u=(l+r+x*(r-l))/2
        p=abs(np.polynomial.polynomial.polyval(np.exp(1j*u),c))**2
        e+=(r-l)/(2*pi)*w@(p*np.minimum(1,(u-a+b)/(2*b)))
    assert abs(e+score(0.)-1)<1.e-8
    return dict(m=m,k=k,n=n,integral=e,regular=1-score(0.),irregular=1-score(.3*b),
                improved=e-improvement,gain=improvement)


def main():
    scan=[]
    tests=[]
    for m,k in [(2,3),(2,4),(3,4)]:
        for n in [32,64,128,256]:
            c,row=trial(n,m,k,.5)
            cv,alt=trial(k,m,k,.5,False)
            scan.append({**row,"direct_mean":alt["mean"],"direct_risk":alt["upper"]})
            if n<=128:
                out=direct(c,m,k)
                assert abs(out["integral"]-row["upper"])<1.e-8
                tests.append(out)
    save("anglebins-data",scan)
    save("anglebins-receiver",tests)
    curve=[]
    for B in np.linspace(.001,.55,40):
        c,q=trial(96,2,3,B)
        _,alt=trial(3,2,3,B,False)
        curve.append(dict(B=B,compressed=q["upper"],floor=q["lower"],direct=alt["upper"],
                     qubit=.5-2*np.sqrt(B*(1-B))/pi))
    save("anglebins-curve",curve)
    print(scan[3],tests[2])


if __name__=="__main__":
    main()
