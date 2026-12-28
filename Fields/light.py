"""Equal-time brackets and fluctuations of the transverse zero mode on R x T^2."""
from functools import lru_cache
from math import ceil
import numpy as np
from numpy.polynomial import Polynomial
from scipy.special import beta, dawsn, ndtri, spherical_jn
from regions import grid, save

TESTS=("ordinary","unequal","derivative","damped")
DS=(0.,.75,2.05,2.25,3.,5.)
N=1/np.sqrt(beta(.5,9))
F=N*Polynomial([1,0,-1])**4
TOL=1e-9


@lru_cache(None)
def spectrum(periods,order):
    u,w=grid(order)
    k=np.pi*(np.arange(periods)[:,None]+u).ravel()
    ft=768*N*spherical_jn(4,k)/k**4
    weight=ft**2*np.tile(w,periods)
    return k,weight


def power(u,test):
    if test=="ordinary":
        return np.ones_like(u)
    if test=="unequal":
        return 1+.5*np.sign(u)
    if test=="derivative":
        return (1+.15*u)**2+(.15*u)**2
    if test=="damped":
        return np.exp(-.25*u**2)
    raise ValueError(test)


def wave(d,test,periods=128,order=28):
    k,w=spectrum(periods,order)
    avg=(power(k,test)+power(-k,test))/2
    diff=(power(k,test)-power(-k,test))/2
    c=w*k*np.cos(k*d)
    sn=w*k*np.sin(k*d)
    return np.array([c@diff,-sn@avg,.5*(c@avg),.5*((w*k)@avg)])


def half_lap(x,p):
    """Hilbert transform of p' on the support, plain kernel outside."""
    out=np.empty_like(x)
    on=abs(x)<1
    t=x[on]
    dp=p.deriv()
    val=dp(t)*(np.log1p(t)-np.log1p(-t))
    for j,c in enumerate(dp.coef):
        for i in range(0,j,2):
            val-=2*c*t**(j-i-1)/(i+1)
    out[on]=val/np.pi
    q=x[~on]
    if q.size:
        # Integrate p'(y)/(q-y) exactly as a polynomial plus a logarithm
        # near the endpoints. Away from them direct quadrature is stable.
        close=abs(q)<1.1
        u=q[close]
        val=dp(u)*np.log(abs((u+1)/(u-1)))
        for j,c in enumerate(dp.coef):
            for i in range(0,j,2):
                val-=2*c*u**(j-i-1)/(i+1)
        r=np.empty_like(q)
        r[close]=val/np.pi
        z,w=grid(96)
        y=2*z-1
        r[~close]=-(1/(q[~close,None]-y)**2)@(2*w*p(y))/np.pi
        out[~on]=r
    return out


@lru_cache(None)
def spatial(d,order=112):
    u,w=grid(order)
    nodes=sorted(set([-1.,1.]+[t for t in (d-1,d+1) if -1<t<1]))
    x=np.concatenate([a+(b-a)*u for a,b in zip(nodes,nodes[1:])])
    dx=np.concatenate([(b-a)*w for a,b in zip(nodes,nodes[1:])])
    p=F.deriv()
    v=x-d
    overlap=abs(v)<1.
    h1=-np.sum(dx*F(x)*p(v)*overlap)
    h2=np.sum(dx*p(x)*p(v)*overlap)
    h3=-np.sum(dx*p(x)*p.deriv()(v)*overlap)
    half=np.sum(dx*F(x)*half_lap(v,F))
    third=np.sum(dx*p(x)*half_lap(v,p))
    delta=v[:,None]-(2*u-1)
    mass=(dx*F(x))[:,None]*(2*w*F(2*u-1))
    skew=np.sum(mass*(2*delta)*np.exp(-delta**2))/np.sqrt(np.pi)
    # Fourier transform of |k| exp(-k^2/4), from the derivative of Dawson's integral.
    damped=np.sum(mass*(1-2*delta*dawsn(delta)))/np.pi
    return {"ordinary":(0.,h1,half/2),"unequal":(.5*half,h1,half/2),
            "derivative":(.30*h2,h1+.045*h3,(half+.045*third)/2),
            "damped":(0.,skew,damped)}


def reference(d,test,order=112):
    return np.array([*spatial(d,order)[test],spatial(0.,order)[test][2]])


def run():
    values,refine=[],[]
    for test in TESTS:
        for d in DS:
            ref=reference(d,test)
            for n in (16,32,64,112):
                err=max(abs(reference(d,test,n)-ref))
                refine.append(dict(model=test,d=d,method="space",cutoff_pi="",order=n,error=err))
                if n==64:
                    assert err<TOL,(d,test,n,err)
            for stop,n in [(1,28),(2,28),(8,28),(32,28),(128,6),(128,12),(128,28)]:
                ev=wave(d,test,stop,n)
                err=max(abs(ev-ref))
                refine.append(dict(model=test,d=d,method="wave",cutoff_pi=stop,order=n,error=err))
            assert err<TOL,(test,d,ev,ref,ev-ref)
            if test=="unequal":
                assert abs(ev[0]-ev[2])<TOL
            if d>2 and test in ("ordinary","derivative"):
                assert max(abs(ev[:2]))<TOL
            values.append(dict(model=test,d=d,Kxx=ev[0],Kxy=ev[1],electric_cov=ev[2],
                               variance=ev[3],contrast=-2*ev[0]/ev[3],
                               max_error=err,coarse_Kxy=wave(d,test,1)[1]))
    save("light-slabs",values)
    save("light-checks",refine)
    print("largest final spatial vs wave error",max(x["max_error"] for x in values))
    D=next(r["contrast"] for r in values if r["d"]==2.25 and r["model"]=="unequal")
    assert D>.008
    z=ndtri(1-.05/4)
    n=ceil(2*(1.1*z/(D/2-.004))**2)
    print("contrast",D,"per setting",n,"half width",z*1.1*np.sqrt(2/n)+.004)
    profiles=[]
    for d in np.linspace(0,5,201):
        for name in TESTS:
            x,y,c,v=wave(d,name)
            profiles.append(dict(d=d,model=name,Kxx=x,Kxy=y,electric_cov=c,variance=v))
    save("light-profile",profiles)


if __name__=="__main__":
    run()
