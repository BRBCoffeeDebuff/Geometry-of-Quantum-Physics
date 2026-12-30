"""44O. Finite spherical grids from common rounding. Includes rational endpoint checks."""
from fractions import Fraction as F
from math import atanh,cos,exp,log,pi,sin,sqrt
import numpy as np
from scipy.integrate import quad
from common import save


def check():
    # exp bounds by positive terms and a geometric tail, 0 <= x <= 8.
    def series(x):
        t=s=F(1)
        for i in range(1,61):
            t*=x/i
            s+=t
        return s,s+2*t*x/61
    assert series(F(6932,10000))[0]>2
    for n,r,tl,tu,lo,hi,zmax,smin in [
            (32,".999","3.8002","3.8003",".04471",".04472","2.4222","3.2965"),
            (8,".98","2.2975","2.2976",".19899",".19900","1.0103","1.774")]:
        r,tl,tu,lo,hi,zmax,smin=map(F,(r,tl,tu,lo,hi,zmax,smin))
        assert lo**2<1-r*r<hi**2
        assert series(2*tl)[1]<(1+r)/(1-r)<series(2*tu)[0]
        assert (1/lo+hi*tu/r)/2<series(zmax)[0]
        assert (1-F(50,24*n*n))*(tl+(tl-r)/r**2)/2>smin
        if n==32:assert smin-zmax>F("1.261")*F(".6932")
        else:assert zmax+F(".6932")<F("1.704")


def values(r):
    t,h=atanh(r),sqrt(1-r*r)
    return .5*(t+(t-r)/r**2),log(.5*(1/h+h*t/r))


def align(n,area=False):
    h=pi/(2*n)
    edges=np.arccos(np.linspace(1,-1,n+1)) if area else np.linspace(0,pi,n+1)
    centers=np.arccos(1-2*(np.arange(n)+.5)/n) if area else (edges[1:]+edges[:-1])/2
    sinc=sin(h)/h
    direct=0.
    formula=0.
    for a,b,t in zip(edges,edges[1:],centers):
        direct+=quad(lambda x:(cos(t)*cos(x)+sin(t)*sin(x)*sinc)*sin(x)/2,
                      a,b,epsabs=1e-12)[0]
        formula+=cos(t)*(sin(b)**2-sin(a)**2)/4
        formula+=sin(t)*sinc*((b-a)/4-(sin(2*b)-sin(2*a))/8)
    assert abs(direct-formula)<1e-8
    return direct,abs(direct-formula)


def draw(rng,n,size):
    z=rng.uniform(-1,1,size)
    p=rng.uniform(0,2*pi,size)
    t=np.arccos(z)
    def coords(a,b):
        return np.stack([np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)],axis=1)
    h=pi/n
    return coords(t,p),coords(h*(np.floor(t/h)+.5),h*(np.floor(p/h)+.5))


def trials(rng,n,r):
    rows=[]
    for count in [10000,100000,500000]:
        x,a=draw(rng,n,count)
        y,b=draw(rng,n,count)
        t=r*(x*y).sum(axis=1)
        k=2*(t/(1-t*t)+np.arctanh(t))
        label=(a*b).sum(axis=1)
        u=rng.random(count)
        for mode in ["same","reflect"]:
            s=label if mode=="same" else -label
            scored=k*((u<(1+s)/2).astype(float)-.5)
            mean=k*s/2
            rows.append(dict(n=n,r=r,trials=count,mode=mode,mean=mean.mean(),
                             mean_se=mean.std(ddof=1)/sqrt(count),sample=scored.mean(),
                             sample_se=scored.std(ddof=1)/sqrt(count)))
    return rows


def main():
    check()
    rows=[]
    settings=[]
    for n in (4,8,16,32,64):
        a,error=align(n)
        equal,err=align(n,True)
        gamma=1-5*pi*pi/(24*n*n)
        assert a*a>=gamma
        h=pi/(2*n)
        # Simpler but looser bound from a worst-case path of length sqrt(2)h.
        inner=cos(sqrt(2)*h)**2
        def bound(g,r):
            s,z=values(r)
            return (s*g-z)/log(2)
        for r in (.9,.98,.998,.999,.9999):
            rows.append(dict(n=n,count=2*n*n,r=r,a=a,area=equal,gamma=gamma,error=max(error,err),
                           worst=bound(inner,r),simple=bound(gamma,r),
                           integrated=bound(a*a,r),area_bits=bound(equal**2,r)))
        if n in [8,32]:
            for i in range(n):
                u=(2*i+1)*h
                prob=(cos(2*i*h)-cos(2*(i+1)*h))/(4*n)
                for j in range(2*n):
                    v=(2*j+1)*h
                    settings.append(dict(n=n,row=i,column=j,x=sin(u)*cos(v),
                                         y=sin(u)*sin(v),z=cos(u),prior=prob))
    save("fewaxes-data",rows)
    save("fewaxes-settings",settings)
    rng=np.random.default_rng(4415)
    save("fewaxes-sampling",trials(rng,8,.98)+trials(rng,32,.999))
    n=1_000_000
    g=.035-.002*4.6
    save("fewaxes-test",[dict(n=n,threshold=1.739,margin=g,
                       error=exp(-n*g*g/(2*(55*4.6/4+55*g/3))))])


if __name__=="__main__":
    main()
