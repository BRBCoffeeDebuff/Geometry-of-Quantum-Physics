"""40L. Dilation, a zero sector, and a four-use comparison at fixed gap."""
from math import log,sqrt,pi,exp
import numpy as np
from scipy.special import roots_legendre
from scipy.stats import binom
from common import save
from tower import score,shift

u=log(1.1)
c=.7
top=3.
vac=.4
goal=score(shift(.5,32),2)


def combined(S,r0,r1,r2):
    eta=min(1,2/(S*(1-c)))
    return min(1,(sqrt(r0*r2*r1)+eta*(sqrt(r1)+sqrt(r1+eta**2)))**2)


def finite(S,d0,d1):
    def r(d,x):
        return min(1,d*(1+2*pi/(S*.1*x)))
    return combined(S,r(d0,c),r(d1,c),r(d1,2*c))


def speed(S,v0,v1):
    def r(v,x):
        return min(1,2*pi*v/(S*x))
    return combined(S,r(v0,c),r(v1,c),r(v1,2*c))


def nodes(lower,upper,m):
    q,p=roots_legendre(m)
    return lower+(upper-lower)*(q+1)/2,p*(upper-lower)/2


def samples(a,m,refine_low=1):
    # y = a log(top/frequency). High part linear in frequency.
    # Low frequencies are resolved in y instead to handle an unbounded density.
    cut=.16
    E,p=nodes(cut,top,m)
    y=a*np.log(top/E)
    w=a*p/E
    y0=a*log(top/cut)
    for left,right,k in [(y0,y0+3,96),(y0+3,y0+10,48),(y0+10,70,56)]:
        t,r=nodes(left,right,k*refine_low)
        y=np.r_[y,t]
        E=np.r_[E,top*np.exp(-t/a)]
        w=np.r_[w,r]
    f=np.sqrt(w/2)*y*np.exp(-y/2)
    g=f*(y-3)/sqrt(3)
    f=np.r_[sqrt(vac),sqrt(1-vac)*f]
    g=np.r_[0.,g]
    assert max(abs(f@f-1),abs(g@g-1),abs(f@g))<1.e-10
    return np.r_[0.,E],f,g


def kernel(E,S,f,g):
    return np.outer(g,f)*np.sinc((np.subtract.outer(E,E)-1)*S/(2*pi))


def timed(E,S,f,g,m):
    t,p=nodes(0,S,m)
    z=np.exp(-1j*E[:,None]*t)
    x=z*g[:,None]*(np.exp(1j*t)*p/S)
    y=z*f[:,None]
    return score(x@y.conj().T,2)


def overlap(a):
    h=a*u
    F=exp(-h/2)*(1+h/2)
    G=exp(-h/2)*(1+h/2-h*h/6)
    return vac+(1-vac)*F,G


def calibration():
    rows=[]
    for a in [.5,.8,1.,1.6]:
        h=a*u
        x,y=overlap(a)
        for m in [24,48,96]:
            t,p=nodes(0,70,m)
            f=t*np.exp(-t/2)/sqrt(2)
            g=f*(t-3)/sqrt(3)
            b=(t+h)*np.exp(-(t+h)/2)/sqrt(2)
            d=b*(t+h-3)/sqrt(3)
            r=vac+(1-vac)*(f*p)@b
            s=(g*p)@d
            err=max(abs(r-x),abs(s-y))
            if m==96:
                assert err<1.e-10
            rows.append(dict(a=a,m=m,first=x,second=y,first_direct=r,second_direct=s,
                             error=err,d0=sqrt(1-x*x),d1=sqrt(1-y*y)))
    save("doppler-scale",rows)


def signals():
    data=[]
    for a in [.5,.8,1.]:
        x,y=overlap(a)
        d0,d1=sqrt(1-x*x),sqrt(1-y*y)
        v0,v1=sqrt(1-vac)*a/2,a*sqrt(7/12)
        for S in [25.,50.,75.,100.,150.,200.,400.,800.]:
            E,f,g=samples(a,max(120,int(1.45*S)))
            W=score(kernel(E,S,f,g),2)
            # Independent negative and positive sectors with a zero state
            # between them. The same unscaled probability law on both signs.
            z=(f[1:]**2/(1-vac))@np.sinc((E[1:]-1)*S/(2*pi))**2
            signed=z**2/16
            yy=a*log(top)
            D=a*yy**2*exp(-yy)/2
            lim=(2*pi*D)**2/16
            b=finite(S,d0,d1)
            r=speed(S,v0,v1)
            assert W<=min(b,r)+1.e-12
            data.append(dict(a=a,S=S,W=W,finite=b,velocity=r,signed=signed,
                             signed_scaled=signed*S**2,signed_limit=lim,positive_scaled=W*S**3))
    save("doppler-data",data)


