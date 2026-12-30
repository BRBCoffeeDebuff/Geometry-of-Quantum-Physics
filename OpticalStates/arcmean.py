"""44C. Rotated arcs and finite angular energy. No qubit law in chain minimization."""
from math import pi,ceil,cos,sin,acos,sqrt,log
import numpy as np
from scipy.optimize import minimize
from scipy.stats import binom
from common import save
from localangle import singular


def q(x):
    return np.sin(x/2)**2


def deform(x,width=pi/12):
    r = np.minimum(x,pi-x)
    extra = np.maximum(0.,np.minimum(r,width-r))
    return x+.75*np.sign(pi/2-x)*extra


def constant(h):
    return ((1+cos(h))/2-(pi-h)*sin(h)/2)/(pi-h)**2


def links(t,h):
    if t<1e-13: return 0
    if abs(t-h)<1e-13: return 1
    return max(2,ceil(t/h-1e-12))


def factor(t,n):
    h = pi/n
    a,b = links(t,h),links(pi-t,h)
    return max(0.,a*h-t,b*h-(pi-t)),sqrt(a*a+b*b)


def optimize(rng):
    rows = []
    for n in [3,4,6,9,12,24]:
        for mode in ["vertex","spread","spike","uneven"]:
            if mode=="vertex":
                u = np.r_[pi,np.zeros(n-1)]
            else:
                u = rng.dirichlet(np.full(n,dict(spread=4.,spike=.14,uneven=1.)[mode]))*pi
            res = minimize(lambda x:q(x).mean(),u,method="SLSQP",bounds=[(0.,pi)]*n,
                    constraints=[dict(type="eq",fun=lambda x:x.sum()-pi)],
                    options=dict(ftol=1e-14,maxiter=1000))
            expected = q(pi/n)
            rows.append(dict(n=n,start=mode,value=res.fun,minimum=expected,solver_ok=int(res.success),
                           residual=abs(res.x.sum()-pi),error=res.fun-expected,
                           maxstep=res.x.max()))
            if mode=="spread":
                assert res.success and abs(res.fun-expected)<1e-8
    save("arcmean-optimization",rows)


def directions(rng,n):
    u,v = rng.normal(size=(2,n,3))
    u /= np.linalg.norm(u,axis=1,keepdims=True)
    v -= u*(u*v).sum(axis=1,keepdims=True)
    v /= np.linalg.norm(v,axis=1,keepdims=True)
    return u,v


def surface(u,law,k):
    xy,z = u[:,0]+1j*u[:,1],u[:,2]
    if law=="warp":
        xy *= np.exp(1j*.2*z*z)
    if law=="singular":
        a = np.angle(xy)/pi
        s = np.floor(a)
        xy = abs(xy)*np.exp(1j*pi*(a+s+singular(a-s,k))/2)
    return np.stack([xy.real,xy.imag,z],axis=1)


def score(u,v,t,law,k=0):
    a,b = surface(u,law,k),surface(u*cos(t)+v*sin(t),law,k)
    if law=="cube":
        # Explicit tensor-product contrast.
        return (1-(a*b).sum(axis=1)**3)/2
    return np.sum((a-b)**2,axis=1)/4


def means(rng):
    u,v = directions(rng,80000)
    rows = []
    t = acos(.4)
    for law in ["identity","warp","cube","singular"]:
        err = score(u,v,t,law,15)-q(t)
        for n in [4,6,9,12,24,48,96,192]:
            h = pi/n
            b,m = factor(t,n)
            val = score(u,v,h,law,15)
            for samples in [1000,10000,len(u)]:
                data = val[:samples]
                avg = data.mean()
                delta = avg-q(h)
                rms = sqrt((err[:samples]**2).mean())
                rows.append(dict(law=law,n=n,samples=samples,avg=avg,ratio=4*avg/h**2,
                    se=data.std(ddof=1)/sqrt(samples),excess=delta,coefficient=constant(h),
                    rms=rms,bound=min(1.,(b+m*sqrt(max(delta,0.)/constant(h)))/2)))
    save("arcmean-data",rows)
    times = []
    for j in [1,2,3,4,5,6,7]:
        h = pi/3**j
        for k in [2,4,7,11,15]:
            r = score(u,v,h,"singular",k)*4/h**2
            times.append(dict(n=3**j,depth=k,ratio=r.mean(),se=r.std(ddof=1)/sqrt(len(u))))
    save("arcmean-staircase",times)
    return u,v


def costs():
    rows = []
    for n in [6,9,12,24,48,96,192,384]:
        for t in [pi/3,acos(.4)]:
            h = pi/n
            b,m = factor(t,n)
            tolerance = max(0.,.02-b)
            eps = constant(h)*(tolerance/m)**2
            rows.append(dict(n=n,target=t,b=b,m=m,miss=q(h),allowed_excess=eps,
                          ideal_hoeffding=ceil(log(100)/(2*eps**2)) if eps else "NA"))
    save("arcmean-precision",rows)
    p0,p1 = q(pi/6),(1-cos(pi/6)**3)/2
    rules = []
    for f in [0.,.05,.1,.2]:
        b = f*(p1-p0)
        for n in range(1,6000):
            k = int(binom.ppf(.99,n,p0+b))+1
            size,miss = binom.sf(k-1,n,p0+b),binom.cdf(k-1,n,p1-b)
            if max(size,miss)<=.01:
                rules.append(dict(p0=p0,p1=p1,bias=b,n=n,k=k,size=size,miss=miss))
                break
    save("arcmean-sampling",rules)
    print(rules[2])


def main():
    rng = np.random.default_rng(4403)
    optimize(rng)
    u,v = means(rng)
    # Fresh independent triples to test all triangle and perimeter constraints.
    w = rng.normal(size=(len(u),2,3))
    w /= np.linalg.norm(w,axis=-1,keepdims=True)
    triple = np.stack([u,w[:,0,:],w[:,1,:]],axis=1)
    angles = np.arccos(np.clip((triple*np.roll(triple,1,axis=1)).sum(axis=-1),-1.,1.))
    f = deform(angles)
    assert (2*f.max(axis=1)-f.sum(axis=1)).max()<1e-10 and f.sum(axis=1).max()<=2*pi+1e-10
    save("arcmean-hidden",[dict(h=h,actual=q(deform(h)),ref=q(h),difference=q(deform(h))-q(h))
          for h in np.linspace(0,pi/4,301)])
    costs()


if __name__=="__main__":
    main()
