"""52K. Dilute the first conjugate order across separated scales."""
from math import sqrt,pi
import numpy as np
from scipy.stats import binom
from scipy.integrate import quad
from common import save

C=2/3+sqrt(pi)


def probability(p,k):
    # Real Fourier integral of z^(k+2) conjugate(z)^k at order -1.
    # Rescale to resolve the narrow peak at large k.
    t=p*(1-p)
    rescale=max(1.,sqrt(k*t))
    def integrand(u):
        x=u/rescale
        z=1-p+p*np.exp(1j*x)
        return (np.exp(1j*x)*z*z).real*np.exp(k*np.log1p(-4*t*np.sin(x/2)**2))
    return quad(integrand,0,min(pi*rescale,16.),epsabs=1.e-12,
                epsrel=1.e-12,limit=120)[0]/(rescale*pi)


def direct(p,k):
    j=np.arange(k)
    return binom.pmf(j,k+2,p)@binom.pmf(j+1,k,p)


def upper(p,k):
    x=k*p*(1-p)
    return min(2*x,sqrt(pi)/(4*sqrt(x))) if x else 0.


def main():
    rows=[]
    for p in [.0001,.013,.17,.5,.83,.97]:
        for k in [1,4,16,64,256,1024,4096]:
            a=probability(p,k)
            b=direct(p,k)
            equal=direct(p,1)
            assert abs(a-b)<1.e-9 and a<=upper(p,k)+1.e-9
            rows.append(dict(p=p,k=k,integral=a,binomial=b,bound=upper(p,k),
                             repeated_low=equal,diff=abs(a-b)))
    save("weakline-checks",rows)
    grid=np.unique(np.r_[np.geomspace(1.e-9,.5,140),np.linspace(.001,.999,120),
                         1-np.geomspace(1.e-9,.5,140)])
    curves=[]
    for p in grid:
        k=[4**j for j in range(11)]
        prob=np.array([probability(p,q) for q in k])
        limits=np.array([upper(p,q) for q in k])
        assert (prob<=limits+1.e-9).all() and limits.sum()<=C+1.e-9
        record=dict(p=p)
        for j in [1,3,6,11]:
            record["layers"+str(j)]=np.mean(prob[:j])
        curves.append(record)
    save("weakline-data",curves)
    summary=[]
    for L in [1,2,3,4,6,8,11,16,32,64,128,256,512]:
        for r in [.5,.8,.83,.96]:
            f=sum(r**(2+2*4**j) for j in range(min(L,20)))/L
            summary.append(dict(layers=L,radius=r,ceiling=min(1.,C/L),plain=r*r,
                                adversary=f,dark_plain=(1-r*r)/2,dark_other=(1-f)/2))
    save("weakline-interior",summary)
    print(max(q["diff"] for q in rows),[max(a["layers"+str(L)] for a in curves)
                                         for L in [1,3,6,11]],summary[-2])


if __name__=="__main__":
    main()
