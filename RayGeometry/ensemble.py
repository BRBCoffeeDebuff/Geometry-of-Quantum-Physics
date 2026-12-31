"""How an exact outer-sphere calibration differs from a finite random scan."""
from math import exp,log,log1p,ceil,sqrt,sin
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from common import save

dims=(2,4,8,16,32,64)


def cap():
    rows=[]
    for m in dims:
        prob=.5**(m-1)
        gap=.5**m/m
        integral=quad(lambda t:(t-.5)*(m-1)*(1-t)**(m-2),.5,1.,
                      epsabs=1e-29,epsrel=1e-12)[0]
        assert abs(integral/gap-1)<1e-10
        # Bound for an arbitrary covariant source under the stated assumptions.
        # Integrate the cone of possible losses near a worst direction.
        def lower(d):
            return d*quad(lambda t:sin(.5*d*t)**(2*m-2),0,1.,
                          epsabs=1.e-285,epsrel=1e-10)[0]
        maxgap=1. if gap>=lower(1.) else brentq(lambda d:lower(d)-gap,0.,1.)
        rows.append(dict(m=m,target=.5,affected=prob,mean=gap,integral=integral,
                       cap_lower=lower(.5),bound_at_mean=maxgap,
                       miss_million=exp(1.e6*log1p(-prob)),
                       visits99=log(.01)/log1p(-prob),
                       suff_mean=1.25/(.01*(gap/2)**2)))
    save("ensemble-data",rows)


def simulation():
    rng=np.random.default_rng(3402001)
    out=[]
    controls=[]
    for m in dims:
        values=[]
        for b in range(64):
            z=rng.normal(size=(4096,m))+1j*rng.normal(size=(4096,m))
            z/=np.linalg.norm(z,axis=1)[:,None]
            projected=z.copy()
            projected[:,0]/=np.maximum(1,sqrt(2)*abs(z[:,0]))
            # Evaluate the energy difference only on the active coordinates.
            deficit=abs(z[:,0])**2-abs(projected[:,0])**2
            values.append(deficit)
            if b==0:
                f=lambda v:np.linalg.norm(v-np.roll(v,1,axis=0),axis=1)
                change=f(projected)/f(z)
                broken=1.2*f(z)/f(z)
                phase=np.exp(-.3j)
                after=phase*z
                after[:,0]/=np.maximum(1,sqrt(2)*abs(after[:,0]))
                err=np.max(abs(after-phase*projected))
                assert change.max()<1+1e-12 and err<1e-12
                controls.append(dict(m=m,bound=change.max(),expanding=broken.min(),clock=err,
                                         broken_ray_speed=1.2))
            if b+1 in (1,4,16,64):
                g=np.concatenate(values)
                target=.5**m/m
                # E[(t-.5)_+^2] by integrating the beta survival function twice.
                second=2*.5**(m+1)/(m*(m+1))
                out.append(dict(m=m,n=g.size,affected=np.count_nonzero(g>0),
                         mean=g.mean(),true=target,se=sqrt((second-target**2)/g.size),
                         empirical_se=g.std(ddof=1)/sqrt(g.size)))
    save("ensemble-mc",out)
    save("ensemble-control",controls)


def depth():
    rows=[]
    for w in (1.,.1,.01,.001,.0001):
        for high in (0.,.0001,.01,.1):
            # Target second component has the small frequency.
            y=np.array([high,.5])
            t=brentq(lambda t:np.linalg.norm(y*np.exp(np.array([t,w*t])
                         *np.array([float(high>0),1.]))) -1.,0.,min(log(2/high),1/w) if high else 1/w)
            x=np.array([high*exp(t) if high else 0.,.5*exp(w*t)])
            assert abs(np.linalg.norm(x)-1)<1e-9
            rows.append(dict(w=w,fast=high,depth=t,root_fast=x[0],root_slow=x[1],
                             radius=np.linalg.norm(x)))
    save("ensemble-depth",rows)


def test():
    p=exp(-1)
    q=exp(-.5)
    tol=(q-p)/2-.005
    size=ceil(log(100)/(2*tol**2))
    save("ensemble-test",[dict(ordinary=p,clipped=q,bias=.005,tol=tol,cut=(q+p)/2,n=size,
                 risk=exp(-2*size*tol**2))])


if __name__=="__main__":
    cap()
    simulation()
    depth()
    test()
