"""42O. Bounded cosines on disjoint gates for a Student compound Poisson measure."""
from functools import lru_cache
from math import factorial,cosh,pi,exp,log,ceil,sqrt
import numpy as np
from scipy.special import roots_jacobi
from bulknoise import nodes,panel,VAR
from common import save


def residual(d,s):
    # phi(s+d) - phi(s) + exp(-s) * ((s+d)^2 - s^2)/2
    poly=0.
    for k in range(17,2,-1):
        poly=poly*d+(-1)**k/factorial(k)
    rem=np.where(abs(d)<.25,d**3*poly,np.expm1(-d)+d-d*d/2)
    return np.exp(-s)*((1+s+d)*rem+(s+d)*d*d/2)


def phi(x):
    return (1+x)*np.exp(-x)


def logterms(p,q):
    s=np.maximum(abs(p),abs(q))
    t=np.minimum(abs(p),abs(q))
    twice=2*(p*q.conj()).real
    plus,minus=abs(p+q),abs(p-q)
    rp=residual((t*t+twice)/(plus+s),s)
    rm=residual((t*t-twice)/(minus+s),s)
    even=.5*(rp+rm)-.5*np.expm1(-s)*t*t-residual(t,0.)
    odd=.5*(rp-rm-np.exp(-s)*twice)
    return even,odd


def boundary(i,j,L):
    # h_1 = 8/3 (1-x^2)^(3/2), h_3 = h_1 * (12x^2-2)/5.
    x,w=roots_jacobi(48,1.5,1.5)
    def arm(k):
        return (8/3)*w*(1 if k==1 else (12*x*x-2)/5)
    t=exp(-L)
    # Integrate the Taylor remainder exactly after dropping vanishing moments.
    a=t*np.outer(x,x)
    m=max(i,j)-1
    return t/pi*arm(i)@(a**m*((m+1)-m*a)/(1-a)**2)@arm(j)


def folded(E,O):
    return np.expm1(E)*cosh(O)+2*np.sinh(.5*O)**2


def coordinates(i,j,L,n,pad):
    a,w=panel(n,pad)
    b,v=panel(n,L/2)
    theta,wt=panel(n,pi/2)
    theta=np.r_[theta,pi-theta][None,:]
    x=np.r_[-a,b,L-b,L+a][:,None]
    area=np.outer(np.r_[w,v,v,w],np.tile(wt,2))/np.sin(theta)**2
    z=np.exp(x+1j*theta)
    zz=-np.exp(L-x-1j*theta)
    def derivative(z,k):
        return 4/(z*(1+np.sqrt(1-1/z**2)))**(k+1)
    p=z.imag*derivative(z,i)
    q=zz.imag*derivative(zz,j)*np.exp(-2j*theta)
    return p,q,area,theta


@lru_cache(None)
def pair(i,j,L,n,pad):
    p,q,area,theta=coordinates(i,j,L,n,pad)
    even,odd=logterms(p,q)
    E,O=(np.sum(area*r) for r in (even,odd))
    cov=-np.sum(area*(p*q.conj()).real)
    # Deliberately naive direct characteristic function on the same grid.
    sp=phi(abs(p+q))
    sm=phi(abs(p-q))
    rawE=np.sum(area*(.5*(sp+sm)-phi(abs(p))-phi(abs(q))+1))
    rawO=np.sum(area*(.5*(sp-sm)))
    direct=folded(rawE,rawO)
    # Restrict angles away from zero for another direct-stable comparison.
    central=(np.sin(theta)>.1)
    alt=np.sum(area*central*abs(.5*(sp+sm)-phi(abs(p))-phi(abs(q))+1-even))
    assert alt<1.e-10
    return dict(E=E,O=O,cosine=folded(E,O),direct=direct,interior_error=alt,
                covariance=cov,gaussian=folded(0,cov),boundary=boundary(i,j,L),
                overlap=np.sum(area*abs(p*q)))


