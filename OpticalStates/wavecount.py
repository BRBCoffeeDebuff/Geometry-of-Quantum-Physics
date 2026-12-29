"""41B. Count neutral waves in a fixed basis after a minimum transfer."""
from math import exp,log,sqrt,ceil,pi
import numpy as np
from scipy.special import exp1
from scipy.integrate import quad
from scipy.optimize import brentq,minimize_scalar
from visible_modes import expand
from common import save

SEED=412026


def rates(x,w,eta=1.):
    mu=2*eta*exp1(x)
    s=eta*(1+x)*exp(-x)
    b=w*(1-s)+(1-w)*exp(-mu)
    one=w*s+(1-w)*mu*exp(-mu)
    return dict(x=x,w=w,eta=eta,mu=mu,neutral=s,blank=b,one=one,many=1-b-one)


def grade(K,cutoff,eta,center=True):
    # Resolve oscillator partitions by their largest allowed total grade.
    # Cumulate vacuum and exactly-one coefficients after efficiency thinning.
    h=.5/(K-.5 if center else K)
    M=int(cutoff/h)
    Z=np.zeros(M+1)
    O=np.zeros(M+1)
    Z[0]=1.
    for j in range(1,M+1):
        a=Z[j-K] if j>=K else 0.
        b=O[j-K] if j>=K else 0.
        Z[j]=Z[j-1]+2*(Z[j-1]-eta*a)/j
        O[j]=O[j-1]+2*(O[j-1]-eta*b+eta*a)/j
    j=np.arange(M+1)
    t=-np.expm1(-h)
    weights=t*t*np.exp(-j*h)
    mass=weights@(j+1)
    blank=weights@np.diff(Z,prepend=0.)
    one=weights@np.diff(O,prepend=0.)
    same=eta*(weights[K-1:]@((j+1)[K-1:]))
    ref=rates(.5,0.,eta)
    return dict(K=K,energy=cutoff,midpoint=int(center),eta=eta,h=h,grades=M,
                omitted=1-mass,blank=blank,one=one,same=same,
                discrepancy=max(abs(one-ref['one']),abs(blank-ref['blank']),abs(same-ref['neutral'])))


def grids():
    rows=[grade(16,c,.8) for c in [4,10,20,40]]
    rows.extend(grade(K,40,.8) for K in [2,4,8,32,64,256,1024,4096,8192])
    rows.extend(grade(K,40,.8,False) for K in [16,256,4096])
    rows.append(grade(8192,40,1.))
    save("wavecount-grid",rows)
    assert max(r['discrepancy'] for r in rows if r['K']==8192)<1.e-8


def direct():
    rows=[]
    for N in [1,2,4,8,12,16]:
        states=expand(np.ones(N))
        broken=expand(np.array([(-1)**j for j in range(N)]))
        def primary(r):
            return sum(p for part,p in r if len(part)==1)
        assert abs(primary(states)-1)<1.e-10
        rows.append(dict(level=N,partitions=len(states),neutral=primary(states),
                    broken=primary(broken),total=sum(p for _,p in states)))
    save("wavecount-modes",rows)


def axes():
    rng=np.random.default_rng(SEED)
    rows=[]
    for m in [2,3,4,8]:
        for count in [64,1024,8192]:
            V,_=np.linalg.qr(rng.normal(size=(count,m,2))+1j*rng.normal(size=(count,m,2)))
            u,v=V[:,:,0],V[:,:,1]
            w=np.sum(abs(u*v)**2,axis=1)
            assert w.max()<=.5+1.e-10
            rows.append(dict(m=m,draws=count,mean=w.mean(),largest=w.max(),
                  error=max(abs(np.sum(u*v.conj(),axis=1))),embedded=.5))
    save('wavecount-axes',rows)


def filter_check():
    # Matched coherent mode with a small, oppositely signed low-frequency part.
    # A unitary temporal filter can use the whole selected mode. Calculate
    # every norm and inner product by integrating over a finite band.
    rows=[]
    for logspan in [2,4,8,12,24,48,100,200,500]:
        a=exp(-logspan)
        G=(1+a)*exp(-a)
        J=sqrt(2)*exp(-a)
        H=2*exp1(a)
        s=J/sqrt(G)
        t=sqrt(max(0,H-s*s))
        # Angle from the signal towards minus the orthogonal component of
        # the coherent displacement such that its measured amplitude is one.
        angle=brentq(lambda y:s*np.cos(y)-t*np.sin(y)-1,0,pi/2)
        A=(np.cos(angle)+s*np.sin(angle)/t)/sqrt(G)
        B=-np.sin(angle)/t
        # Independent log-frequency quadrature. Include a split at x=1.
        def inner(f):
            return sum(quad(lambda u:f(exp(u)),l,r,epsabs=2.e-12,epsrel=1.e-12)[0]
                       for l,r in [(-logspan,0),(0,log(80))])
        def v(x):
            return A*x+B*sqrt(2)
        mass=inner(lambda x:exp(-x)*v(x)**2)
        mu=inner(lambda x:exp(-x)*v(x)*sqrt(2))**2
        signal=inner(lambda x:exp(-x)*v(x)*x)**2
        assert max(abs(mass-1),abs(mu-1),abs(signal-G*np.cos(angle)**2))<1.e-8
        rows.append(dict(logspan=logspan,lower=a,angle=angle,norm=mass,mu=mu,
                    capture=signal,one=.5*(signal+mu*exp(-mu))))
    save("wavecount-filter",rows)


def optimum():
    def equation(x):
        m=2*exp1(x)
        return 2*(m-1)*exp(-m)-x*x
    x=brentq(equation,.1,.9,xtol=1.e-14)
    def independent(t):
        mu=quad(lambda z:2*exp(-z)/z,t,np.inf,epsabs=1.e-13,epsrel=1.e-12)[0]
        q=quad(lambda z:z*exp(-z),t,np.inf,epsabs=1.e-13,epsrel=1.e-12)[0]
        return -.5*(mu*exp(-mu)+q)
    result=minimize_scalar(independent,bounds=(.05,3.),method="bounded",options={'xatol':1.e-13})
    best=rates(x,.5)
    assert abs(result.fun+best['one'])<1.e-10 and abs(result.x-x)<1.e-7
    save('wavecount-best',[dict(**best,second_x=result.x,second_rate=-result.fun,
                               general=(1+exp(-1))/2)])
    rows=[]
    for eta in [1.,.8]:
        for x in np.geomspace(.001,10.,301):
            for w in [0.,.5]:
                rows.append(rates(x,w,eta))
    save('wavecount-curve',rows)
    data=[rates(.5,w,e) for e in [1.,.8] for w in [0.,.125,.25,.5]]
    save('wavecount-data',data)
    contrast=data[-1]['one']-data[-4]['one']
    bias=.02
    threshold=contrast/2
    n=ceil(log(100)/(threshold-bias)**2)
    save("wavecount-test",[dict(gap=contrast,bias=bias,n=n,threshold=threshold,
              count_gap=int(n*threshold)+1,error=exp(-n*(threshold-bias)**2),
              previous=exp(-(n-1)*(threshold-bias)**2))])


if __name__=="__main__":
    optimum()
    direct()
    axes()
    filter_check()
    grids()
