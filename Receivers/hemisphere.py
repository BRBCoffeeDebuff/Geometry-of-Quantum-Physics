"""32F. A measured cost of interpreting the hemisphere vector as optical polarization."""
from itertools import product
from math import acos,pi
import numpy as np
from scipy.integrate import quad
from scipy.special import eval_legendre
from scipy.stats import binom
from common import save


def hemisphere(t,c):
    # Latitude t relative to the preparation. Measure the azimuthal arc with positive projection.
    b=np.sqrt(np.maximum((1-c*c)*(1-t*t),0.))
    a=t*c
    return np.arccos(np.clip(-a/np.maximum(1e-16,b),-1.,1.))/pi


def direction(c,phi):
    xy=np.sqrt(np.maximum(0,1-c*c))
    return np.column_stack((xy*np.cos(phi),xy*np.sin(phi),c))


def disk(rng,n):
    radius=np.sqrt(rng.random(n))
    phi=rng.uniform(0,2*pi,n)
    return np.column_stack((radius*np.cos(phi),radius*np.sin(phi),np.sqrt(1-radius**2)))


def upper(a,b):
    return a*b+np.sqrt(np.maximum(0.,(1-a*a)*(1-b*b)))


def cost(a,b):
    return .5-.25*upper(a,b)


def compare():
    grid=[]
    for n in (64,256,1024,4096):
        z=(np.arange(n)+.5)/n
        for c in np.r_[np.linspace(-1,1,21),.137,-.749,.541,.993]:
            p=hemisphere(z,c)
            pred=(1+c)/2
            exact=quad(lambda t:2*t*hemisphere(t,c),0.,1.,points=[np.sqrt(1-c*c)],
                       epsabs=1e-12,epsrel=1e-12)[0]
            assert abs(exact-pred)<1e-9
            err=max(abs(pred-2*z@p/n),abs(p.mean()-(1-acos(c)/pi)))
            assert n<4096 or err<5e-4
            grid.append(dict(mesh=n,cosine=c,born=pred,adapt=exact,cosine_law=2*z@p/n,
                             uniform=p.mean(),error=err))
    save("hemisphere-mesh",grid)
    rows=[]
    corners=np.array(list(product((-1,1),repeat=2)))
    for theta in np.linspace(0.,180.,361):
        c=np.cos(np.deg2rad(theta))
        ux=np.sin(np.deg2rad(theta))
        a=c+ux*corners[:,0]
        b=c+ux*corners.sum(axis=1)/np.sqrt(2)
        prob=lambda v:np.mean((v>1e-10)+.5*(np.abs(v)<=1e-10))
        rows.append(dict(degrees=theta,born=(1+c)/2,uniform=1-theta/180,
                         aligned=float(c>1e-10)+.5*(abs(c)<=1e-10),
                         diagonal=prob(a),diagonal_rotated=prob(b)))
    save("hemisphere-data",rows)
    rows=[]
    for j in range(22):
        eig=quad(lambda x:eval_legendre(j,x),0,1,epsabs=1e-14)[0] if j%2 else 0.
        rhs=(eval_legendre(j-1,0)-eval_legendre(j+1,0))/(2*j+1) if j%2 else 0.
        assert abs(eig-rhs)<1e-9
        rows.append(dict(order=j,numeric=eig,exact=rhs))
    save("hemisphere-spectrum",rows)
    rows=[]
    for a in np.linspace(0,1,301):
        b=2/3
        r=np.array([np.sqrt(1-a*a),0,a])
        v=np.array([np.sqrt(1-b*b),0,b])
        assert abs(cost(a,b)-(.5-.25*r@v))<1e-9
        rows.append(dict(input=a,first=b,lower=cost(a,b),quadratic=.25+(a-b)**2/8,
                         relaxed=cost(a,max(b-.03,min(a,b+.03)))))
    save("hemisphere-curve",rows)


def sampling():
    rng=np.random.default_rng(3206000)
    n=262144
    r=disk(rng,n)
    points=[(1.,0.),(.5,0.),(.5,.712),(.137,1.417),(-.749,.009),(.541,4.),(.993,2.4),
            (-1.,0.),(0.,.1)]
    out=[]
    for t,phi in points:
        u=direction(np.array([t]),np.array([phi]))[0]
        yes=int(np.sum(r@u>=0))
        lo,hi=binom.interval(1-.01/len(points),n,(1+t)/2)
        assert lo<=yes<=hi
        out.append(dict(cosine=t,phi=phi,n=n,measured=yes,expected=(1+t)/2,low=int(lo),high=int(hi)))
    save("hemisphere-disk",out)


def independent(rng,n,name):
    if name=="cosine":
        return disk(rng,n)
    if name=="uniform":
        return direction(rng.uniform(0,1,n),rng.uniform(0,2*pi,n))
    if name=="cube":
        return np.column_stack((rng.choice([-1.,1.],(n,2)),np.ones(n)))/np.sqrt(3)
    return np.tile([0.,0.,1.],(n,1))


def experiment():
    n=16384
    rng=np.random.default_rng(3206001)
    rows,design=[],[]
    cases=(("aligned_born",1.,2/3,1/3),("cosine",2/3,2/3,.25),
           ("uniform",.5,.5,.25),("cube",1/np.sqrt(3),1/np.sqrt(3),.25),
           ("aligned",1.,1.,.25))
    for name,a,b,w in cases:
        meter=independent(rng,n,name)[:,2]
        r=independent(rng,n,name)
        t=rng.uniform(-1,1,n)
        u=direction(t,rng.uniform(0,2*pi,n))
        z=(r*u).sum(axis=1)
        label=np.where((rng.random(n)<(1+t)/2) if name=="aligned_born" else z>0,1.,-1.)
        angular=2*label*t
        transport=(1-label*z)/2
        factor=np.sqrt(np.log(2*3*len(cases)/.01)/(2*n))
        assert abs(meter.mean()-a)<=factor*2
        assert abs(angular.mean()-b)<=factor*4
        assert abs(transport.mean()-w)<=factor
        diff=meter.mean()-angular.mean()
        rows.append(dict(case=name,n_each=n,analog=a,winner=b,cost=w,
                         pre=meter.mean(),moment=angular.mean(),distance=diff,flux=transport.mean(),
                         positive=int(sum(label==1)),negative=int(sum(label==-1)),tol_unit=factor,
                         reject=int(abs(diff)>.08) if name=="aligned_born" else ""))
    size=2*np.exp(-2*n*.06**2/20)
    miss=np.exp(-2*n*(1/3-.08-.02)**2/20)
    assert size<.01 and miss<.05
    design.append(dict(seed=3206001,n=n,size=size,miss=miss,
                       lower_difference=rows[0]["distance"]-.02-np.sqrt(10*np.log(100)/n)))
    save("hemisphere-test",rows)
    save("hemisphere-design",design)


if __name__=="__main__":
    compare()
    sampling()
    experiment()
