"""42M. Reflection, the current and a scale-mixture control."""
from math import exp,cosh,pi,sqrt,log,ceil
import numpy as np
from scipy.integrate import quad
from common import save

PROBES=((1.,.5),(2.,.5),(5.,.5),(.29,.28))
VAR=4*log(2)/pi


def spectral(centre,a,w):
    return exp(-(centre-a)*w)*(-np.expm1(-a*w))**2/(a*w*w) if w else a


def laplace(p,q):
    return quad(lambda w:w*spectral(*p,w)*spectral(*q,w)/pi,0,np.inf,
                epsabs=2.e-13,epsrel=2.e-12)[0]


def split(n):
    x,w=np.polynomial.legendre.leggauss(n)
    return np.r_[x-1,x+1]/2,np.tile(w,2)*(1-np.abs(np.r_[x-1,x+1]/2))/2


def pair(p,q,n):
    t,a=p
    s,b=q
    x,w=split(n)
    return a*b/pi*w@(1./(t+s+a*x[:,None]+b*x[None,:])**2)@w


def matrix():
    rows,details=[],[]
    ref=np.array([[laplace(p,q) for p in PROBES] for q in PROBES])
    for n in (2,4,8,16,32,64):
        G=np.array([[pair(p,q,n) for p in PROBES] for q in PROBES])
        vals=np.linalg.eigvalsh(G)
        rows.append(dict(nodes_per_half=n,max_error=np.max(abs(ref-G)),
                         first_three_error=np.max(abs(ref[:3,:3]-G[:3,:3])),
                         min_odd=vals[0],min_even=-vals[-1],
                         min_second_chaos=np.linalg.eigvalsh(2*G**2).min(),
                         min_exponential=np.linalg.eigvalsh(np.exp(G)).min()))
    for i,(t,a) in enumerate(PROBES):
        for j,(s,b) in enumerate(PROBES):
            details.append(dict(i=i,j=j,t=t,a=a,s=s,b=b,laplace=ref[i,j],integral=G[i,j]))
    assert rows[-1]["max_error"]<1.e-6 and vals[0]>0
    save("reflection-data",rows)
    save("reflection-gram",details)


def spectrum():
    # Hard frequency cutoff for equal tents and a displacement by 1/2.
    # Lower-frequency and higher-frequency errors are not statistical.
    rows=[]
    for cutoff in (8,32,128,512,2048,8192):
        m=ceil(cutoff/2)
        x,w=np.polynomial.legendre.leggauss(16)
        k=((2*np.arange(m)[:,None]+1+x)*cutoff/(2*m)).ravel()
        weights=np.tile(w,m)*cutoff/(2*m)
        spec=weights*k*np.sinc(k/(2*pi))**4/pi
        rows.append(dict(cutoff=cutoff,variance=spec.sum(),var_error=spec.sum()-VAR,
                          commutator_imag=2*spec@np.sin(k/2),
                          commutator_error=2*spec@np.sin(k/2)-1.25,
                          coherent_energy=spec@k,energy_error=spec@k-2.))
    save("reflection-cutoff",rows)
    assert abs(rows[-1]["commutator_error"])<1.e-6 and abs(rows[-1]["var_error"])<1.e-6


def cluster():
    # Cosines distinguish shared random scale even when correlations tend to zero.
    rows=[]
    for D in [2.1,2.5,3,4,6,12,24,48,96,192]:
        rho=-laplace((D/2,1),(D/2,1))/VAR
        for label,levels in (("gaussian",(1.,)),("mixture",(.5,1.5))):
            mean=np.mean([exp(-2*v) for v in levels])
            prod=np.mean([exp(-4*v)*cosh(4*rho*v) for v in levels])
            limit=np.mean([exp(-4*v) for v in levels])-mean**2
            rows.append(dict(model=label,D=D,rho=rho,mean=mean,product=prod,
                             connected=prod-mean**2,asymptote=limit))
    save("reflection-cluster",rows)


def samples():
    rng=np.random.default_rng(4210)
    rows=[]
    target=(exp(-2),(exp(-1)+exp(-3))/2)
    threshold=sum(target)/2
    n=ceil(2*log(100)/((target[1]-target[0])/2-.005)**2)
    for name,p in zip(("gaussian","mixture"),target):
        for m in (n,100000,1000000):
            z=rng.standard_normal(m)
            if name=="mixture":
                z*=np.sqrt(.5+rng.integers(0,2,m))
            c=np.cos(2*z)
            se=c.std(ddof=1)/sqrt(m)
            rows.append(dict(model=name,m=m,variance=z.var(),kurtosis=np.mean(z**4)/z.var()**2,
                    expected=p,statistic=c.mean(),se=se,z=(c.mean()-p)/se,
                    decision_n=n,threshold=threshold,decision="mixture" if c.mean()>threshold else "gaussian"))
    save("reflection-sampling",rows)


if __name__=="__main__":
    matrix()
    spectrum()
    cluster()
    samples()