def scan():
    details,results=[],[]
    for n,pad in ((12,8),(24,11),(40,15),(64,18)):
        aa=pair(1,1,1,n,pad)
        for i in (1,3):
            for u in range(1,9):
                ab=pair(i,1,u+.5,n,pad)
                bb=pair(i,i,2*u,n,pad)
                for name,r in (("wide",aa),("cross",ab),("narrow",bb)):
                    if name=="wide" and (i,u)!=(1,1):
                        continue
                    details.append(dict(order=i,u=u,n=n,pad=pad,entry=name,**r))
                results.append(dict(order=i,u=u,n=n,aa=aa["cosine"],ab=ab["cosine"],
                                    bb=bb["cosine"],cross_scaled=ab["cosine"]*exp(2*u),
                                    diagonal_scaled=bb["cosine"]*exp(6*u)/(1+2*u),
                                    overlap_scaled=bb["overlap"]*exp(2*i*u)/(1+2*u),
                                    ratio=ab["cosine"]/sqrt(aa["cosine"]*bb["cosine"]),
                                    gaussian=ab["gaussian"]/sqrt(aa["gaussian"]*bb["gaussian"])))
    for i in (1,3):
        for u in (7,8):
            seq=[r["ratio"] for r in results if r["u"]==u and r["order"]==i]
            assert abs(seq[-1]/seq[-2]-1)<.01
    save("raretails-data",results)
    save("raretails-entries",details)
    for r in details:
        if r['n']==64:
            assert abs(r['covariance']/r['boundary']-1)<.001


def precision():
    # Same quadrature nodes, 80-digit direct characteristic-function subtraction.
    import mpmath as mp
    rows=[]
    with mp.workdps(80):
        def cf(z):
            a=abs(z)
            return (1+a)*mp.exp(-a)
        for i,j,L in [(1,1,1),(3,1,1.5),(3,3,2),(3,1,8.5),(3,3,16)]:
            p,q,w,_=coordinates(i,j,L,12,8)
            E,O=mp.mpf(0),mp.mpf(0)
            for a,b,v in zip(p.flat,q.flat,w.flat):
                a,b=mp.mpc(complex(a)),mp.mpc(complex(b))
                sp,sm=cf(a+b),cf(a-b)
                E+=v*((sp+sm)/2-cf(a)-cf(b)+1)
                O+=v*(sp-sm)/2
            direct=float(mp.exp(E)*mp.cosh(O)-1)
            fast=pair(i,j,L,12,8)
            rows.append(dict(i=i,j=j,L=L,direct80=direct,stable=fast["cosine"],
                          naive=fast["direct"],relative_error=fast["cosine"]/direct-1))
            assert abs(fast["cosine"]/direct-1)<1.e-7
    save("raretails-precision",rows)


def check_scalar():
    # Direct evaluation of phi and integration over a standard chi-square 3 variable.
    from scipy.integrate import quad
    rows=[]
    for s in (.01,.2,.4,1.,2.,8.,16.):
        cf=quad(lambda r: sqrt(2/pi)*r*r*exp(-.5*(r*r+s*s/(r*r))),0,np.inf,
                epsabs=1.e-13,epsrel=1.e-12)[0]
        rows.append(dict(s=s,exact=phi(s),mixture=cf,error=cf-phi(s)))
    save("raretails-marks",rows)


def local():
    rows=[]
    for n in (8,16,32,64,96):
        t,w=nodes(n)
        r=t[:,None]
        z=r*np.exp(-1j*pi*t[None,:])
        # Standardization removes the factor pi/2 between notes 42N and O.
        mass=4/pi*abs(1-z**2)**2*r*np.outer(w,w)
        H=2/pi*r*(1-r*r)*np.sin(pi*t[None,:])
        s=2*H/sqrt(VAR)
        logcos=np.sum(mass*(-2+4*residual(s,0.)/s**2))/VAR
        c=exp(logcos)
        threshold=(c+exp(-2))/2
        margin=threshold-exp(-2)-.005
        rows.append(dict(n=n,cosine=c,gaussian=exp(-2),threshold=threshold,margin=margin,
                         count=ceil(2*log(100)/margin**2) if margin>0 else "ambiguous"))
    save("raretails-probe",rows)


if __name__=="__main__":
    check_scalar()
    local()
    scan()
    precision()
