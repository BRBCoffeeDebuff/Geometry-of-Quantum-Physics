"""47H. A sharp trace-budget witness of mode entanglement depth."""
from math import log,exp,sqrt,ceil
import numpy as np
from scipy.optimize import brentq,minimize
from scipy.special import eval_laguerre,ndtr
from scipy.stats import chi2
from common import save


def witness(n,k,x):
    if k==1:
        return 1/x,0.
    s=([k]*(n//k)+[n%k]+[0]*n)[:n]
    def solve(l):
        a=np.sqrt(l+np.array(s))
        return a.mean()*(1/a).mean()-x*x
    hi=1.
    while solve(hi)>0:
        hi*=2
    l=brentq(solve,1.e-15,hi,xtol=1.e-15)
    a=np.sqrt(l+np.array(s))
    p=a.mean()/x/a
    bound=a.mean()**2/x-l*x
    assert max(abs((1/p).mean()-x),abs(p.mean()-x),abs(np.mean(p*s)-bound))<1.e-9
    return bound,l


def parts(n,k):
    if n==0:
        yield []
    for j in range(min(k,n),0,-1):
        for end in parts(n-j,j):
            yield [j]+end


def direct():
    rows=[]
    for n,k,x in [(6,2,2.),(7,3,1.2),(8,5,1.5),(9,4,2.),(10,6,2.)]:
        bd,l=witness(n,k,x)
        scores=[]
        for groups in parts(n,k):
            weights=np.array(groups+[0]*(n-len(groups)))/n
            # Relative variances P and Q optimized separately. No root as input.
            def constraints(v):
                p,q=np.split(v,2)
                return np.r_[x-p.mean(),x-q.mean(),p*q-1]
            def jac(v):
                p,q=np.split(v,2)
                return np.vstack((-np.repeat(np.eye(2),n,axis=1)/n,
                                  np.column_stack((np.diag(q),np.diag(p)))))
            objective=np.r_[weights,np.zeros(n)]
            res=minimize(lambda v:v@objective,np.ones(2*n)*(1+x)/2,
                         jac=lambda v:objective,bounds=[(0,n*x)]*(2*n),method="SLSQP",
                         constraints=[dict(type='ineq',fun=constraints,jac=jac)],
                         options=dict(ftol=1.e-11,maxiter=2000))
            first=int(res.success)
            before=res.fun
            if not first:
                res=minimize(lambda v:v@objective,np.ones(2*n)*1.05,
                             jac=lambda v:objective,bounds=[(0,n*x)]*(2*n),method="SLSQP",
                             constraints=[dict(type='ineq',fun=constraints,jac=jac)],
                             options=dict(ftol=1.e-9,maxiter=2000))
                assert res.success and abs(res.fun-before)<1.e-6
            err=min(constraints(res.x))
            assert res.fun>bd-1.e-6 and err>-1.e-6
            scores.append(res.fun)
            rows.append(dict(n=n,k=k,x=x,groups="/".join(map(str,groups)),value=res.fun,
                             bound=bd,slack=res.fun-bd,feasibility=err,success=int(res.success),
                             initial=before,first_success=first))
        assert abs(min(scores)-bd)<1.e-6
    save("depth-partitions",rows)


def number():
    x=1.25
    ratio=(x-1)/(x+1)
    rows=[]
    for b in np.linspace(0.,6.,301):
        j=np.arange(24)
        V=(1-ratio)*ratio**j@(np.exp(-b/2)*eval_laguerre(j,b))**4
        rows.append(dict(power=b,V=V,gaussian_bound=exp(-2*b/x),
                         gaussian_product=exp(-2*b*x),tail=ratio**24))
    assert rows[200]['V']>=8*exp(-8)>rows[200]['gaussian_bound']
    save('depth-number',rows)


def decision():
    x=2.005
    base,l=witness(16,5,x)
    alt=.125
    bias=.001
    rows=[]
    for m in range(100,200001,10):
        cut=(alt+bias)*chi2.ppf(.99,m)/m
        if chi2.cdf(m*cut/(base-bias),m)<.01:
            break
    assert m<200000
    rows.append(dict(model='normal',k5=base,lim=0,tail=0,n=m,cut=cut,
                     error0=chi2.cdf(m*cut/(base-bias),m),error1=chi2.sf(m*cut/(alt+bias),m)))
    L=16*x*25
    tail=16*x*2*(5*exp(-12.5)/sqrt(2*np.pi)+(1-25)*ndtr(-5.))
    upper=base-tail-bias
    lower=alt+bias
    cut=(upper+lower)/2
    def kl(y,z):
        return y*log(y/z)+(1-y)*log((1-y)/(1-z))
    a=kl(cut/L,upper/L)
    b=kl(cut/L,lower/L)
    m=ceil(log(100)/min(a,b))
    rows.append(dict(model='thermal',k5=base,lim=L,tail=tail,n=m,cut=cut,
                     error0=exp(-m*a),error1=exp(-m*b)))
    save('depth-test',rows)


if __name__=="__main__":
    rows=[]
    for k in range(1,17):
        p,l=witness(16,k,2.)
        rows.append(dict(k=k,p=p,dual=l,coarse=1/(2*k),excluded=int(p>.125)))
    save("depth-data",rows)
    direct()
    number()
    decision()
