"""Classical records of one pulse for all later real displacements."""
import numpy as np
from scipy.integrate import quad
from common import save

rows=[]
rng=np.random.default_rng(55706)
c=.4


def put(kind,e,h,n,val,ref,more="",extra=""):
    rows.append(dict(case=kind,eta=e,h=h,n=n,value=val,reference=ref,extra=more,other=extra))


def q(t):
    return -np.expm1(-t*t)


def bins(t,n):
    s=np.linspace(0,np.sqrt(c),n+1)**2
    # integrate each wing by endpoint differences in the exact CDF
    a=np.exp(-s[:-1]**2)*q(np.sqrt(np.diff(s)* (s[1:]+s[:-1])))
    b=np.exp(-(s[:-1]+t)**2)*(-np.expm1(-np.diff(s)*(s[1:]+s[:-1]+2*t)))
    return q(t)+((np.sqrt(b)-np.sqrt(a))**2).sum()


def costs(t):
    # Stable difference quotient of the two square roots.
    def integrand(x):
        d=-x*t-t*t/2
        delta=1/(np.sqrt(x+t)+np.sqrt(x))+np.sqrt(x+t)*np.expm1(d)/t
        return 2*np.exp(-x*x)*delta**2
    def block(a,b):
        return quad(integrand,a,b,epsabs=1e-11,epsrel=2e-12,limit=300)[0]
    part=block(0,t)+block(t,c)
    low=q(t)+part*t*t
    u=low+t*t*block(c,np.inf)
    high=u*(1-u/4)
    # Independent change of variable x = sinh(r)^2 t and Gauss quadrature.
    v,w=nodes
    end=np.arcsinh(np.sqrt(10/t))
    r=(v+1)*end/2
    x=t*np.sinh(r)**2
    diff=np.sqrt(2*x)*np.exp(-x**2/2)-np.sqrt(2*(x+t))*np.exp(-(x+t)**2/2)
    u2=q(t)+np.dot(w,diff**2*t*np.sinh(2*r))*end/2
    assert np.isclose(high,u2*(1-u2/4),rtol=1e-8,atol=1e-13)
    assert high>=low-1e-13
    return low,high


nodes=np.polynomial.legendre.leggauss(240)
for e in [.2,.8,1.]:
    for h in np.geomspace(.25,1e-7,66):
        t=h*np.sqrt(e)
        low,high=costs(t)
        wave=-np.expm1(-h*h/2)
        put("squeeze",e,h,0,low/h**2,high/h**2,wave/h**2,q(t)/h**2)
        if h>.001:
            # Integrate the actual one-sided endpoint affinity, no differences.
            root=quad(lambda x:2*np.sqrt(x*(x+t))*np.exp(-(x*x+(x+t)**2)/2),
                      0,np.inf,epsabs=1e-14,epsrel=2e-14,limit=300)[0]
            assert np.isclose(1-root**2,high,atol=1e-13,rtol=1e-8)
    for h in [.25,.1,.02,.005,.001]:
        t=np.sqrt(e)*h
        low,high=costs(t)
        prev=0
        for n in [1,2,4,8,16,32,64,128,256,512,1024,4096,16384]:
            g=bins(t,n)
            assert prev-1e-13<=g<=low+1e-13
            prev=g
            put("finite",e,h,n,g,low,-np.expm1(-h*h/2),high)
            if e==.2 and n==8:
                print(h,g,low,high,-np.expm1(-h*h/2))
        assert abs(low-g)/low<2e-5

# Coverage from a random interval, and from a control revealing the exact center.
for e in [.2,.8,1.]:
    a=.37
    n=200000
    left,right=np.sqrt(rng.exponential(size=(2,n))/e)
    for shared in [True,False]:
        L=a-left
        R=a+(left if shared else right)
        rmse=np.sqrt(np.mean(((L+R)/2-a)**2))
        assert (rmse<1e-12)==shared
        for b in [-.9,0.,a,.78,1.4]:
            y=((L<=b)&(b<=R)).mean()
            pr=np.exp(-e*(a-b)**2)
            se=np.sqrt(pr*(1-pr)/n)
            assert abs(y-pr)<=6*se
            put("shared" if shared else "independent",e,b-a,n,y,pr,se,rmse)

# Smooth record at d=.01 with exact Gaussian mean response.
d=.01
e=.8
v=(1-(1-d)**2)/(2*e)
for b in [-1.,0.,.1,1.4]:
    y=quad(lambda x:np.exp(-x*x/2-e*(x*np.sqrt(v)-b)**2/(1-2*e*v))/np.sqrt(2*np.pi),
           -np.inf,np.inf,epsabs=1e-13,epsrel=1e-13)[0]
    assert abs(y-(1-d)*np.exp(-e*b*b))<1e-12
    put("background",e,b,0,y,(1-d)*np.exp(-e*b*b),d,1/(8*v))
# Exploratory sensitivity for the fixed 18-setting example.
for err in [1e-6,2e-6,4e-6]:
    x=c*(np.arange(9)/8)**2
    u=np.diff(q(x)+err,prepend=0.)
    v=np.diff(q(x+.02*np.sqrt(.2))-err,prepend=0.)
    assert (np.diff(v/u)<0).all() and v[-1]>u[-1]
    gap=((np.sqrt(u)-np.sqrt(v))**2).sum()
    put("errors",.2,.02,8,gap,-np.expm1(-.0201**2/2),err,
        np.ceil(np.log(72/.004)/(2*(err/2)**2)))
save("nearzeros-data",rows)
print(len(rows),"rows")
