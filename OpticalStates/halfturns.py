"""44D. Two midpoint comparisons and a spherical binary score."""
from math import acos,asin,cos,pi,sin,sqrt
import numpy as np
from scipy.optimize import minimize
from scipy.special import roots_legendre
from scipy.stats import binom
from common import save
from arcmean import deform,directions
from threepoints import K
from seventyrate import bump


laws = ("linear","cube","warp","plateau","tent","bump","obtuse")


def raw(n,t,law):
    def warp(v):
        z = v[:,2]
        xy = (v[:,0]+1j*v[:,1])*np.exp(1j*1.2*z*z)
        return np.stack([xy.real,xy.imag,z],axis=1)
    if law=="warp":
        n,t = warp(n),warp(t)
    x = np.clip((n*t).sum(axis=1),-1.,1.)
    return direct(x,law)


def direct(x,law):
    if law=="tent": return np.cos(deform(np.arccos(x)))
    if law=="bump": return bump(x)
    if law=="obtuse": return x-.15*np.maximum(0.,1-abs(x+.4)/.12)
    if law=="warp": return x
    return K(x,law)


def midpoints(n,t,law):
    def unit(x):
        return x/np.linalg.norm(x,axis=1,keepdims=True)
    m,r = unit(n+t),unit(t-n)
    a = (raw(n,m,law)+raw(m,t,law))/2
    b = (raw(t,r,law)+raw(r,-n,law))/2
    return a,b


def predictions(rng):
    n,v = directions(rng,60000)
    rows = []
    for x in [.4,.2,-.6]:
        t = x*n+sqrt(1-x*x)*v
        w,u = sqrt((1+x)/2),sqrt((1-x)/2)
        for law in laws:
            a,b = midpoints(n,t,law)
            low,high = np.maximum(0.,a.mean())**2,1-np.maximum(0.,b.mean())**2
            p = (1+raw(n,t,law))/2
            residual = max(np.max(np.maximum(0,a)**2-p),np.max(p-1+np.maximum(0,b)**2))
            rows.append(dict(x=x,law=law,A=a.mean(),B=b.mean(),low=low,high=high,target=p.mean(),
                    target_se=p.std(ddof=1)/sqrt(len(n)),worst_violation=residual,
                    score=w*a.mean()+u*b.mean(),mse=np.mean((p-w*w)**2)))
            if law not in ("bump","obtuse"):
                assert residual<1e-9 and rows[-1]["score"]<=1+1e-9
            if law=="linear":
                assert abs(high-low)+abs(low-w*w)<1e-10
    save("halfturns-data",rows)


def optimization():
    rows = []
    for p in [.7,.6,.2,.95,.05]:
        w,u = sqrt(p),sqrt(1-p)
        for d in [0.,.1,pi/4,2*acos(w),2.5,pi]:
            for slack in [0.,.02]:
                other = max(0.,pi-d-slack)
                for gap in [d,other]:
                    def fun(x): return -.5*np.cos(x).sum()
                    sol = minimize(fun,[gap*.4,gap*.6],method="SLSQP",
                             constraints=[dict(type="ineq",fun=lambda z:z.sum()-gap)],
                             bounds=[(0,pi)]*2,options=dict(ftol=1e-13))
                    assert sol.success
                    ref = cos(gap/2)
                    err = abs(sol.fun+ref)
                    assert err<1e-8
                    rows.append(dict(target=p,d=d,slack=slack,gap=gap,a=sol.x[0],b=sol.x[1],
                                     best=-sol.fun,expected=ref,error=err))
    save("halfturns-opt",rows)


def score(rng):
    # Independent, direct trials. The simulator has no knowledge of the derived minimum.
    rows = []
    for rep in [1000,10000,100000,500000]:
        n,v = directions(rng,rep)
        x = rng.random(rep)**(1/3)
        t = x[:,None]*n+np.sqrt(1-x*x)[:,None]*v
        for law in laws:
            q = (1-raw(n,t,law))/2
            read = rng.random(rep)<q
            rows.append(dict(law=law,n=rep,mean=q.mean(),sample=read.mean(),
                    se=read.std(ddof=1)/sqrt(rep),excess=q.mean()-.125))
    save("halfturns-sample",rows)
    data = []
    for m in [12,48,192,768,3072]:
        z,w = roots_legendre(m)
        x = (1+z)/2
        for law in laws:
            if law=="warp": continue
            q = 3*w@(x*x*(1-direct(x,law)))/4
            mse = w@(direct(z,law)-z)**2/8
            data.append(dict(law=law,m=m,q=q,S=4*(1-2*q)/3,mse=mse,
                         bound=1-(4*(1-2*q)/3)**2))
    save("halfturns-quadrature",data)
    # Original orientation average, independent of the one-angle sampling density.
    n,_ = directions(rng,200000)
    t,_ = directions(rng,200000)
    x = np.clip((n*t).sum(axis=1),-1.,1.)
    joint = []
    for law in laws:
        a,b = midpoints(n,t,law)
        y = (raw(n,t,law)+1)/2
        f = np.sqrt((1+x)/2)*a+np.sqrt((1-x)/2)*b
        joint.append(dict(law=law,score=f.mean(),se=f.std(ddof=1)/sqrt(len(f)),
                    mse=np.mean((y-(1+x)/2)**2),bound=1-f.mean()**2))
    save("halfturns-joint",joint)


def design():
    rows = []
    for p in [.7,.3]:
        r = (1+sqrt(p))/2
        threshold = (1+sqrt(p-.008))/2
        for b in [0.,.0002,.0005,.001]:
            if threshold+b>=r-b:
                rows.append(dict(p=p,rate=r,threshold=threshold,bias=b,n="NA",k="NA",size="NA",miss="NA"))
                continue
            for n in range(1000,100_000_001,1000):
                k = int(binom.ppf(.999,n,threshold+b))+1
                size = binom.sf(k-1,n,threshold+b)
                miss = binom.cdf(k-1,n,r-b)
                if size<=.001 and miss<=.005:
                    rows.append(dict(p=p,rate=r,threshold=threshold,bias=b,n=n,k=k,size=size,miss=miss))
                    break
    assert len(rows)==8
    save("halfturns-sampling",rows)
    print(rows[1],rows[5])


def main():
    rng = np.random.default_rng(4404)
    predictions(rng)
    optimization()
    score(rng)
    design()
    eps = []
    for e in [0.,1e-8,1e-6,1e-5,1e-4,.001,.01]:
        a = 2*asin(sqrt(e))
        B = sqrt(.3)
        eps.append(dict(opposite=e,angle=a,upper=cos(max(0.,asin(B)-a/2))**2,
                     loose=min(1.,1-max(0.,B-a/2)**2)))
    save("halfturns-opposite",eps)


if __name__=="__main__":
    main()
