"""47L. A continuum signal checked through finite packets and exact noise restoration."""
import numpy as np
from math import pi,exp,log,sqrt,tanh,sinh,log1p,expm1
from scipy.integrate import quad
from scipy.special import exp1
from scipy.stats import binom
from common import save


def band():
    data=[]
    exact=log(sinh(1.5)/sinh(.5))
    integ=quad(lambda x:.5/tanh(x/2),1,3,epsabs=1.e-13)[0]
    assert abs(integ-exact)<1.e-12
    for n in [1,2,4,8,16,32,64,128,256,512,1024]:
        edges=np.linspace(1,3,n+1)
        b=np.diff(edges)/2
        x=np.diff(np.log(np.sinh(edges/2)))/b
        gap=np.log1p(2/(x-1))
        trial=gap@b
        est=edges[1:]@b
        assert trial<2<est and abs(x@b-exact)<1.e-10
        data.append(dict(bins=n,thermal=exact,quad=integ,finite=trial,
                         rounded=est,lower=pi*sqrt(trial/2),target=pi,upper=pi*sqrt(est/2)))
    save('openfield-data',data)
    return exact


def restore(x):
    base=1/tanh(1.5)
    y=x-base
    rows=[]
    for n in [2,4,8,16,64]:
        for name,a in [('independent',0.),('shared',1.),('imperfect',.98)]:
            # Columns of H remove the common coordinate of independent Gaussian draws.
            H=np.eye(n)-np.ones((n,n))/n
            M=np.column_stack((sqrt(1-a)*np.eye(n),sqrt(a*n/(n-1))*H))
            covariance=base*np.eye(n)+y*(M@M.T)
            V=exp(-covariance.sum()/2)
            ideal=exp(-n*(x-a*y)/2)
            assert abs(V-ideal)<1.e-12 and max(abs(np.diag(covariance)-x))<1.e-11
            rows.append(dict(n=n,noise=name,thermal=x,floor=base,extra=y,
                             min_noise=np.linalg.eigvalsh(covariance)[0],measured=V,
                             ideal=ideal,dark=(1-V)/2))
    save('openfield-noise',rows)
    p=(1-exp(-2*base))/2
    q=(1-exp(-2*x))/2
    for m in range(100,100001,10):
        cut=int(binom.ppf(.99,m,p+.002))+1
        alpha=binom.sf(cut-1,m,p+.002)
        beta=binom.cdf(cut-1,m,q-.002)
        if max(alpha,beta)<.01:
            break
    assert max(alpha,beta)<.01
    save("openfield-test",[dict(shared=p,independent=q,n=m,cut=cut,alpha=alpha,beta=beta)])


def tails():
    # Spectral weight 1/(g log(g))^2 on g>=e, first energy moment exactly 1.
    B=exp(-1)-exp1(1)
    rows=[]
    for L in (100,1000,10000,100000,1000000,10000000,100000000):
        h=log(L)
        m=1/(L*h)-exp1(h)
        direct=quad(lambda u:exp(-u)/(u+h)**2,0,np.inf,epsabs=1.e-15)[0]
        assert abs(L*m-direct)<1.e-11
        t=int(.5*L*B)
        heavy=-expm1(t*log1p(-m/B))
        lo=1/L
        exact=2*log(sinh(.5)/sinh(.5*lo))
        ir=quad(lambda y:exp(y)/tanh(exp(y)/2),-h,0,epsabs=1.e-11)[0]
        assert abs(ir-exact)<1.e-8
        rows.append(dict(L=L,number_tail=m,scaled=L*m,energy_tail=1/h,photons=t,
                         one_large=heavy,root_cost=L*sqrt(heavy),flat_low_variance=ir,
                         flat_low_energy=(1-lo**2)/2))
    save('openfield-tails',rows)


if __name__=="__main__":
    restore(band())
    tails()
