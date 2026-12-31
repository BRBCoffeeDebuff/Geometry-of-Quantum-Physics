"""47I. A finite-translation witness and rare separable records."""
from math import exp,sqrt,log,log1p
import numpy as np
from scipy.linalg import expm
from scipy.optimize import linprog,minimize_scalar
from scipy.special import roots_hermite
from scipy.stats import binom
from common import save


def costs(n,r):
    # Logs of the two upper bounds on contrast.
    peak=max(1.,(n-1)*r)
    weak=-n*log1p(r/peak)-log(peak)
    m=(1-r+sqrt((1+r)**2+8*n*r))/2
    warm=-n*log1p(r/m)-(m-1)/2+log(m)/2
    return weak,warm


def envelopes():
    rows=[]
    for n,r in [(.5,1.),(1.5,5.),(4.,.98),(8.,1.),(32.,1.),(5.,.1)]:
        w,h=costs(n,r)
        # Extremize over distributions of conditional second moments.
        grid=np.r_[0.,np.geomspace(.0001,500,30000),1.]
        f=(grid/(grid+r))**n
        sol=linprog(-f,A_ub=grid[None,:],b_ub=[1.],A_eq=np.ones((1,len(f))),
                    b_eq=[1.],method="highs")
        assert sol.success and abs(sol.fun+exp(w))<1.e-6
        def obj(s):
            def neg(t):
                return n*log1p(r/t)+s*t
            ans=minimize_scalar(neg,bounds=(.00001,1.e4),method="bounded")
            return -ans.fun-log(1-2*s)/2
        b=minimize_scalar(obj,bounds=(.00001,.49999),method="bounded")
        assert abs(h-b.fun)<1.e-6
        rows.append(dict(n=n,r=r,weak=exp(w),lp=-sol.fun,thermal=exp(h),tilt=exp(b.fun)))
    save("thinfringe-envelope",rows)


def packet(m):
    # Even oscillator amplitudes of a linearly tapered formal momentum eigenvector.
    j=np.arange(m+1)
    z=np.ones(m+1)
    z[1:]=np.sqrt(np.cumprod((2*j[1:]-1)/(2*j[1:])))
    y=np.zeros(2*m+1)
    y[::2]=z*(1-j/(m+1))
    return y/np.linalg.norm(y)


def quadrature(y,b):
    # Gaussian quadrature in momentum for <exp(-i sqrt(2b) P)>.
    p,w=roots_hermite(len(y)+45)
    a=np.ones_like(p)
    f=a*y[0]
    c=sqrt(2)*p
    for j in range(2,len(y)):
        a,c=c,sqrt(2/j)*p*c-sqrt((j-1)/j)*a
        if j%2==0:
            f+=(-1)**(j//2)*y[j]*c
    mass=w*f*f/sqrt(np.pi)
    assert abs(mass.sum()-1)<1.e-9
    return mass@np.cos(sqrt(2*b)*p),mass@(p*p)


def rare():
    # Exact local x=2 thermal, displacement difference sqrt(2), r=1.
    x,r=2.,1.
    b=x*r
    check=[]
    for m in [2,5,15,32]:
        y=packet(m)
        h,v=quadrature(y,b)
        for extra in [2,10,32,64]:
            a=np.diag(np.sqrt(np.arange(1,len(y)+extra)),1)
            g=np.pad(y,(0,extra))
            h2=g@expm(sqrt(b)*(a.T-a))@g
            check.append(dict(m=m,pad=extra,fock=h2,integral=h,error=abs(h-h2),var=v))
        assert abs(h-h2)<1.e-8
    save("thinfringe-fock",check)
    rows=[]
    for j in range(2,15):
        N=2**j
        w,h=costs(N/2,r)
        m=round(sqrt(N))
        z,v=quadrature(packet(m),b)
        assert abs(v-5/(8*m+10))<1.e-8
        seed=log(2/3)-2*m*log(3)
        # Both terms are positive for even N. The thermal remainder is exact.
        l1=seed+N*log(abs(z))
        l2=log1p(-exp(seed))+N*log(abs((exp(-b*x/2)-exp(seed)*z)/(1-exp(seed))))
        joint=np.logaddexp(l1,l2)
        # With only a variance cap x, use a common rare momentum-squeezing choice.
        weight=(x-1)/(N-1)
        mixture=weight*exp(-b/2)+(1-weight)*exp(-N*b/2)
        assert log(mixture)<w+1.e-10 and joint<min(w,h)+1.e-10
        assert z>=1-b*v-1.e-10
        rows.append(dict(N=N,m=m,log_weak=w,log_thermal=h,log_rare=joint,
                         log_variance_only=log(mixture),log_gaussian=-N*r/2,
                         log_product=-N*x*b/2,packet=z,var=v,seedlog=seed))
    save("thinfringe-data",rows)


def test():
    rows=[]
    alt=(1-exp(-2))/2
    for k in (1,8):
        limit=exp(costs(64/(2*k),.98)[0])
        null=(1-limit)/2
        for n in range(100,500001,100):
            cut=int(binom.ppf(.99,n,alt+.002))+1
            a=binom.cdf(cut-1,n,null-.002)
            beta=binom.sf(cut-1,n,alt+.002)
            if max(a,beta)<.01:
                break
        assert max(a,beta)<.01
        rows.append(dict(k=k,Vmax=limit,null_min=null,alt=alt,n=n,cut=cut,alpha=a,beta=beta))
    save("thinfringe-test",rows)


if __name__=="__main__":
    envelopes()
    rare()
    test()
