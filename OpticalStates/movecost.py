"""A transport budget on recordings passed through independent Gaussian noise."""
from fractions import Fraction as F
from math import factorial
import numpy as np
from scipy.special import ndtr,rel_entr
from scipy.stats import beta,norm
from scipy.integrate import quad
from scipy.optimize import brentq,minimize_scalar
from common import save

rng=np.random.default_rng(55704)
rows=[]


def put(case,k,r,t,x,y,v,z="",w="",s="",m=""):
    rows.append(dict(case=case,weight=k,distance=r,t=t,blank=x,pulse=y,value=v,
                     reference=z,extra=w,se=s,trials=m))


def pdf(z):
    return np.exp(-z*z/2)/np.sqrt(2*np.pi)


def hinge(k,r):
    u=r/2-np.log(k)/r
    return ndtr(u)-k*ndtr(u-r)


def best(k):
    b=np.log(k)
    r=brentq(lambda d:d*pdf(d/2-b/d)-2*hinge(k,d),
             np.sqrt(2*(np.sqrt(1+b*b)-1)),12)
    s=hinge(k,r)/r**2
    opt=minimize_scalar(lambda v:-hinge(k,v)/v**2,bounds=(1e-4,16),method="bounded")
    assert abs(opt.fun+s)<1e-7
    return s,r


def certify():
    # Exact arithmetic at k=5. Bound log(5) by the atanh series.
    z=F(2,3)
    L=2*sum(z**(2*j+1)/(2*j+1) for j in range(60))
    assert F("1.6094379124341003")<L<L+2*z**121/(121*(1-z*z))<F("1.6094379124341004")
    lo,hi=F("1.6094379124341003"),F("1.6094379124341004")
    p,q=F("0.39894228040143267"),F("0.39894228040143269")
    assert 2*F("3.14159265358979324")*p*p<1<2*F("3.14159265358979323")*q*q

    def pair(v):
        assert 0<=v<=2
        t=[(-v*v/2)**j/factorial(j) for j in range(32)]
        I=[a/(2*j+1) for j,a in enumerate(t)]
        return F(1,2)+p*v*sum(I),F(1,2)+q*v*sum(I[:-1]),p*sum(t),q*sum(t[:-1])

    a,b=F("1.96845"),F("1.96846")
    for r in (a,b):
        u,v=r/2-hi/r,r/2-lo/r
        A=pair(u)[0]-5*(1-pair(r-v)[0])
        B=pair(v)[1]-5*(1-pair(r-u)[1])
        if r==a:
            assert r*pair(v)[2]-2*B>0 and A/a**2>F(".09993")
        else:
            assert r*pair(u)[3]-2*A<0 and B/a**2<F(".1")


def sharpness(k,c,u):
    # Normalized to unit smoothing variance. The separated atom tends to -infinity.
    s,r=best(k)
    a=min(1.,u/r**2)
    h=max(r,np.sqrt(u))
    threshold=h/2+np.log(k)/h
    for L in [0.,1.,3.,8.]:
        x=a*ndtr(-threshold)+(1-a)*ndtr(-threshold-L)
        y=a*ndtr(h-threshold)+(1-a)*ndtr(-threshold-L)
        lim=a*hinge(k,h)
        assert y-k*x<=lim+1e-10
        put("atoms",k,h,c,x,y,y-k*x,lim,L,a,u)
        if L==8.:
            assert abs(y-k*x-lim)<1e-7
            for d in [1,12]:
                for n in [12000,120000]:
                    unit=np.ones(d)/np.sqrt(d)
                    def test(off):
                        hit=rng.random(n)<a
                        center=np.where(hit,off,-L)
                        signal=(center/np.sqrt(c/(1-c)))[:,None]*unit
                        obs=np.sqrt(c)*signal+np.sqrt(1-c)*rng.normal(size=(n,d))
                        return (obs@unit>np.sqrt(1-c)*threshold).mean()
                    r0,r1=test(0.),test(h)
                    se=np.sqrt((y*(1-y)+k*k*x*(1-x))/n)
                    assert abs((r1-k*r0)-(y-k*x))<6*se+5/n
                    put("sample",k,h,c,r0,r1,r1-k*r0,lim,d,se,n)


def main():
    certify()
    for k in [1.2,2.,3.,5.,10.,25.]:
        s,r=best(k)
        t=r/2+np.log(k)/r
        v=quad(lambda x:pdf(x-r)-k*pdf(x),t,np.inf,epsabs=1e-12)[0]
        assert abs(v-hinge(k,r))<1e-7
        put("slope",k,r,"",ndtr(-t),ndtr(r-t),s,v/r**2)
        for d in np.linspace(.01,5,201):
            put("profile",k,d,"","","",hinge(k,d),min(1.,s*d**2),
                s*d*d if d<=r else hinge(k,d))
    for u in [.25,8/7,5.]:
        sharpness(5.,.125,u)
    t=.125
    x=.01
    y=1-.99*np.exp(-.2)
    u=8*t/(1-t)
    for k in np.linspace(1.1,12,110):
        s,r=best(k)
        put("estimate",k,r,t,x,y,k*x+s*u,u,s)
    def level(k):
        _,r=best(k)
        h=max(r,np.sqrt(u))
        return (u/h**2)*ndtr(-h/2-np.log(k)/h)
    k0=brentq(lambda k:level(k)-x,1.1,25.)
    slope,r=best(k0)
    assert r*r>u
    h=r/2+np.log(k0)/r
    mix=u/r**2
    power=mix*ndtr(r-h)
    assert abs(power-(k0*x+slope*u))<1e-8
    put("exact",k0,r,t,x,y,power,k0*x+slope*u,mix)
    H=rel_entr(y,x)+rel_entr(1-y,1-x)
    put("comparison",5.,0.,t,x,y,5*x+.1*u,10*(y-5*x)*(1-t)/t,H,u/2)
    m=200000
    x=beta.ppf(.998,2001,198000)+.0002
    y=beta.ppf(.002,37891,m-37891+1)-.002
    t=.126
    z=5*x+.1*8.5*t/(1-t)
    assert z<y
    put("design",5.,0.,t,x,y,z,10*(y-5*x)*(1-t)/t,8.5,"",m)
    save("movecost-data",rows)
    print(len(rows),rows[-2:])


if __name__=="__main__":
    main()
