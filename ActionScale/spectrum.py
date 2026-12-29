"""Energy histograms, bounded scores and a moment-matched three-level system."""
from math import sqrt,exp,e,log,ceil
from scipy.special import gammainc,ive
from scipy.stats import poisson
from scipy.integrate import quad
import numpy as np
from common import save

B=2*e
E=np.array([0.,1.,B])
high=exp(-1)/(B-1)
P=np.array([1/e,1-1/e-high,high])
edges=np.r_[0.,.25,.5,1.,1.5,2.,3.,4.,5.,7.,10.,np.inf]


def transform(s):
    return exp(-s/(1+s))


def density(y):
    if y==0.:
        return 1/e
    # Stable form of exp(-1-y)*I_1(2 sqrt(y))/sqrt(y).
    z=sqrt(y)
    return exp(-(z-1)**2)*ive(1,2*z)/z


def discrete(s):
    return P@np.exp(-s*E)


def scores():
    assert max(abs(P.sum()-1),abs(P@E-1),abs(P@E**2-3))<1e-12
    rows=[]
    for s in (0.,.5,1.,2.,4.):
        exact=transform(s)
        integral=quad(lambda t:density(t)*exp(-s*t),0,np.inf,epsabs=1e-12,epsrel=1e-12)[0]+1/e
        for n in (1,3,5,8,12,16,24):
            k=np.arange(n+1)
            value=poisson.pmf(k,1)@(1/(1+s))**k
            rows.append(dict(s=s,exact=exact,other=discrete(s),density=integral,n=n,
                   truncated=value,defect=abs(exact-value),tail=poisson.sf(n,1)))
        assert abs(integral-exact)<1e-10 and rows[-1]["tail"]<1e-10
    save("spectrum-score",rows)
    gap=transform(1)-discrete(1)
    assert gap>.01
    tol=gap/2-.005
    n=ceil(log(100)/(2*tol**2))
    save("spectrum-test",[dict(exact=transform(1),other=discrete(1),gap=gap,
                cut=(transform(1)+discrete(1))/2,bias=.005,tol=tol,n=n,risk=exp(-2*n*tol**2))])


def samples():
    rng=np.random.default_rng(3322001)
    n=2**20
    # Use exponential interarrival times to generate a Poisson process on [0,1].
    # Each arrival carries an independent exponential energy.
    t=rng.exponential(size=n)
    Y=np.zeros(n)
    ix=np.flatnonzero(t<=1)
    while ix.size:
        Y[ix]+=rng.exponential(size=ix.size)
        t[ix]+=rng.exponential(size=ix.size)
        ix=ix[t[ix]<=1]
    rows=[]
    for k in (10,12,14,16,18,20):
        y=Y[:2**k]
        for s in (.5,1.,2.):
            z=np.exp(-s*y)
            rows.append(dict(n=y.size,s=s,mean=y.mean(),var=y.var(),atom=np.mean(y==0.),
                      score=z.mean(),target=transform(s),error=z.mean()-transform(s),
                      se=z.std(ddof=1)/sqrt(y.size)))
    save("spectrum-mc",rows)
    rows=[]
    def add(label,lo,hi,exact,other,data):
        rows.append(dict(bin=label,left=lo,right=hi,exact=exact,other=other,simulated=data,
                         se=sqrt(exact*(1-exact)/n)))
    add("zero",0.,0.,1/e,P[0],np.mean(Y==0))
    k=np.arange(1,25)
    for a,b in zip(edges[:-1],edges[1:]):
        f=poisson.pmf(k,1)@(gammainc(k,b)-gammainc(k,a))
        g=quad(density,a,b,epsabs=1e-12,epsrel=1e-12)[0]
        assert abs(f-g)<1e-10
        label=f"({a:g},{b:g}]"
        add(label,a,b,f,P[(E>a)&(E<=b)].sum(),np.mean((Y>a)&(Y<=b)))
    assert abs(sum(r["exact"] for r in rows)-1)<1e-10
    save("spectrum-data",rows)


def alternative():
    rows=[]
    for u in (0.,.005,.01,.025,.05,.1,.2,.25,.5,.75,1.,1.5,2.,3.,4.,6.):
        phi=np.sqrt(P)*np.exp(-u*E)
        phi/=np.linalg.norm(phi)
        m=phi@(E*phi)
        rate=np.linalg.norm((E-m)*phi)**2
        cap=2/(1+2*u)**3
        h=1e-5
        clock=np.linalg.norm((np.exp(-1j*h*E)-np.vdot(phi,phi*np.exp(-1j*h*E)))*phi)**2/h**2
        plus=phi*np.exp(-h*E)
        minus=phi*np.exp(h*E)
        depth=np.linalg.norm(plus/np.linalg.norm(plus)-minus/np.linalg.norm(minus))**2/(4*h*h)
        assert max(abs(rate-clock),abs(rate-depth))<1e-8
        rows.append(dict(u=u,mean=m,cap_mean=1/(1+2*u)**2,atom=phi[0]**2,
                    speed2=rate,cap2=cap,clock=clock,depth=depth,violation=rate-cap))
    assert max(x["violation"] for x in rows)>.001
    save("spectrum-control",rows)


if __name__=="__main__":
    scores()
    samples()
    alternative()
