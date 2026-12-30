"""47V. Passive multi-mode collection and a near-transparent band."""
from math import sqrt,pi,exp,atan,log
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad
from scipy.stats import binom
from common import save
from lostdial import binary,lattice,propagation


def direct(C,alpha,n):
    v=C@alpha
    B=np.eye(len(v))-C@C.conj().T
    w=np.linalg.solve(np.eye(len(v))+n*B,v)
    w/=np.linalg.norm(w)
    def measure(w):
        eta=np.linalg.norm(C.conj().T@w)**2
        d=sqrt(2/eta)*abs(np.vdot(w,v))
        D,err,_=propagation(d,eta,n)
        assert err<1.e-8
        return D*D/2
    # Independent full maximization by generalized Hermitian eigensolve.
    vals=eigh((n+1)*np.outer(v,v.conj()),np.eye(len(v))+n*B,eigvals_only=True)
    return measure(w),measure(v/np.linalg.norm(v)),vals[-1]


def few():
    rng=np.random.default_rng(47022)
    def mix(N):
        return np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
    rows=[]
    cases=[([.2,.5,.8],[0,1,0]),([.2,.5,.8],[.5,0,.5]),
           ([.1,.4,.63,.87],[.1,.2,.3,.4]),([.7,1.],[.8,.2]),([.7,1.],[1.,0.])]
    for j,(eta,q) in enumerate(cases):
        eta,q=np.array(eta),np.array(q)
        V,W=mix(len(q)),mix(len(q))
        C=V@np.diag(np.sqrt(eta))@W.conj().T
        alpha=W@np.sqrt(q)
        for n in (0,1,4,16,64,1024):
            exact=np.sum((n+1)*eta*q/(1+n*(1-eta)))
            D,wrong,opt=direct(C,alpha,n)
            assert max(abs(opt-exact),abs(D-exact))<1.e-7 and wrong<=exact+1.e-8
            pair=binary(sqrt(2*D))
            full=lattice(sqrt(2*D),2048)[0]
            rows.append(dict(case=j,n=n,input=q.sum(),collected=q@eta,formula=exact,
                             propagated=D,opt=opt,mismatch=wrong,pair=pair,ladder=full))
    save("lostfield-data",rows)
    p,q=[r["pair"] for r in rows if r["case"]<2 and r["n"]==16]
    a=q+.002
    b=p-.002
    for N in range(1,20000):
        cut=int(binom.ppf(.99,N,a))+1
        alpha=binom.sf(cut-1,N,a)
        beta=binom.cdf(cut-1,N,b)
        if max(alpha,beta)<.01:
            break
    assert max(alpha,beta)<.01
    save("lostfield-test",[dict(equal=p,split=q,bias=.002,N=N,cut=cut,alpha=alpha,beta=beta)])


def A(n,k):
    h=atan(sqrt(n))/sqrt(n)
    return (1+n)*((1+1/n)*h-1/n) if k==0 else 3*(1+n)*((1+1/n)*(1-h)-1/3)/n


def edge():
    rows=[]
    checks=[]
    for n in np.logspace(0,6,61):
        for k in (0,1):
            def fun(x):
                return (2*k+1)*x**(2*k)*(n+1)*(1-x*x)/(1+n*x*x)
            z=A(n,k)
            y=quad(fun,0.,1.,epsabs=1.e-11,epsrel=1.e-11)[0]
            assert abs(z-y)<1.e-7
            rows.append(dict(n=n,k=k,integral=y,analytic=z,scaled=z/sqrt(n) if k==0 else z,
                             log_error=-z-log(2*(1+sqrt(1-exp(-z))))))
            if n in (1.,1.e2,1.e4,1.e6):
                for low in (.01,.001,0.):
                    ref=quad(fun,low,1.,epsabs=1.e-11,epsrel=1.e-11)[0]
                    for M in (128,2048,32768):
                        x=low+(np.arange(M)+.5)*(1-low)/M
                        grid=fun(x).mean()*(1-low)
                        checks.append(dict(n=n,k=k,low=low,M=M,grid=grid,integral=ref,
                                           mesh=abs(grid-ref),omitted=y-ref))
    save("lostfield-edge",rows)
    save("lostfield-check",checks)


if __name__=="__main__":
    few()
    edge()
