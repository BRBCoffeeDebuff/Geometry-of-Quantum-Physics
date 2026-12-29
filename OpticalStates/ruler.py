"""One-coordinate reference jitter as a binary calibration of a stretch."""
from math import ceil, exp, sqrt, log, comb, pi
import numpy as np
from scipy.special import gammaln, roots_hermitenorm
from scipy.optimize import minimize
from common import save
from missing import difference


def law(g):
    v = (g**4-1)/4
    t = (g*g-1)/(g*g+1)
    return v,t


def analytic(a,v,eta=1.):
    # vacuum-normalized wave variances after loss in a fixed source.
    return 2/sqrt((2+eta*(a*a-1)+4*v)*(2+eta*(1/a**2-1)))


def effect(n,v):
    # Integrate each matrix element of an ordinary displaced quiet projector.
    j = np.arange(n+1)
    k = (j[:,None]+j[None,:])
    logfac = gammaln(1+j)
    return (np.exp(gammaln(1+k)-gammaln(1+k/2)+k/2*log(v/(2+4*v))
                   -(logfac[:,None]+logfac[None,:])/2)
            *(k%2==0)/sqrt(1+2*v))


def stretch(n,a):
    x = np.zeros(n+1)
    x[0] = sqrt(2*a/(1+a*a))
    for j in range(2,n+1,2):
        x[j] = x[j-2]*(a*a-1)/(a*a+1)*sqrt((j-1)/j)
    return x


def kernel(n,v):
    u,w = roots_hermitenorm(n)
    w = w/sqrt(2*pi)
    K = np.exp(-v*(u[:,None]-u[None,:])**2/2)*np.sqrt(w[:,None]*w[None,:])
    return np.linalg.eigvalsh(K)[::-1]


def main():
    vals,mesh,curve,loss = [],[],[],[]
    for tag,g in [("target",2.),("clock",sqrt(1+.0576)+.24)]:
        v,t = law(g)
        for n in (12,24,48,96,192,384):
            K = kernel(n,v)
            E = effect(n,v)
            w,V = np.linalg.eigh(E)
            x = stretch(n,g)
            wrong = stretch(n,1/g)
            mesh.append(dict(tag=tag,n=n,k0=K[0],k1=K[1],k2=K[2],
                             e0=w[-1],e1=w[-2],e2=w[-3],
                             propagated=x@E@x,wrong=wrong@E@wrong,
                             leading_fidelity=(x@V[:,-1])**2,trace=np.trace(E)))
        target = (1-t)*t**np.arange(3)
        assert np.max(abs(K[:3]-target))<1e-9
        assert np.max(abs(w[-1:-4:-1]-target))<1e-9
        assert abs(analytic(g,v)-x@E@x)<1e-10
        assert abs(analytic(1/g,v)-wrong@E@wrong)<1e-10
        # Discrete variance-matched control and parity-mixed preparation
        cat = (1+exp(-2*v))/2
        amps = np.zeros(len(x))
        j = np.arange(0,len(x),2)
        amps[j] = np.exp(-v/2+(j*log(v)-gammaln(1+j))/2)/sqrt(cat)
        assert abs(amps@amps-1)<1e-10
        vals.append(dict(tag=tag,g=g,v=v,lambda_ratio=t,maximum=1-t,
                         classical=analytic(1,v),misaligned=analytic(1/g,v),
                         dephased=(x*x)@np.diag(E),gap=(1-t)**2,
                         discrete_cat=cat,continuous_cat=amps@E@amps,
                         discrete_target=2*g/(1+g*g)*exp(-2*v/(1+g*g))))
        for a in np.geomspace(.25,6,161):
            curve.append(dict(tag=tag,input_gain=a,rate=analytic(a,v),classical=analytic(1,v)))
        for eta in (1.,.999,.99,.98,.95,.90,.75,.50,.25,0.):
            q = analytic(g,v,eta)
            loss.append(dict(tag=tag,transmission=eta,quiet=q,
                             overlap_lower=max(0.,1-(1-t-q)/(1-t)**2)))
    save("ruler-data",vals)
    save("ruler-mesh",mesh)
    save("ruler-curve",curve)
    save("ruler-loss",loss)
    h = vals[0]
    separation = h["maximum"]-h["classical"]
    bias = .002
    risk = .01
    def N(tol):
        return ceil(log(1/risk)/(2*tol**2))
    save("ruler-test",[dict(g=2.,cutoff=(h["maximum"]+h["classical"])/2,
                            separation=separation,bias=bias,directional_risk=risk,
                            launches=N(separation/2-bias),
                            target_fidelity=.99,deficit_at_target=.01*h["gap"],
                            ideal_precision_launches=N(.01*h["gap"]),
                            tighter_bias=.0004,precision_launches=N(.01*h["gap"]-.0004))])


def doubled():
    # Coordinates after mathematical inverse stretch. All inputs here are finite.
    rng = np.random.default_rng(360519)
    inputs = [np.array([[1.,0]]),np.array([[0.,1.]]),
              np.array([[.98,0,sqrt(1-.98**2)]]), np.diag([sqrt(.97),sqrt(.03)])]
    for k in [1,2,3]:
        for width in [3,5,8,10]:
            inputs.append(rng.normal(size=(k,width))+1j*rng.normal(size=(k,width)))
    table = []
    for i,V in enumerate(inputs):
        V = V/np.linalg.norm(V)
        n = V.shape[1]
        rho = V.T@V.conj()
        def mass(z):
            a = np.ones(n,complex)
            a[1:] = np.cumprod(z/np.sqrt(np.arange(1,n)))
            return np.exp(-abs(z)**2)*np.vdot(a,rho@a).real
        best = max(float(-minimize(lambda p:-mass(complex(*p)),start,
                                   method="Nelder-Mead",options={"xatol":1e-10,"fatol":1e-12}).fun)
                   for start in [(0,0),(1,0),(0,1),(-1,-1),(2,-1),(-2,1)])
        counts = np.zeros(2*n-1)
        for f in V:
            for g in V:
                A = np.zeros((len(counts),len(counts)),complex)
                for a,x in enumerate(f):
                    for b,y in enumerate(g):
                        for j in range(a+b+1):
                            A[a+b-j,j] += x*y*difference(a,b,j)
                counts += (abs(A)**2).sum(axis=0)
        # independent integration of 2 Q^2 by Hermite cubature
        u,w = roots_hermitenorm(2*n+1)
        sq = sum(w[a]*w[b]*mass(z)**2*exp(2*abs(z)**2)/(2*pi)
                 for a,x in enumerate(u) for b,y in enumerate(u) for z in [.5*(x+1j*y)])
        assert abs(sq-counts[0])<1e-10 and abs(counts.sum()-1)<1e-10
        rate = .4*(counts@(.6**np.arange(len(counts))))
        delta = (.4-rate)/.16
        lower = max(0,1-2*delta/(1-delta)) if delta<1 else 0
        assert best>=lower-1e-8 and 1-counts[0]>=best*(1-best)-1e-8
        table.append(dict(case=i,width=n,components=len(V),relative_vacuum=counts[0],
                          integral=sq,best_found=best,quiet=rate,overlap_bound=lower))
    save("ruler-pairs",table)
    data = []
    for a in (0.,.25,.5,1.,2.,3.,4.):
        # common or independent signs of a displaced stretched pulse
        data.append(dict(alpha_before_stretch=a,shared=.4,
                         independent=.2*(1+exp(-.8*a*a)),
                         purity=(1+exp(-4*a*a))/2))
    save("ruler-shared",data)


if __name__=="__main__":
    main()
    doubled()
