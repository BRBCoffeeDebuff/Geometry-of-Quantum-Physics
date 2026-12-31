"""Exact Gaussian shift needed for capped Poisson counts, including a finite reader."""
import numpy as np
from scipy.stats import norm,poisson,beta
from scipy.special import ndtri_exp,gammaln
from scipy.optimize import linprog
from common import save

rng=np.random.default_rng(55621)
rows=[]


def put(case,l0,l1,k,d,p="",q="",b="",s="",m=""):
    rows.append(dict(case=case,low=l0,high=l1,threshold=k,distance=d,
                     low_rate=p,high_rate=q,check=b,se=s,trials=m))


def close(x,y):
    assert np.max(abs(np.asarray(x)-y))<1e-8,(x,y)


def logtail(n,l):
    # First Poisson term times the decreasing factorial-tail series.
    n=np.asarray(n,dtype=float)
    s=h=np.ones_like(n)
    for j in range(1,256):
        h=h*l/(n+j)
        s=s+h
        if h.max()<1e-18:
            break
    return -l+n*np.log(l)-gammaln(n+1)+np.log(s)


def gap(k,a,b):
    return ndtri_exp(logtail(k,b))-ndtri_exp(logtail(k,a))


def masses(a,k):
    return np.r_[poisson.pmf(np.arange(k),a),poisson.sf(k-1,a)]


def reader(a,b,k,d):
    # Test receiver using a finite set of cut thresholds. Every row of M
    # specifies a random output given the interval of the observed normal.
    p=masses(a,k)
    q=masses(b,k)
    t=norm.isf(poisson.sf(np.arange(k),a))
    u=np.diff(np.r_[0.,norm.cdf(t-d),1.])
    j=k+1
    A=np.vstack([np.kron(np.eye(j),np.ones(j)),np.kron(p,np.eye(j)),np.kron(u,np.eye(j))])
    y=np.r_[np.ones(j),p,q]
    sol=linprog(np.zeros(j*j),A_eq=A,b_eq=y,bounds=(0,1),method="highs",
                options={"primal_feasibility_tolerance":1e-10,"dual_feasibility_tolerance":1e-10})
    if sol.status==2:
        return None
    assert sol.success
    M=sol.x.reshape(j,j)
    close(M.sum(axis=1),1.)
    close(p@M,p)
    close(u@M,q)
    return t,M,p,q


def sample(a,b,k,d):
    t,M,p,q=reader(a,b,k,d)
    for i,z in enumerate(M):
        for j,v in enumerate(z):
            put("kernel",a,b,k,d,i,j,v)
    for L in [10000,180000]:
        for tag,dist,law in [("off",0,p),("on",d,q)]:
            r=np.searchsorted(t,rng.normal(size=L)+dist)
            out=(rng.random((L,1))>M[r,:k].cumsum(axis=1)).sum(axis=1)
            h=np.bincount(out,minlength=k+1)/L
            for j,x in enumerate(law):
                se=np.sqrt(x*(1-x)/L)
                assert abs(h[j]-x)<6*se+5/L
                put(tag,a,b,k,d,j,h[j],x,se,L)


def main():
    for a,b in [(.04,.84),(.01,.21),(.45,1.05),(2.4,4.1)]:
        k=np.arange(1,1001)
        v=gap(k,a,b)
        ref=norm.ppf(poisson.sf(k[:40]-1,b))-norm.ppf(poisson.sf(k[:40]-1,a))
        close(v[:40],ref)
        for j in [1,2,3,4,8,16,32,64,128,256,512,1000]:
            put("cap",a,b,j,max(v[:j]),poisson.sf(j-1,a) if j<=40 else "",
                poisson.sf(j-1,b) if j<=40 else "",v[j-1])
        for j in [10**r for r in range(2,12)]:
            put("large",a,b,j,float(gap(j,a,b)),"","",np.log(b/a)*np.sqrt(j/(2*np.log(j))))
        for j in [1,2,3,4] if a>.1 else [1,2]:
            d=max(v[:j])
            assert reader(a,b,j,d-.01) is None
            sample(a,b,j,d)
    # A single sign-known pulse with mean input photon number one.
    for dist in np.linspace(0.,3.,151):
        for j in [1,2]:
            x=poisson.sf(j-1,.04)
            y=poisson.sf(j-1,.84)
            put("curve",.04,.84,j,dist,x,y,norm.cdf(norm.ppf(x)+dist))
    for pulse in [0,1]:
        L=200000
        count=rng.binomial(rng.poisson(pulse,size=L),.8)+rng.poisson(.04,size=L)
        for j in [1,2,3]:
            x=poisson.sf(j-1,.04+.8*pulse)
            f=(count>=j).mean()
            se=np.sqrt(x*(1-x)/L)
            assert abs(f-x)<6*se
            put("thinned",.04,.84,j,2,pulse,f,x,se,L)
    m=50000
    lo=beta.ppf(.997,40,m-39)+.00005
    hi=beta.ppf(.003,10283,m-10283+1)-.003
    put("design",.04,.84,2,norm.ppf(hi)-norm.ppf(lo),lo,hi,norm.cdf(norm.ppf(lo)+2.02),"",m)
    save("counttail-data",rows)
    print(len(rows),rows[-1])


if __name__=="__main__":
    main()
