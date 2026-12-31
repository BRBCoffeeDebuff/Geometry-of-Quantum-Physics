"""47O. Counting a rare change with one bit about the preparation."""
from math import exp,log,expm1,log1p,sqrt,ceil
import numpy as np
from scipy.special import gammaln,logsumexp,eval_genlaguerre
from scipy.linalg import expm
from scipy.stats import binom
from common import save
from warmdecision import above


def small(g,b,L):
    q=exp(-g)
    tail=exp(-g*L)
    i,j=np.indices((L,L))
    r=np.minimum(i,j)
    d=abs(i-j)
    mat=(np.exp(-b+d*log(b)+gammaln(r+1)-gammaln(r+d+1))*
         eval_genlaguerre(r,d,b)**2)
    p=(1-q)*q**np.arange(L)
    success=(p@(1-mat.sum(axis=0)))/2
    h=g*L*tail-(1-tail)*log1p(-tail)
    displaced=above(b,g,L)
    assert displaced-tail-1.e-12<=2*success<=displaced+1.e-12
    return success,h,displaced


def observations():
    rows=[]
    check=[]
    errors=[]
    for g,b in [(1.,1.),(2.,.5)]:
        for L in [1,2,4,6,8,12,16,20]:
            p,h,t=small(g,b,L)
            weight=exp(-g*L)
            if g*L<22:
                rows.append(dict(g=g,b=b,L=L,I=h,high=weight,declare=p,
                                 attempts=1/p,energy=g*b/p,nats=h/p,
                                 displaced=t,shuffled_error=(1-weight)*weight/2))
            for n in (L+2,L+8,L+32,L+64):
                a=np.diag(np.sqrt(np.arange(1,n)),1)
                U=expm(sqrt(b)*(a.T-a))
                exact=np.sum((U[L:,:L]**2)@((1-exp(-g))*np.exp(-g*np.arange(L))))/2
                check.append(dict(g=g,b=b,L=L,n=n,from_counts=exact,formula=p,error=abs(p-exact)))
            assert abs(p-exact)<1.e-7
            if L==4:
                for eta in [0.,1.e-5,.001,.01,.1]:
                    wrong=eta*weight/2
                    correct=(1-eta)*p+eta*(t/2-p)
                    errors.append(dict(g=g,b=b,L=L,flip=eta,wrong=wrong,correct=correct,
                                       eventual=wrong/(wrong+correct),retries=1/(wrong+correct)))
    save("raretag-data",rows)
    save("raretag-check",check)
    save("raretag-errors",errors)


def logpmf(g,b,L):
    # Positive sum for Laguerre(-c). Terms large even at moderate L.
    j=np.arange(L+1)
    q=exp(-g)
    c=b*(1-q)**2/q
    loglag=logsumexp(gammaln(L+1)-gammaln(L-j+1)-2*gammaln(j+1)+j*log(c))
    return log1p(-q)-g*L-b*(1-q)+loglag


def asymptotic():
    rows=[]
    for g,b in [(1.,1.),(2.,.5)]:
        q=exp(-g)
        c=b*(1-q)**2/q
        for L in [4,8,16,32,64,128,256,512,1024,2048,4096,8192,16384,32768]:
            y=g*L
            tail=exp(-y)
            # h(e^-y) = e^-y * [y + 1 + O(e^-y)]
            add=-(1-tail)*log1p(-tail)/tail if y<500 else 1.
            x=y-log(y+add)
            lp=logpmf(g,b,L)
            if lp<=-y:
                continue
            lb=lp+log1p(-exp(-y-lp))-log(2)
            m=ceil(x/g)
            delta=min(g*.8,sqrt(c/m))
            t=g-delta
            LOG=-log(-expm1(-delta))+log1p(-q)+b*(1-q)*expm1(t)/(-expm1(-delta))
            logq=LOG+np.logaddexp(delta*m-x-log1p(-q),-t*m-log(-expm1(-t)))
            bound=min(0.,2*np.logaddexp(logq/2,-x/2))
            assert lb<=bound+1.e-9
            if L<=8:
                p,_,_=small(g,b,L)
                assert lb<=log(p)+1.e-8<=bound+1.e-7
                assert abs(exp(lp)-(above(b,g,L)-above(b,g,L+1)))<1.e-7
            rows.append(dict(g=g,b=b,L=L,minus_log_I=x,lower_log=lb,upper_log=bound,
                             lower=(lb+x)/sqrt(x),upper=(bound+x)/sqrt(x),
                             target=2*sqrt(c/g)))
    save("raretag-limit",rows)


def design():
    w=exp(-4)
    q=(1-w)*w
    for n in range(1,10000):
        k=int(binom.ppf(.99,n,.002))+1
        a=binom.sf(k-1,n,.002)
        beta=binom.cdf(k-1,n,q-.002)
        if max(a,beta)<.01:
            break
    assert max(a,beta)<.01
    save('raretag-test',[dict(true=0,shuffled=q,n=n,cut=k,alpha=a,beta=beta)])


if __name__=="__main__":
    observations()
    asymptotic()
    design()
