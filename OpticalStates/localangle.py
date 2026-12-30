"""44B. Matched mismatch, chain distance constraints and counterexamples."""
from math import pi,cos,sin,asin,acos,sqrt
import numpy as np
from scipy.optimize import linprog
from scipy.stats import binom
from common import save
from threepoints import K as old


def contrast(x,name):
    if name=="perturbed":
        return x+.4*x*(1-x*x)**2
    return old(x,name)


def chain(target,n,L,slack):
    # Variables are distances from the first vertex. Adjacent absolute
    # differences cannot exceed the measured local cap.
    grid = np.r_[np.linspace(0,target,n+1),np.linspace(target,pi,n+1)[1:]]
    step = 2*np.arcsin(L*np.diff(grid)/2)
    A = np.diff(np.eye(len(grid)),axis=0)
    obj = np.eye(len(grid))[n]
    bounds = [(0.,0.)]+[(0.,pi)]*(len(grid)-2)+[(pi-slack,pi)]
    ans = []
    for sign in [1,-1]:
        res = linprog(sign*obj,A_ub=np.vstack([A,-A]),b_ub=np.tile(step,2),
                      bounds=bounds,method="highs")
        assert res.success
        ans.append(res.x[n])
    expect = [max(0.,pi-slack-2*n*asin(L*(pi-target)/(2*n))),
              min(pi,2*n*asin(L*target/(2*n)))]
    err = np.max(abs(np.array(ans)-expect))
    assert err<1e-9
    return dict(theta=target,n=n,L=L,slack=slack,lower=ans[0],upper=ans[1],
                pmin=cos(ans[1]/2)**2,pmax=cos(ans[0]/2)**2,err=err)


def singular(s,depth):
    # Polygonal Cantor staircase on [0,1].
    x,y = np.asarray(s),0.
    for j in range(depth):
        y = y+np.where(x>=2/3,1.,0.)*2.**(-1-j)
        x = np.where(x>=2/3,3*x-2,np.minimum(3*x,1.))
    return y+x*2.**-depth


def stress(laws):
    rng = np.random.default_rng(4402)
    rows = []
    a = rng.normal(size=(30000,3,3))
    a /= np.linalg.norm(a,axis=-1,keepdims=True)
    dots = np.clip(a@a.swapaxes(1,2),-1.,1.)
    for law in laws+["warp"]:
        if law=="warp":
            e = (a[:,:,0]+1j*a[:,:,1])*np.exp(1j*pi*a[:,:,2]**2)
            v = np.stack([e.real,e.imag,a[:,:,2]],axis=-1)
            G = v@v.swapaxes(1,2)
        else:
            G = contrast(dots,law)
        lam = np.linalg.eigvalsh(G)[:,0]
        d = np.arccos(np.clip(G,-1.,1.))
        defect = d[:,0,2]-d[:,0,1]-d[:,1,2]
        for n in [300,3000,len(a)]:
            f = (lam[:n]<-1e-9).mean()
            rows.append(dict(law=law,n=n,min_eig=min(lam[:n]),negative=f,
                       se=sqrt(f*(1-f)/n),largest_defect=max(defect[:n])))
        if law!="perturbed":
            assert lam.min()>-1e-9
        else:
            assert max(defect)>.01
    save("localangle-triples",rows)


def main():
    laws = ["linear","cube","plateau","perturbed"]
    data = []
    for h in np.linspace(0,pi,361):
        data.append(dict(h=h,**{law:(1+contrast(cos(h),law))/2 for law in laws}))
    save("localangle-data",data)
    check = []
    for law in laws:
        for h in [pi/12,pi/4,acos(.4)]+[2.**-j for j in range(1,14)]:
            p = (1+contrast(cos(h),law))/2
            d = 2*asin(sqrt(max(0.,1-p)))
            check.append(dict(law=law,h=h,match=p,angle=d,ratio=4*(1-p)/h**2))
    assert max(abs(q["match"]-cos(q["h"]/2)**2) for q in check if q["law"]=="linear")<1e-12
    save("localangle-local",check)
    rows = [chain(h,n,L,eps) for h in [pi/3,acos(.4),pi/2]
            for L,eps in [(1.,0.),(1.01,0.),(1.,.02)]
            for n in [2,4,8,16,32,64,128]]
    save("localangle-chain",rows)
    print(rows[27])
    singularity = []
    for k in range(1,14):
        width = (2/3)**k
        h = 3.**(-k)
        slope = .5+.5*singular(h,k)/h
        assert abs(slope-(.5+.5*1.5**k))<1e-9
        z = .5/3+.5*singular(1/3,k)
        singularity.append(dict(depth=k,fast_fraction=width,max_speed=slope,mean=(1-width)*.5+width*slope,
                              match=cos(pi*z/2)**2))
    save("localangle-singular",singularity)
    stress(laws)
    p0,p1 = sin(pi/24)**2,sin(pi/12)**2
    samples = []
    for frac in [0.,.05,.1,.2]:
        b = frac*(p1-p0)
        for n in range(1,10000):
            k = int(binom.ppf(.99,n,p0+b))+1
            size,miss = binom.sf(k-1,n,p0+b),binom.cdf(k-1,n,p1-b)
            if max(size,miss)<=.01:
                samples.append(dict(p0=p0,p1=p1,bias=b,n=n,k=k,size=size,miss=miss))
                break
    print(samples[2])
    save("localangle-sampling",samples)


if __name__=="__main__":
    main()
