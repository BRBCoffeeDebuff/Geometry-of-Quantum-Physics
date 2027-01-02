"""Finite cost bounds at high brightness. No inverse of a rounded unit probability."""
import numpy as np
from scipy.stats import poisson,norm
from scipy.special import log_ndtr,ndtri_exp,xlogy,ndtri
from common import save

rows=[]


def add(case,b,l,e,k,j,lo,hi,main="",aux="",other=""):
    rows.append(dict(case=case,blank=b,mean=l,epsilon=e,cap=k,threshold=j,
                     lower=lo,upper=hi,leading=main,extra=aux,other=other))


def signed(k,b):
    return np.sign(k-b)*np.sqrt(2*max(0.,xlogy(k,k/b)+b-k))


def levels(k,b):
    v=poisson.logsf(k-1,b)
    if np.isfinite(v) and v>-700:
        z=-ndtri_exp(v)
        assert signed(k-1,b)-1e-8<=z<=signed(k,b)+1e-8
        return z,z
    return signed(k-1,b),signed(k,b)


def logmiss(k,l):
    # An upper bound on log P_l(N<k). Use a geometric majorant if unresolved.
    a=poisson.logcdf(k-1,l)
    if np.isfinite(a) and a>-700:
        return a
    assert k-1<l
    return poisson.logpmf(k-1,l)-np.log1p(-(k-1)/l)


def bottom(z,m,e):
    if m>=0:
        return 0.
    # m <= 0 upper-bounds log miss; alpha runs from exp(m) to 1.
    w=np.unique(np.r_[np.linspace(.0001,.9999,101)*(-m),np.log1p(-m),2*np.log1p(-m)])
    w=w[w<-m]
    if not len(w):
        return 0.
    a=m+w
    v=(z-np.sqrt(e)*ndtri_exp(a))/np.sqrt(1-e)
    p=-np.expm1(-w)
    f=np.exp(-w)
    ans=xlogy(p,p)+xlogy(f,f)-p*log_ndtr(-v)-f*log_ndtr(v)
    return max(0.,max(np.where(np.log(p)>log_ndtr(-v),ans,0.)))


def top(z,l,e):
    return -log_ndtr(-(z-np.sqrt(e)*ndtri_exp(-l))/np.sqrt(1-e))


def universal(b,l,e):
    a=(b+l*(abs(np.log(b))+np.log(l+1)))/(-np.expm1(b-l))
    return (np.sqrt(a)+np.sqrt(l))**2/(1-e)


def bounds(k,b,l,e):
    j=min(k,max(1,int(l-l**.75)))
    z=levels(k,b)
    lo=max(bottom(z[0],logmiss(k,l),e),
           bottom(levels(j,b)[0],logmiss(j,l),e))
    hi=min(top(z[1],l,e),universal(b,l,e))
    assert lo<=hi+1e-8
    return lo,hi,j


def main():
    # Direct checks against previously optimized dual and integrated primal.
    for b,l,c in [(.04,.84,2.667454193367),(.7,1.6,.5288395585445),(2.4,4.1,.3138639320615)]:
        lo,hi,j=bounds(2,b,l,.25)
        assert lo<=c<=hi
        add("overlap",b,l,.25,2,j,lo,hi,c)
    for b in [.04,2.4]:
        for e in [.1,.25,.6]:
            for l in 10**np.linspace(1,10,37):
                for case,k in [("fixed",2),("slow",int(np.sqrt(l))),
                              ("middle",int(l/np.log(l))),("fraction",int(.5*l)),("fast",int(2*l))]:
                    lo,hi,j=bounds(k,b,l,e)
                    rough=(np.sqrt(e*l)+np.sqrt(k*np.log(k)))**2/(1-e)
                    asym=min(rough,l*np.log(l)/(1-e))
                    exact=(levels(k,b)[0]/np.sqrt(2)+np.sqrt(e*l))**2/(1-e)
                    add(case,b,l,e,k,j,lo,hi,asym,exact)
    for l in [4.,8.,12.,16.,20.,24.,32.,40.,64.,100.]:
        for k in [1,2,5]:
            b=.04
            e=.25
            x=poisson.sf(k-1,b)
            p=np.r_[poisson.pmf(np.arange(k),b),x]
            target=np.r_[poisson.pmf(np.arange(k),l),poisson.sf(k-1,l)]
            add("zero",b,l,0,k,k,np.sum(xlogy(target,target/p)),-np.log(x))
            miss=poisson.cdf(k-1,l)
            hrs=np.log(.05)/np.log1p(-miss)
            m=np.ceil(hrs)
            assert abs(np.exp(logmiss(k,l))-miss)<1e-7
            # Fixed approximate pulse law mixes point mass at saturation with blank.
            eta=.0005
            q=eta*np.r_[poisson.pmf(np.arange(k),b),x]
            q[-1]+=1-eta
            direct=np.r_[poisson.pmf(np.arange(k),l),poisson.sf(k-1,l)]
            tv=.5*abs(q-direct).sum()
            assert tv<=eta+miss+1e-10
            cap=top(norm.isf(x),b-np.log(eta),e)
            lo,hi,j=bounds(k,b,l,e)
            add("precision",b,l,e,k,j,lo,hi,m,miss,cap)
            add("approx",b,l,e,k,j,tv,miss+eta,cap)
    # Monte Carlo checks a one-threshold sufficient construction, not the target count law.
    rng=np.random.default_rng(55626)
    for b,l,k in [(.04,4.,2),(.7,5.,3),(2.4,6.,2)]:
        for e in [.1,.6]:
            z=levels(k,b)[1]
            cost=top(z,l,e)
            for m in [10000,160000]:
                stop=-ndtri_exp(np.log(rng.random(m))-cost)
                fin=np.sqrt(1-e)*stop+np.sqrt(e)*rng.normal(size=m)
                miss=(fin<=z).mean()
                se=np.sqrt(np.exp(-l)*(1-np.exp(-l))/m)
                assert miss<np.exp(-l)+6*se+5/m
                add("sample",b,l,e,k,k,miss,np.exp(-l),cost,se,m)
    save("brightlimit-data",rows)
    print(len(rows))


if __name__=="__main__":
    main()
