"""39X. Reversal by a bounded operation on one accessible Gaussian mode."""
from math import pi,sqrt,log,exp,erfc
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import roots_genlaguerre,roots_hermitenorm
from scipy.integrate import quad
from scipy.stats import binom
from common import save

r0=sqrt(96)*pi/35


def ratio(r):
    return (1-r)/(1+r)


def sigma2(n,r):
    j=np.arange((n+1)//2,dtype=float)
    d=4*j+1
    u=np.sqrt((2*j[:-1]+1)*(2*j[:-1]+2))
    return r*float(eigh_tridiagonal(d,u,eigvals_only=True,select='i',select_range=(0,0))[0])


def recurrence(n,r):
    # Only the tail and the weighted squared column norms are needed.
    W=np.zeros((n,n+1))
    z=np.zeros(n+1)
    z[0]=1.
    for j in range(n):
        W[j,j+1]=1/sqrt(r*(j+1))
        if j:
            z[j+1]=-sqrt(j/(j+1))*z[j-1]
            W[:,j+1]-=sqrt(j/(j+1))*W[:,j-1]
    W-=np.outer(W@z,z/(z@z))
    return W


def compute(n,r):
    q=ratio(r)
    L=recurrence(n,r)
    s=sigma2(n,r)
    norms=np.sum(L**2,axis=0)
    tail=(1-q)*r*(n*norms[n-1]+q*(n+1)*norms[n])
    lnq=n*log(q)
    m=exp(lnq)
    w=1-m
    z=w+tail*m
    p=s*z
    logerr=lnq+log(w+tail)-log(z)
    d=s*(1-q)*np.dot(q**np.arange(n+1),norms)
    return dict(n=n,r=r,q=q,sigma2=s,p=p,error=exp(logerr) if logerr>-700 else "",
                log10_error=logerr/log(10),dark=d,ratio=d/p,
                rate=-p*logerr,limit=r*pi*pi/4*log(1/q))


def check(n,r):
    # Build the multiplication operator in L2 of the normal distribution.
    # The extra level must be kept in the codomain.
    g,w=roots_hermitenorm(n+3)
    H=np.empty((len(g),n+2))
    H[:,0]=1
    H[:,1]=g
    for j in range(1,n+1):
        H[:,j+1]=(g*H[:,j]-sqrt(j)*H[:,j-1])/sqrt(j+1)
    X=sqrt(r)*(H[:,:n+1].T@(H*(w*g)[:,None]))/sqrt(2*pi)
    B=X[:,:n]
    U,S,Vt=np.linalg.svd(B,full_matrices=False)
    lag=2*r*roots_genlaguerre((n+1)//2,-.5)[0][0]
    sig=S[-1]
    K=((Vt.T*sig)/S)@U.T
    q=ratio(r)
    lam=(1-q)*q**np.arange(n+2)
    # The first n normalized columns are known algebraically.
    # Do not let numerical leakage from the resolved columns swamp the tail.
    full=K@X
    res=np.max(abs(full[:,:n]-sig*np.eye(n)))
    tail=np.sum(full[:,n:]**2*lam[n:])
    pp=np.sum(full**2*lam)
    d=np.sum(K**2*lam[:-1])
    err=(sig**2*(1-q**n)*q**n+tail)/pp
    wrong_sigma=np.linalg.svd(B[:n,:],compute_uv=False)[-1]**2
    row=compute(n,r)
    absdiff=max(abs(pp-row["p"]),abs(d-row["dark"]),abs(lag-row["sigma2"]),abs(sig**2-lag))
    rel=abs(err/row["error"]-1)
    assert res<1e-10 and absdiff<1e-9 and rel<1e-8
    if n%2:
        assert wrong_sigma<1e-20
    return dict(n=n,r=r,quadrature_nodes=n+3,p=pp,dark=d,error=err,absdiff=absdiff,
                relative_error=rel,inverse_residual=res,sigma2=sig**2,broken_sigma2=wrong_sigma)


def bound(logeps,r):
    # Optimize the elementary singular-vector upper witnesses without
    # exponentiating a small error on its own.
    q=ratio(r)
    nmax=1+int((logeps-log(1-q))/log(q))
    lo=sqrt(1-exp(logeps))
    best,j=1.,0
    for n in range(1,nmax+1):
        b=lo-exp(.5*(logeps-log(1-q)-(n-1)*log(q)))
        if b>0:
            v=sigma2(n,r)/b**2
            if v<best:
                best,j=v,n
    return best,j


def clipped(t):
    a=sqrt(2/pi)
    tail=erfc(t/sqrt(2))
    def moment(k):
        return a*quad(lambda u:(1-u)**k*exp(-.5*(t*u)**2),0.,1.,epsabs=1e-14)[0]
    # Loss below unit, measured in units of t.
    m=t*moment(1)
    v=t*moment(2)
    z=1-2*m+v
    e=(v-m*m)/z
    h=a*quad(lambda u:u*u*exp(-.5*(t*u)**2),0.,1.)[0]
    num=tail+t*h
    mean=tail+a*(-np.expm1(-t*t/2))/t
    assert abs(num-z)<1.e-12 and abs(1-mean**2/num-e)<1.e-12
    return dict(t=t,p=t*t*z,error=e,scaled=t*t*z/e**2,limit=9*pi/2)


def experiment(rows):
    eta=.8
    dark=.001
    off=.001
    lo,hi=[z for z in rows if z["r"]==r0 and z["n"] in (2,1)]
    assert lo["n"]==1 and hi["n"]==2
    def bands(v):
        return (v["p"]*(dark+(1-dark)*v["error"]*(1-(1-eta)**2)),
                v["p"]*(dark+(1-dark)*v["error"]))
    a,b=bands(lo)
    c,d=bands(hi)
    n=1000
    cut=int(n*(a+d)/2)
    save("undo-test",[dict(n=n,eta=eta,dark=dark,bias=off,cut=cut,one_low=a,one_high=b,
        two_low=c,two_high=d,one_error=binom.cdf(cut,n,a-off),two_error=binom.sf(cut,n,d+off))])


if __name__=="__main__":
    dims=[1,2,3,4,7,8,15,16,32]
    cases=[(n,r) for r in [r0,.5,.98] for n in dims]
    rows=[compute(*c) for c in cases]
    save("undo-data",rows)
    save("undo-grid",[check(*c) for c in cases])
    save("undo-commute",[clipped(x) for x in (1.,.5,.2,.1,.01,.001,.0001,1e-6)])
    curve=[]
    for r in [r0,.5,.98]:
        for n in list(range(1,41))+[64,96,128,256,512,1024]:
            z=compute(n,r)
            p,j=bound(z["log10_error"]*log(10),r)
            assert p>=z["p"]-1e-8
            z.update(upper=p,witness=j,upper_rate=-p*z["log10_error"]*log(10))
            curve.append(z)
    save("undo-curve",curve)
    experiment(rows)
