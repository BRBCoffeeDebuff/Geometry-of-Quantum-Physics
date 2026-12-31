"""44N. Independent primal and dual checks for isotropic loss of contrast."""
from math import acos,asinh,atanh,ceil,cos,hypot,log,pi,sqrt
from functools import lru_cache
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import ellipe
from bias import kernel,moment,radial

radial=lru_cache(None)(radial)
from common import save


def params(d,g):
    a=(pi/2 if d==2 else 2.)*g
    def norm(b):
        if not b:return g
        if not a:return b
        h=hypot(a,b)
        if d==2:return (2/pi)*h*ellipe((a/h)**2)
        return (h+b*b/a*asinh(a/b))/2
    if g==1:return a,0.,1.
    if g==0:return a,1.,0.
    b=brentq(lambda t:norm(t)-1,0.,1.1,xtol=5e-15)
    return a,b,a/hypot(a,b)


def info(d,g,n=256):
    if g==1:return (log(2*pi)-1 if d==2 else log(4)-.5)/log(2)
    a,b,_=params(d,g)
    z,w=radial(d,n)
    # Signed density form, integrated in opposite pairs.
    f=np.hypot(b,a*z)+a*z
    r=b*b/f
    return (w@(f*np.log(f)+r*np.log(r)))/(2*log(2))


def cost(d,g,n):
    z,w=radial(d,n)
    a,b,r=params(d,g)
    v=a*z
    f=np.hypot(b,v)+v
    rev=b*b/f
    norm=.5*w@(f+rev)
    mixed=.5*w@((1-g+2*v)*np.log(1-g+2*v)+(1-g)*log(1-g))
    h=np.arcsinh(v/b)
    t=z*r
    k=pi*t/np.sqrt(1-t*t) if d==2 else 2*(t/(1-t*t)+np.arctanh(t))
    stat=.5*g*(w@(k*z))
    dual=(stat-log(w@np.cosh(h)))/log(2)
    value=info(d,g,n)
    return dict(d=d,g=g,n=n,a=a,b=b,r=r,stat=stat,norm=norm,primal=value,
             dual=dual,mixed=mixed/log(2),error=abs(value-dual),
             amplification=w@k,expected=2*asinh(a/b))


def recovery(d,g,c):
    # The recorded vector has axial coordinate u with respect to the preparation.
    a,b,_=params(d,g)
    def f(u):return hypot(b,a*u)+a*u
    if d==2:
        # Integrate directly over the accepted half-circle.
        h=acos(c)
        return quad(lambda t:f(cos(t+h)),-pi/2,pi/2,epsabs=1.e-12,epsrel=1.e-12)[0]/(2*pi)
    def integrand(u):
        s=sqrt(max(0.,(1-u*u)*(1-c*c)))
        val=c*u
        if val>=s:prob=1.
        elif val<=-s:prob=0.
        else:prob=acos(-val/s)/pi
        return f(u)*prob/2
    e=sqrt(1-c*c)
    return quad(integrand,-1,1,points=[-e,0.,e],epsabs=1e-12,epsrel=1e-12)[0]


def planar(g,n):
    v=np.sin(pi/(2*n))*np.cos(pi*(np.arange(2*n)+.5)/n)*g/2
    # For even n the discrete grid is offset by half a step.
    pos=lambda b:np.hypot(v,b)+v
    b=brentq(lambda b:pos(b).sum()-1,0.,1./n,xtol=1.e-16)
    f=pos(b)
    return f@np.log2(2*n*f)


def main():
    data,orders,grid,rates,plane,threshold,sim=[],[],[],[],[],[],[]
    rng=np.random.default_rng(4414)
    for d in (2,3):
        threshold.append(dict(d=d,visibility=brentq(lambda v:info(d,v)-1,.1,1.),
                             ideal=info(d,1.)))
        for g in (0.,.1,.3,.5,.7,.8,.9,.95,.99,.999):
            row=cost(d,g,1024)
            assert max(row["error"],abs(row["norm"]-1))<1e-8
            assert row["mixed"]+1e-10>=row["primal"]
            data.append(row)
            for n in (8,16,32,64,128,384):
                grid.append(cost(d,g,n))
            for c in (-1.,-.6,0.,.4,1.):
                val=recovery(d,g,c)
                rates.append(dict(d=d,g=g,x=c,observed=val,target=(1+c*g)/2,
                                  error=abs(val-(1+c*g)/2)))
            if d==2 and g:
                for n in (4,8,16,64,256,1024):
                    val=planar(g,n)
                    plane.append(dict(g=g,n=n,value=val,delta=val-row["primal"]))
            if g in (.5,.95,.99):
                z,w=radial(d,160)
                for k in (4,16,64,256,1024):
                    coef=row["r"]**(2*np.arange(k)+1)
                    stat=(coef*kernel(d,k))@moment(d,k)*g/2
                    from scipy.special import betainc
                    v=betainc(.5,np.arange(k)+1,z[:,None]**2)@(coef/(2*np.arange(k)+1))
                    dual=(stat-log(w@np.cosh(v)))/log(2)
                    orders.append(dict(d=d,g=g,k=k,dual=dual,gap=row["primal"]-dual))
            if g==.95:
                a,b=row["a"],row["b"]
                for n in (2000,20000,200000):
                    proposals=rng.standard_normal((6*n,d))
                    u=proposals/np.linalg.norm(proposals,axis=1)[:,None]
                    accept=rng.random(6*n)*(hypot(a,b)+a)<np.hypot(b,a*u[:,0])+a*u[:,0]
                    u=u[accept][:n]
                    assert len(u)==n
                    hit=u[:,0]*.4+u[:,1]*sqrt(.84)>0.
                    sim.append(dict(d=d,n=n,rate=hit.mean(),se=hit.std(ddof=1)/sqrt(n),
                                    target=.5*(1+.4*g)))
    assert max(r["error"] for r in rates)<1.e-8
    for name,t in [("data",data),("grid",grid),("orders",orders),("planar",plane),
                   ("rates",rates),("threshold",threshold),("sampling",sim)]:
        save("contrastcost-"+name,t)
    # Round the tilt down and precompute an independently bounded score at r=.992.
    r=.992
    a=atanh(r)
    z=.5*(1/sqrt(1-r*r)+sqrt(1-r*r)*a/r)
    # Z is E cosh(asinh(lambda z_coordinate)).
    null=log(2*z)
    score=quad(lambda t:.95*t*(r*t/(1-(r*t)**2)+atanh(r*t)),0,1)[0]
    assert abs(score-.95*(a+(a-r)/r**2)/2)<1.e-10
    # Use safe bounds L1 < 5.52 and L-infinity < 131, variance <= 131*5.52/4.
    gap=.5*(score-null)-.002*5.52
    n=ceil(2*(131*5.52/4+131*gap/3)*log(100)/gap**2)
    save("contrastcost-test",[dict(r=r,mean=score,null=null,threshold=(score+null)/2,
                      margin=gap,n=n)])
    print(threshold,score,null,n)


if __name__=="__main__":
    main()
