"""Independent normal flags for exact Poisson records at a single writing cost."""
import numpy as np
from scipy.special import ndtri_exp,rel_entr
from scipy.stats import poisson,norm,beta
from common import save

rng=np.random.default_rng(55623)
rows=[]


def add(case,b,l,k,j,value,reference="",extra="",m=""):
    rows.append(dict(case=case,blank=b,mean=l,cap=k,index=j,
                     value=value,reference=reference,extra=extra,trials=m))


def lower(b,l):
    return l*np.log(l/b)-l+b


def bound(b,l):
    rho=-np.expm1(b-l)
    a=(b+l*(abs(np.log(b))+np.log(l+1)))/rho
    return (np.sqrt(a)+np.sqrt(l))**2


def masses(l,k):
    return np.r_[poisson.pmf(np.arange(k),l),poisson.sf(k-1,l)]


def flags(b,l,k):
    p=masses(b,k)
    x=p[1:]/p.cumsum()[1:]
    z=norm.isf(x)
    if l==b:
        return z,np.zeros(k),np.ones(k)/k
    F=poisson.cdf(np.arange(k),b)
    G=poisson.cdf(np.arange(k),l)
    rho=-np.expm1(b-l)
    # Selection weights and amplitudes used by the source, with no count label sent.
    w=np.diff(np.r_[G/F,1.])/rho
    assert min(w)>=-1e-12 and abs(sum(w)-1)<1e-10
    w=w.clip(min=0)
    d=z-ndtri_exp(np.log1p(-x)-(l-b))
    return z,d,w/w.sum()


def direct(z,d,w):
    result=np.zeros(len(z)+1)
    for j,y in enumerate(w):
        # Actual conditional Gaussian flag probabilities, then scan high to low.
        p=norm.sf(z-d*(np.arange(len(z))==j))
        v=1.
        for i in range(len(z)-1,-1,-1):
            result[i+1]+=y*v*p[i]
            v*=1-p[i]
        result[0]+=y*v
    return result


def short(b,l,k):
    z,d,w=flags(b,l,k)
    ref=masses(l,k)
    ans=direct(z,d,w)
    wrong=direct(z,np.maximum(z,0),w)
    e=w@(d**2)/2
    ent=sum(rel_entr(ref,masses(b,k)))
    assert e>=ent-1e-9 and max(abs(ans-ref))<1e-8
    add("finite",b,l,k,"",e,ent,lower(b,l))
    for j,y in enumerate(ref):
        add("analytic",b,l,k,j,ans[j],y,wrong[j])
    for j in range(k):
        add("source",b,l,k,j+1,z[j],d[j],w[j])
    if l>b+.4:
        assert max(abs(wrong-ref))>.01
    for m in [12000,120000]:
        selected=rng.choice(k,size=m,p=w)
        noise=rng.standard_normal((m,k))
        noise[np.arange(m),selected]+=d[selected]
        display=((noise>z)*np.arange(1,k+1)).max(axis=1)
        freq=np.bincount(display,minlength=k+1)/m
        se=np.sqrt(ref*(1-ref)/m)
        assert np.all(abs(freq-ref)<6*se+5/m)
        for j,y in enumerate(freq):
            add("sample",b,l,k,j,y,ref[j],se[j],m)


def full(b,l):
    # Sum over a finite window *without* collapsing the infinite top bin.
    rho=-np.expm1(b-l)
    n=int(np.ceil(l+12*np.sqrt(l)+80))
    i=np.arange(1,n+1)
    logx=poisson.logpmf(i,b)-poisson.logcdf(i,b)
    z=-ndtri_exp(logx)
    d=z-ndtri_exp(np.log1p(-np.exp(logx))+b-l)
    G=poisson.cdf(np.arange(n+1),l)/poisson.cdf(np.arange(n+1),b)
    w=np.diff(G)/rho
    assert abs(np.sum(w)-1)<1e-9 and min(w)>-1e-11
    e=w@(.5*d**2)
    # For J>n use log j <= j, stochastic comparison to Poisson, and
    # E[N(N-1)1{N>n}] = l^2 P(N>=n-1).
    err=2*((b+l)*poisson.sf(n,l)+(1+abs(np.log(b)))*l*poisson.sf(n-1,l)
           +l**2*poisson.sf(n-2,l))/rho
    assert err<1e-8 and lower(b,l)<=e+1e-8<=bound(b,l)+1e-8
    add("full",b,l,"",n,e,lower(b,l),err)
    add("envelope",b,l,"","",bound(b,l),e,lower(b,l))


def main():
    for b in [.04,.7,2.4]:
        for l in [b,b+.002,b+.8,b+3.2]:
            for k in [1,3,12]:
                short(b,l,k)
        for l in b+np.geomspace(.01,10000.,91):
            full(b,l)
        for u in [1,4,8,32,125,1250,12500]:
            full(b,b+.8*u)
    m=50000
    x=beta.ppf(.997,51,m-50)+.0002
    y=beta.ppf(.003,27556,m-27556+1)-.003
    h=rel_entr(y,x)+rel_entr(1-y,1-x)
    assert h>2.25
    add("design",.001,.801,1,"",h,x,y,m)
    save("manymarks-data",rows)
    print(len(rows),rows[-1])


if __name__=="__main__":
    main()
