"""47G. A collective squeezed coordinate and equally readable thermal marginals."""
from math import sqrt,log,exp,atanh
import numpy as np
from scipy.special import ndtr,xlogy
from scipy.optimize import minimize
from scipy.stats import binom
from common import save


def minimum(n,x):
    b=n*n*(x*x-1)+2*n
    return 2*(n*x)**2/(b+sqrt(max(0.,b*b-4*(n*x)**2)))


def direct():
    rows=[]
    for n,x in [(2,1.01),(3,2.),(7,1.25),(16,2.),(9,3.2)]:
        # No symmetry imposed on the N individual conjugate variances.
        # Position variances feasible if sum of reciprocals fits in their trace.
        p=np.linspace(.96,1.04,n)*x
        f=lambda z:z[0]*n*x
        cons=[dict(type='eq',fun=lambda z:z.sum()-n*x,jac=lambda z:np.ones_like(z)),
              dict(type='ineq',fun=lambda z:n*x-sum(1/z),jac=lambda z:1/z**2)]
        sol=minimize(f,p,jac=lambda z:np.r_[n*x,np.zeros(n-1)],method='SLSQP',
                     bounds=[(1/(n*x),n*x)]*n,constraints=cons,
                     options={'ftol':1.e-11,'maxiter':2000})
        exact=minimum(n,x)
        err=abs(sol.fun-exact)
        resid=abs(sum(1/sol.x)-n*x)+abs(sum(sol.x)-n*x)
        assert err<1.e-6 and resid<1.e-6
        rows.append(dict(n=n,x=x,direct=sol.fun,exact=exact,error=err,resid=resid,
                         spread=np.ptp(sol.x[1:]),solver_success=int(sol.success)))
    save("onenote-bound",rows)


def entropy(x):
    a=max(0,(x-1)/2)
    return xlogy(a+1,a+1)-xlogy(a,a)


def matrices(n,x,c):
    # Collective mode in minimum uncertainty state, others squeezed thermal.
    p=c/(n*x)
    q=1/p
    u=(n*x-q)/(n-1)
    v=(n*x-p)/(n-1)
    H=np.ones((n,n))/n
    return q*H+u*(np.eye(n)-H),p*H+v*(np.eye(n)-H)


def array():
    x,r,c=2.,1.,4.
    rows=[]
    for n in [2,3,4,8,16,32,64,128,256]:
        base=minimum(n,x)
        for design,a in [('limit',base),('fixed',c)]:
            X,P=matrices(n,x,a)
            nu=np.sqrt(np.linalg.eigvalsh((X@P+P@X)/2))
            # Physicality also checked without assuming simultaneous diagonalization.
            Z=np.block([[X,1j*np.eye(n)],[-1j*np.eye(n),P]])
            m=np.linalg.eigvalsh(Z)[0]
            assert m>-1.e-9
            assert max(abs(np.r_[X.diagonal(),P.diagonal()]-x))<1.e-10
            signal=np.full(n,sqrt(r*x))
            D=signal@P@signal
            R=signal@np.linalg.solve(X,signal)
            assert abs(D-a)+abs(R-a)<1.e-8
            w=entropy(x)-sum(entropy(z) for z in nu)/n
            rows.append(dict(n=n,design=design,cmin=base,D=D,R=R,V=exp(-D/2),
                             rho=X[0,1]/x,eigen=m,nu=nu[0],local=ndtr(-sqrt(r)),
                             pooled=ndtr(-sqrt(R)),wrong_independent=ndtr(-sqrt(n*r)),
                             prep=w,signal=r*x*atanh(1/x)/2,
                             contaminated=exp(-signal@(.99*P+.01*x*np.eye(n))@signal/2)))
    save('onenote-data',rows)
    rng=np.random.default_rng(47100)
    trials=200000
    samples=[]
    for n in (4,16,64):
        X,_=matrices(n,x,c)
        L=np.linalg.cholesky(X)
        e1=joint=0
        for _ in range(trials//2000):
            u=rng.normal(size=(2000,n))@L.T+sqrt(x*r)
            e1+=sum(u[:,0]<0)
            joint+=sum(u.sum(axis=1)<0)
        for kind,observed,theory in [('first',e1/trials,ndtr(-sqrt(r))),
                                     ('all',joint/trials,ndtr(-sqrt(c*r)))]:
            se=sqrt(theory*(1-theory)/trials)
            assert abs(observed-theory)<5*se
            samples.append(dict(n=n,kind=kind,observed=observed,theory=theory,se=se,
                                trials=trials,seed=47100))
    save("onenote-draws",samples)


def test():
    lo=(1-exp(-2))/2
    hi=(1-exp(-16))/2
    for n in range(100,5000):
        k=int(binom.ppf(.99,n,lo+.002))+1
        a=binom.sf(k-1,n,lo+.002)
        b=binom.cdf(k-1,n,hi-.002)
        if max(a,b)<.01:
            break
    assert max(a,b)<.01
    save('onenote-test',[dict(squeezed=lo,passive_minimum=hi,cut=k,n=n,alpha=a,beta=b,
                              prep_limit=entropy(2)-entropy(sqrt(3)))])


if __name__=="__main__":
    direct()
    array()
    test()
