"""47N. Warm pulse decisions. Difference energy is in thermal units."""
from math import exp,expm1,log,sqrt,ceil
import numpy as np
from scipy.linalg import expm
from scipy.stats import poisson,nbinom,binom
from scipy.special import ndtr,ndtri_exp
from common import save


def above(b,g,m):
    # Random coherent intensity / thermal noise -> noncentral gamma -> Poisson.
    p=-expm1(-g)
    mu=b*expm1(g)
    j=np.arange(max(0,int(poisson.ppf(1.e-14,mu))),
                int(poisson.isf(1.e-14,mu))+1)
    weights=poisson.pmf(j,mu)
    assert abs(1-sum(weights))<1.e-7
    return float(np.average(nbinom.sf(m-1,j+1,p),weights=weights))


def plan(g,pilot,verify,m):
    wrong=ndtr(-sqrt(pilot*np.tanh(g/2)))
    accept=above(verify,g,m)
    fail=exp(-g*m)
    good=(1-wrong)*accept
    bad=wrong*fail
    stop=good+bad
    return dict(pilot=pilot,verify=verify,m=m,wrong=wrong,accept=accept,
                null=fail,stop=stop,error=bad/stop,rounds=1/stop,
                price=g*(pilot+verify)/stop,timeout5=(1-stop)**5)


def compare():
    cases=[]
    for g in (2.,1.,5.):
        for m in (1,2,3):
            r=plan(g,1.,4.,m)
            cases.append(dict(g=g,**r))
    save("warmdecision-round",cases)
    rows=[]
    for g in (2.,1.,5.):
        for m,b in [(1,0.),(1,4.),(3,4.)]:
            target=above(b,g,m)
            for n in (12,24,48,96):
                a=np.diag(np.sqrt(np.arange(1,n)),1)
                U=expm(sqrt(b)*(a.T-a))
                weights=np.exp(-g*np.arange(n))
                prob=1-((U[:m,:]**2)@weights).sum()/weights.sum()
                rows.append(dict(g=g,m=m,b=b,n=n,exact=target,fock=prob,error=abs(target-prob)))
            assert abs(target-prob)<1.e-7
    save("warmdecision-check",rows)
    # One prespecified known sign comparison, accepting any nonzero count.
    high=cases[0]['error']
    low=0.
    for n in range(1,20000):
        cut=int(binom.ppf(.99,n,low+.002))+1
        a=binom.sf(cut-1,n,low+.002)
        c=binom.cdf(cut-1,n,high-.002)
        if max(a,c)<.01:
            break
    assert max(a,c)<.01
    save("warmdecision-test",[dict(vacuum=low,thermal=high,n=n,cut=cut,alpha=a,beta=c)])


def rates():
    rows=[]
    for g in (1.,2.,5.):
        for A in [log(100),10.,30.,100.,300.,1000.,3000.,10000.,30000.,100000.]:
            e=exp(-A)
            D=(1-2*e)*(A+np.log1p(-e))
            m=ceil((A+log(2))/g)
            r=plan(g,sqrt(m),m+m**.75,m)
            z=np.tanh(g/2)
            assert r['stop']>.5 and r['error']<=e+1.e-12
            rows.append(dict(g=g,A=A,lower=D,hom_fixed=g*ndtri_exp(-A)**2/z,
                             hom_stop=D*g/(2*z),m=m,quantum=r['price'],
                             stop=r['stop'],ratio=r['price']/D))
    save('warmdecision-data',rows)


def draws():
    rng=np.random.default_rng(4714)
    rows=[]
    for g in (2.,1.):
        nbar=1/expm1(g)
        for m in (1,2,3):
            r=plan(g,1.,4.,m)
            trials=200000
            live=trials
            used=bad=0
            timeout5=0
            for step in range(1,501):
                used+=live
                wrong=(rng.normal(size=live)+sqrt(np.tanh(g/2)))<0
                z=(rng.normal(size=live)+1j*rng.normal(size=live))*sqrt(nbar/2)
                counts=rng.poisson(abs(z+2*(~wrong))**2)
                bad+=np.count_nonzero(wrong & (counts>=m))
                live=np.count_nonzero(counts<m)
                if step==5:
                    timeout5=live
                if live==0:
                    break
            assert live==0
            se=sqrt(r['error']*(1-r['error'])/trials)
            assert abs(bad/trials-r['error'])<6*se+1/trials
            rows.append(dict(g=g,m=m,seed=4714,trials=trials,bad=bad,rate=bad/trials,
                             expected=r['error'],se=se,timeout5=timeout5/trials,
                             price=5*g*used/trials,expected_price=r['price'],last=step))
    save("warmdecision-draws",rows)


if __name__=="__main__":
    compare()
    rates()
    draws()
