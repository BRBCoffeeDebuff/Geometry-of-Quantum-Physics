"""51Q. Moving periodic questions on a general positive clock spectrum."""
from functools import lru_cache
from math import pi,exp,sin,cos,expm1,sqrt
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre
from common import save


def average(d,K):
    return np.exp(1j*pi*K*d)*np.sinc(K*d)


def timegrid(cells):
    # Integrate |w|^2 in u = eta*time. Both tails included by symmetry.
    x,w=roots_legendre(16)
    u=(pi*(np.arange(cells)[:,None]+.5*(x+1))).ravel()
    mu=(pi*np.broadcast_to(w,(cells,16))).ravel()
    return u,mu*4*pi*np.cos(u/2)**2/(pi*pi-u*u)**2


def transform(x):
    x=abs(x)
    return 0. if x>=1 else (1-x)*cos(pi*x)+sin(pi*x)/pi


def amp(z,eta):
    return sqrt(2/eta)*np.sin(pi*np.clip(z/eta,0,1))*((z>0)&(z<eta))


def fibre(E,eta,K):
    # Direct Gram blocks for the two-level sum port. Fractional variable y.
    hi=int(max(E)+eta)+1
    grid=np.arange(hi)
    delta=grid[:,None]-np.array(E)
    cuts=sorted(set([0.,1.]+[p%1 for p in E]+[(p+eta)%1 for p in E]))
    mass=np.zeros(hi)
    mat=np.zeros((hi,hi),complex)
    x,w=roots_legendre(32)
    for lo,up in zip(cuts,cuts[1:]):
        y=lo+(up-lo)*(x+1)/2
        wt=w*(up-lo)/2
        f=amp(y[:,None,None]+delta,eta)
        mass+=np.einsum("yni,y->n",f*f,wt)/2
        tensor=np.einsum("yni,ymj,y->nimj",f,f,wt)
        mat+=np.sum(tensor*average(-delta[:,:,None,None]+delta,K),axis=(1,3))/4
    assert abs(mass.sum()-1)<1.e-9
    return grid@mass,np.array([np.trace(mat,offset=-k) for k in range(hi)])


@lru_cache(None)
def time_transform(d):
    def density(u):
        return 2*pi*(np.sinc((u-pi)/(2*pi))/(pi+u))**2
    if abs(d)<2.3:
        u,mu=timegrid(1024)
        return mu@np.cos(d*u)
    return quad(density,0,np.inf,weight="cos",wvar=abs(d),epsabs=1.e-11,
                limit=300,limlst=300)[0]


def direct(E,K,eta):
    # Hard time window integrated analytically over cycles, numerically inside one.
    gap=E[1]-E[0]
    x,w=roots_legendre(48)
    angle=pi*(x+1)
    true=.5+.5*np.real(average(gap,K)*np.exp(1j*gap*(angle-pi))/np.sinc(gap)) if gap!=1 else .5+.5*np.cos(angle)
    # Robust independent evaluation by geometric sum, including integral gaps.
    exact=.5+.5*np.real(np.exp(1j*gap*angle)*np.mean(np.exp(2j*pi*gap*np.arange(K))))
    assert max(abs(exact-true))<1.e-9
    B,cf=fibre(E,eta,K)
    worst=0.
    for k in range(len(cf)):
        hard=w@(exact*np.exp(-1j*k*angle))/2
        for d in [gap-k,-gap-k,-k]:
            val=time_transform(d/eta)
            worst=max(worst,abs(val-transform(d/eta)))
        line=sum(a*average(d,K)*time_transform(d/eta) for a,d in
                 [(.5,-k),(.25,gap-k),(.25,-gap-k)])
        check=.5*average(-k,K)+.25*(average(gap-k,K)+average(-gap-k,K))
        worst=max(worst,abs(hard-check),abs(cf[k]-line))
    assert worst<1.e-8 and B<=np.mean(E)+eta/2+1.e-10
    hard1=.25*(average(gap-1,K)+average(-gap-1,K))
    return dict(energy0=E[0],energy1=E[1],K=K,eta=eta,mean=np.mean(E),
                floor_mean=np.mean(np.floor(E)),surrogate=B,hard_fringe=4*abs(hard1),
                smooth_fringe=4*abs(cf[1]) if len(cf)>1 else 0.,worst=worst)


def main():
    grids=[]
    for n in [16,64,256,1024]:
        u,mu=timegrid(n)
        grids.append(dict(cells=n,mass=mu.sum(),abs_mean=mu@u,second=mu@(u*u),
                          transform_error=max(abs(mu@np.cos(d*u)-transform(d))
                                              for d in [0.,.15,.5,.8,1.,2.2])))
    save("foldclock-mesh",grids)
    rows=[direct(E,K,.8/sqrt(K)) for E in [(0.,1.),(.31,1.31),
          (0.,sqrt(2)),(0.,.997)] for K in [1,4,17,64,1024]]
    save("foldclock-data",rows)
    scan=[]
    for K in np.unique(np.rint(np.geomspace(1,1.e7,160)).astype(int)):
        eta=1/sqrt(K)
        # Exponential input spectrum of mean 1/2. Conditional on a window
        # frequency v in [0,1], sum Pr[energy + v >= n] over n >= 1.
        value=quad(lambda x:2*sin(pi*x)**2*exp(2*eta*x)/expm1(2),0,1,epsabs=1.e-12)[0]
        aux=sum(quad(lambda x:2*sin(pi*x)**2*exp(-2*(j-eta*x)),0,1)[0]
                for j in range(1,30))
        assert abs(value-aux)<1.e-9
        scan.append(dict(K=K,eta=eta,continuous=value,continuous_limit=1/expm1(2),
            drift=abs(average(-.003,K)),on_grid=1.,safety=1/sqrt(3.763741223329*K)))
    save("foldclock-curve",scan)
    print(max(row["worst"] for row in rows),grids[-1])


if __name__=="__main__":
    main()