def refine():
    rows=[]
    for a,S in [(.8,75.),(1.,150.),(.8,400.),(.5,400.)]:
        E,f,g=samples(a,720)
        ref=score(kernel(E,S,f,g),2)
        for k in [80,200,420,640]:
            e,v,h=samples(a,k)
            w=score(kernel(e,S,v,h),2)
            if k==640:
                assert abs(w-ref)<1.e-8
            rows.append(dict(a=a,S=S,method="frequency",nodes=k,W=w,ref=ref,error=abs(w-ref)))
        for m in [80,300,640,940]:
            w=timed(E,S,f,g,m)
            if m==940:
                assert abs(w-ref)<1.e-8
            rows.append(dict(a=a,S=S,method="time",nodes=m,W=w,ref=ref,error=abs(w-ref)))
    save("doppler-grid",rows)


def inspect_tail():
    # Why the scaled coefficient can change. Split only the contribution
    # starting in vacuum, then refine the soft frequency nodes separately.
    rows=[]
    for a in [.5,.8]:
        for S in [400.,800.,1200.]:
            for j in [1,2,4]:
                E,f,g=samples(a,int(1.45*S),j)
                b=f*g*sqrt(vac)*np.sinc(S*(E-1)/(2*pi))
                v=g*(np.sinc(S*(np.subtract.outer(E,E)-1)/(2*pi))@b)
                low=v[E<1.5]
                high=v[E>=1.5]
                rows.append(dict(a=a,S=S,refine=j,lower_scaled=S**3*(low@low),
                                 upper_scaled=S**3*(high@high),total_scaled=S**3*(v@v)))
    save("doppler-tail",rows)


def signed_direct():
    rows=[]
    for S in [25.,100.,400.]:
        E,f,g=samples(.8,max(100,int(1.45*S)))
        y=f[1:]/sqrt(1-vac)
        E=E[1:]
        z=(y*y)@np.sinc(S*(E-1)/(2*pi))**2
        for m in [60,240,640]:
            t,p=nodes(0,S,m)
            v=y*(np.exp(-1j*(E[:,None]-1)*t)@p)/S
            direct=np.vdot(v,v).real**2/16
            if m==640:
                assert abs(direct-z*z/16)<1.e-10
            rows.append(dict(S=S,times=m,reference=z*z/16,direct=direct,error=abs(direct-z*z/16)))
    save("doppler-signed",rows)


def stats():
    n=50000
    p=(1-sqrt(.99))/2
    bias=.0002
    cut=int(binom.ppf(.01,n,p-bias))-1
    rows=[dict(test="scale",n=n,threshold=p,bias=bias,cut=cut,
               size=binom.cdf(cut,n,p-bias),miss=binom.sf(cut,n,bias))]
    n=600000
    p=.5+finite(400,.1,.1)/2
    bias=.0005
    cut=int(binom.isf(.01,n,p+bias))+1
    rows.append(dict(test="wait",n=n,threshold=p,bias=bias,cut=cut,
                     size=binom.sf(cut-1,n,p+bias),miss=binom.cdf(cut-1,n,.5+.0107606543308/2-bias)))
    save("doppler-test",rows)
    rows=[]
    for S in [75,150,400,800]:
        for h in [0.,1.e-4,.002,.05]:
            if h==0:
                factor=1.
                m="memory"
            else:
                x,p=nodes(-h,h,96)
                v=np.sqrt(p/(2*h))
                R=np.outer(v,v)*np.sinc(S*np.subtract.outer(x,x)/(2*pi))
                factor=score(R,2)
                m="band"
            # Center the bands at 3+j. For h<=.05 each band is disjoint
            # from its own 1.1-scaled image. Diagonal inputs have zero overlap.
            rows.append(dict(case=m,width=h,S=S,W=goal*factor,minus=0 if h==0 else .5))
    save("doppler-controls",rows)


if __name__=="__main__":
    calibration()
    stats()
    signals()
    refine()
    inspect_tail()
    signed_direct()
