"""Sharp positive energies agreeing on every coherent first moment."""
from math import log,ceil
import numpy as np
from scipy.linalg import eigh,solve
from scipy.special import digamma
from scipy.stats import poisson
from common import save


def scores(mu,s,cut):
    i=np.arange(cut)
    p=poisson.pmf(i,mu)
    # Exponential series, independently of the generalized eigensystem.
    delta=1.+digamma(1+s)+np.euler_gamma
    value=s/(i+s)
    alt=value+(i>0)*s/(i+s)**2/delta
    rounded=value.copy()
    odd=i[1::2]
    rounded[1::2]=.5*(s/(odd+s-1)+s/(odd+s+1))
    return p@value,p@alt,p@rounded


def reference():
    rows=[]
    design=[]
    for s in [1.,2.]:
        for mu in [.25,1.,2.]:
            for L in [3,6,12,24,48]:
                u,v,r=scores(mu,s,L)
                a=(1-np.exp(-mu))/mu if s==1 else 2*(mu-1+np.exp(-mu))/mu**2
                if L==48:
                    assert abs(u-a)<1e-12
                rows.append(dict(s=s,mu=mu,cutoff=L,standard=u,alternate=v,gap=v-u,
                                 poisson_sum=a,rounded=r,classical=s/(s+mu)))
            if s==mu==1:
                N=ceil(log(100)/(2*((v-u)/2-.005)**2))
                design.append(dict(standard=u,alternate=v,threshold=(u+v)/2,
                                   bias=.005,risk=.01,launches=N))
    save('forms-data',rows)
    save('forms-test',design)


def galerkin():
    data=[]
    spectra=[]
    for K in [2,4,8,16,32,64,128,256]:
        # Omit the decoupled blank. Basis e1 through eK, then the entire w.
        n=np.arange(1,K+1,dtype=float)
        G=np.eye(K+1)
        G[:-1,-1]=G[-1,:-1]=1/n
        G[-1,-1]=np.pi**2/6
        tail=G[-1,-1]-np.sum(n**-2)
        Q=np.diag(np.r_[n,1.])
        E,B=eigh(Q,G)
        assert E[0]>0
        weights=(G@B)[:-1,:]**2
        first=weights@E
        second=weights@(E**2)
        if K<=32:
            assert np.max(abs(first-n))<1e-9
            assert abs(second[0]-1-1/tail)<1e-9
        if K in [8,32,128,256]:
            for k,x in enumerate(E):
                spectra.append(dict(K=K,index=k,energy=x,weight_on_one=weights[0,k]))
        for s in [1.,2.]:
            z=weights@(s/(s+E))
            direct=np.diag(s*G@solve(Q+s*G,G,assume_a='pos'))[:-1]
            den=1+s*np.sum(1/(n*(n+s)))+s*tail
            schur=s/(s+n)+s/(s+n)**2/den
            assert max(np.max(abs(z-direct)),np.max(abs(z-schur)))<1e-9
            for mu in [.25,1.,2.]:
                p=poisson.pmf(n,mu)
                score=np.exp(-mu)+p@z
                u,v,r=scores(mu,s,48)
                if K==256:
                    assert abs(score-v)<.001
                data.append(dict(K=K,mu=mu,s=s,low=E[0],mean_one=first[0],
                                 variance_one=second[0]-first[0]**2,
                                 expected_variance=1/tail,first_score=z[0],
                                 estimate=score,analytic=v,error=abs(v-score),
                                 poisson_tail=poisson.sf(K,mu),
                                 linear_error=np.max(abs(z-direct)),
                                 first_error=np.max(abs(first-n))))
    save('forms-grid',data)
    save('forms-spectrum',spectra)


if __name__=="__main__":
    reference()
    galerkin()
