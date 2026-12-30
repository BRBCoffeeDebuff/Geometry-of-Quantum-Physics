"""43T. A randomly tuned dark output on three controlled preparations."""
from itertools import product
from math import sqrt,pi
import numpy as np
from scipy.stats import binom
from twomix import feature
from oneport import H
from common import save

seed = 430020


def detected(v,u,w):
    # First row of a unitary on three paths and one empty input.
    a,b = np.exp(-1j*u),np.exp(-1j*w)
    row = np.stack([a*b/2,-(a+b)/np.sqrt(8),np.full_like(a,.5),
                    (a-b)/np.sqrt(8)],-1)
    assert np.max(abs(np.sum(abs(row)**2,axis=-1)-1)) < 1e-12
    inp = v*np.array([.5,1/sqrt(2),.5])[:,None]
    out = np.sum(row[...,:3,None]*inp,axis=-2)
    return np.sum(abs(out)**2,axis=-1)


def trial(key,nx,nt,ng,which,offset=0.):
    # Common character one for these models. Fix one of the two increments at zero.
    x,weight = np.polynomial.legendre.leggauss(nx)
    t = np.arange(nt)*2*pi/nt
    u = np.arange(ng)*2*pi/ng
    tau = t[:,None,None]+u[None,:,None]*np.arange(3)+offset*np.array([1.,-1.,1.])
    w = np.zeros_like(u)
    gains = np.exp(-1j*tau)
    res = []
    for y in (x+1)/2:
        g = np.stack([np.sqrt(y)*gains,np.full_like(gains,np.sqrt(1-y))],axis=-1)
        out = feature(g@H if which else g,key,1.)
        res.append(detected(out,u,w).mean())
    return weight@res/2


def character(k,u,v,offset=0.):
    phase = (k[0]*u+k[1]*v)[:,None]*np.arange(3)
    phase += k[0]*offset*np.array([1.,-1.,1.])
    return detected(np.exp(-1j*phase[...,None]),u,v)


def masks(k):
    k = np.asarray(k)
    d = len(k)
    left = np.array(list(product([0,1],repeat=d)))@k
    right = k.sum()-left
    exposed = ((left!=1)|(right!=0)) & ((right!=1)|(left!=0))
    return exposed.mean()/4


def main():
    comparisons = []
    for key in ["linear","cube","fifth","high","alias"]:
        for d in [2,3,4,5,8,16,32,64]:
            a,b = [trial(key,16,48,d,j) for j in [0,1]]
            comparisons.append(dict(model=key,settings=d,ordinary=a,mixed=b,average=(a+b)/2))
        target = dict(linear=0.,cube=1/12,fifth=1/12,high=221/1980,alias=.0125892428452075/4)[key]
        print(key,(a+b)/2)
        assert abs((a+b)/2-target)<1e-8
    save("threearm-data",comparisons)
    calib = []
    for d in [0.,.01,.03,.1,.2,.4]:
        for key in ["linear","cube","fifth","alias"]:
            x,y = [trial(key,16,48,32,j,d) for j in [0,1]]
            calib.append(dict(model=key,offset=d,average=(x+y)/2,bound=d*d/2,
                              linear_oracle=np.sin(d)**2/4))
    save("threearm-offset",calib)
    rng = np.random.default_rng(seed)
    shots = 262144
    u,v = rng.uniform(0,2*pi,(2,shots))
    checks = []
    for k in [(1,0),(0,0),(1,1),(2,-1),(999,-998),(4097,-4096),(10301,9534)]:
        n = 64
        z = 2*pi*np.arange(n)/n
        p,q = np.meshgrid(z,z)
        fixed = character(k,p.ravel(),q.ravel()).mean()
        for offset in [0.,.037]:
            y = character(k,u,v,offset)
            for m in [1024,8192,65536,shots]:
                mu,se = y[:m].mean(),y[:m].std(ddof=1)/sqrt(m)
                pred = .25 if k!=(1,0) else .5*np.sin(offset)**2
                checks.append(dict(k1=k[0],k2=k[1],offset=offset,seed=seed,n=m,
                                   direct=mu,se=se,prediction=pred,grid64_ideal=fixed))
            assert abs(mu-pred)<4*se+1e-11
    save("threearm-random",checks)
    test = []
    for d in [2,3,4,5,6]:
        count,mn,mx = 0,1.,0.
        for k in product([-2,-1,0,1,2],repeat=d):
            if sum(k)!=1 or min(k)>=0: continue
            x = masks(k)
            count += 1
            mn,mx = min(mn,x),max(mx,x)
        assert mn>=1/16
        test.append(dict(m=d,count=count,smallest=mn,largest=mx))
    save("threearm-masks",test)
    mask_cases = []
    for k in [(1,0,0),(1,1,-1),(2,-1,0),(1,1,1,-1,-1),(5,-3,-1),
              (1,)*8+(-1,)*7]:
        mask_cases.append(dict(k=" ".join(map(str,k)),response=masks(k)))
    save("threearm-held",mask_cases)
    stats = []
    for frac in [0.,.05,.1,.2]:
        bias = frac/12
        for n in range(1,2000):
            k = int(binom.ppf(.99,n,bias))+1
            size,miss = binom.sf(k-1,n,bias),binom.cdf(k-1,n,1/12-bias)
            if max(size,miss)<=.01:
                stats.append(dict(bias=bias,n=n,k=k,size=size,miss=miss))
                break
    save("threearm-sampling",stats)
    print(stats[2])


if __name__=="__main__":
    main()
