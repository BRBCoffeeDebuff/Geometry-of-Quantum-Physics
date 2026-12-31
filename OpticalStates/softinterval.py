"""Cost of smooth interval records, keeping every preparation and setting."""
import numpy as np
from scipy.integrate import quad
from common import save

rng=np.random.default_rng(55707)
rows=[]


def put(case,e,d,x,y,z,a="",b="",n=""):
    rows.append(dict(case=case,eta=e,d=d,value=x,reference=y,other=z,offset=a,se=b,trials=n))


def integral(f,lo,hi):
    return quad(f,lo,hi,epsabs=2e-12,epsrel=2e-11,limit=300)[0]


def lower(d):
    s=2*np.sqrt(d)
    q=d-(1-d)*np.expm1(-s*s)
    initial=((1-d)*s*np.exp(-s*s))**2/q
    return initial+(1-d)*integral(lambda x:np.exp(-np.exp(2*x))*(1-2*np.exp(2*x))**2/2,
                                  np.log(s),np.log(.4))


def fisher(c):
    # transformed Fisher integral evaluated in three pieces
    def score(u):
        return u*((u+3*c)/(u+c)**2-2*u/(u+c))**2*np.exp(-u)
    return (integral(lambda v:c*score(c*v),0,1)
            +integral(lambda w:np.exp(w)*score(np.exp(w)),np.log(c),0)
            +integral(score,1,np.inf))


def geometry(c):
    # Fixed nodes in the signed endpoint coordinate x = 2 sqrt(c) sinh(z).
    z=nodes
    x=2*np.sqrt(c)*np.sinh(z)
    jac=2*np.sqrt(c)*np.cosh(z)
    def logg(y):
        r=np.hypot(y,2*np.sqrt(c))
        u=np.where(y>=0,(r+y)/2,2*c/np.maximum(r-y,np.sqrt(c)))**2
        return np.log(2*u/r)-u
    density=np.exp(logg(x))
    mass=density*weights*jac
    assert abs(mass.sum()-1)<1e-9
    dx=jac*1e-5
    deriv=(logg(x+dx)-logg(x-dx))/(2*dx)
    energy=np.dot(mass,deriv**2)
    def cost(h):
        # 2(1 - affinity of one endpoint)
        v=np.dot(weights*jac,((np.sqrt(density)-np.exp(.5*logg(x+h)))/h)**2)
        return v*(1-v*h*h/4)
    return energy,cost


def coverage(d,e):
    c=-.5*np.log1p(-d)
    n=200000
    u=rng.exponential(size=(2,n))
    r=(np.sqrt(u)-c/np.sqrt(u))/np.sqrt(e)
    crossed=(r.sum(axis=0)<0).mean()
    assert crossed>0
    for a in [-2.,-.3,0.,.04,.7,1.5]:
        target=(1-d)*np.exp(-e*a*a)
        def reach(y):
            z=np.arcsinh(y*np.sqrt(e)/(2*np.sqrt(c)))
            return integral(lambda w:2*c*np.exp(2*w-c*np.exp(2*w)),z,24)
        pr=reach(a)*reach(-a)
        assert abs(pr-target)<1e-9*target
        yes=(r[0]>=-a)&(r[1]>=a)
        se=np.sqrt(target*(1-target)/n)
        assert abs(yes.mean()-target)<6*se
        put("coverage",e,d,yes.mean(),pr,crossed,a,se,n)


v,w=np.polynomial.legendre.leggauss(32)
nodes=np.concatenate([j+.5*(v+1) for j in range(-32,32)])
weights=np.tile(w/2,64)
for d in np.geomspace(1e-2,1e-14,97):
    c=-.5*np.log1p(-d)
    info=fisher(c)
    check,ratio=geometry(c)
    assert abs(info-check)<1e-7*info
    low=lower(d)
    assert low<info/4
    for e in [.2,.8,1.]:
        gaussian=e/(4*d*(2-d))
        put("scan",e,d,e*low,e*info/4,gaussian,e*np.log(1/d)/4,e*check/4)

for d in [.01,1e-4,1e-8,1e-14]:
    c=-.5*np.log1p(-d)
    info,ratio=geometry(c)
    for k in [1.,.25,.0625,.015625,.00390625,.0009765625]:
        t=k*np.sqrt(c)
        val=ratio(t)
        put("step",.8,d,.8*val,.8*info/4,.8*lower(d),t/np.sqrt(.8))
    assert abs(val-info/4)<2e-6*info
    print(d,.8*lower(d),.8*info/4,.8/(4*d*(2-d)))
for e in [.2,.8,1.]:
    for d in [.01,.06]:
        coverage(d,e)

save("softinterval-data",rows)
print(len(rows),"rows")
