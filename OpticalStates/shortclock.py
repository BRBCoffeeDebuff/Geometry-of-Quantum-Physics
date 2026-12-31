"""52T. Continuous Chebyshev sampling and two one-turn decisions."""
import numpy as np
from math import cos,sqrt,cosh,pi
from scipy.linalg import expm
from scipy.special import i1
from scipy.integrate import quad
from scipy.stats import binom
from common import save


def transfer(a,x):
    r=a*a-x*x
    return (cosh(sqrt(r)) if r>=0 else cos(sqrt(-r)))/cosh(a)


def matrix(a,x):
    A=np.array([[1j*x,a],[a,-1j*x]])
    return expm(A).trace().real/expm(A.real).trace()


def interior(a,x):
    def f(t):
        h=sqrt(1-t*t)
        return (a*i1(a*h)/h if h else a*a/2)/cosh(a)
    return quad(f,0,1,weight="cos",wvar=x,epsabs=1.e-12,epsrel=1.e-12)[0]


def draw(rng,a,M):
    n=rng.poisson(a,size=M)
    while np.any(n%2):
        ix=n%2==1
        n[ix]=rng.poisson(a,size=np.count_nonzero(ix))
    k=n//2
    u=np.ones(M)
    use=k>0
    u[use]=abs(2*rng.beta(k[use]+1,k[use])-1)
    return u


def main():
    a=.2*pi
    rng=np.random.default_rng(5220)
    rows=[]
    sim=[]
    rates=[]
    for z in [.05,a,1.,2.,pi]:
        b=1/cosh(z)
        M=80000
        u=draw(rng,z,M)
        for x in [0.,z,z+.001,pi,2*pi,4*pi,16*pi,120.25]:
            F=transfer(z,x)
            v=interior(z,x)
            err=max(abs(F-matrix(z,x)),abs(F-v-b*cos(x)))
            assert err<1.e-9
            rows.append(dict(a=z,x=x,score=F,interior_only=v/(1-b),fixed=cos(x),
                             grid=np.mean(np.cos(x*np.round(8*u)/8)),error=err))
            w=np.cos(x*u)
            sd=w.std(ddof=1)/sqrt(M)
            sim.append(dict(a=z,x=x,n=M,mean=w.mean(),exact=F,se=sd,z=(w.mean()-F)/sd if sd else 0))
        rates.append(dict(a=z,edge=b,gap=1-b,ceiling=1-cos(z),
                          signed=(1-b)/(1+b),short_limit=z*z/4))
    save("shortclock-data",rows)
    save("shortclock-draw",sim)
    save("shortclock-scale",rates)
    b=1/cosh(a)
    data=[]
    for x in np.linspace(0,4*pi,481):
        F=transfer(a,x)
        data.append(dict(x=x,order=2+x/(2*pi),score=F,flip=(F-b)/(1+b),fixed=cos(x)))
    save("shortclock-curve",data)
    designs=[]
    for name,target,cap in [("one",1.,b),("flip",(1-b)/(1+b),0.),("five",1.,0.)]:
        null=.5+(.9*target+.1*cap)/3+.0005
        alt=.5+target/3-.0005
        for m in [6000,100000,500000]:
            k=int(binom.isf(.025,m,null))+1
            designs.append(dict(mode=name,n=m,null=null,threshold=k,size=binom.sf(k-1,m,null),
                                alt=alt,power=binom.sf(k-1,m,alt)))
    save("shortclock-power",designs)
    print(max(r["error"] for r in rows),max(abs(r["z"]) for r in sim))
    print([r for r in designs if r["n"]==100000])


if __name__=="__main__":
    main()
