"""Two late cancellation choices, with and without a common classical record."""
import numpy as np
from scipy.optimize import minimize
from scipy.stats import beta
from common import save

rng=np.random.default_rng(55705)
rows=[]


def put(case,h,e,d,p,a,b,c="",s="",n=""):
    rows.append(dict(case=case,h=h,eta=e,dark=d,bright=p,value=a,reference=b,
                     extra=c,se=s,trials=n))


def limit(d,p):
    x,y=np.where(d+p<=1,d,1-p),np.where(d+p<=1,p,1-d)
    return 1-(np.sqrt(x)-np.sqrt(y))**2


def atoms(d,p,z):
    # 10,01,00,11. z is the chance of both answers being yes.
    return np.maximum([d-z,p-z,1-d-p+z,z],0.)


def compare(h,e,d):
    p=1-(1-d)*np.exp(-e*h*h)
    z=max(0,d+p-1)
    def score(w):
        return -np.sqrt(atoms(d,p,w[0])*atoms(p,d,w[1])).sum()
    # Optimize the two intersections separately. Include all four corners.
    opt=minimize(score,[(z+d)/2]*2,bounds=[(z,d)]*2,method="Powell",
                 options={"xtol":1e-13,"ftol":1e-13}) if d>z+1e-13 else None
    best=max([-score([i,j]) for i in (z,d) for j in (z,d)]+([-opt.fun] if opt else []))
    assert abs(best-limit(d,p))<1e-7
    w=z+(d-z)*rng.random((2000,2))
    vals=np.sqrt(atoms(d,p,w[:,0])*atoms(p,d,w[:,1])).sum(axis=0)
    assert vals.max()<=best+1e-7
    single=np.sqrt(d*p)+np.sqrt((1-d)*(1-p))
    assert single+1e-10>=np.exp(-h*h/2)
    put("optimum",h,e,d,p,best,limit(d,p),single)
    return p


h,e,d=1.,.8,.002
for a in [(h,e,d),(.4,1.,0.),(1.,.2,0.),(1.,0.,.5),(.75,.7,.12),
          (1.6,.95,.4),(1.2,1.,.08),(2.,1.,0.),(1.,.8,.15)]:
    compare(*a)
p=1-(1-d)*np.exp(-e*h*h)
print("primary",p,limit(d,p),np.exp(-.5),np.sqrt(d*p)+np.sqrt((1-d)*(1-p)))
for b in [0.,.002,.02,.15]:
    for v in np.linspace(.0,2.2,221):
        y=1-(1-b)*np.exp(-e*v*v)
        put("scan",v,e,b,y,limit(b,y),np.exp(-v*v/2),
            np.sqrt(b*y)+np.sqrt((1-b)*(1-y)))

for name in ["surface","field"]:
    for a in (0.,1.):
        for b in (0.,1.):
            n=200000
            if name=="surface":
                v=rng.choice(4,n,p=atoms(d,p,0) if a==0 else atoms(p,d,0))
                click=(v==b)|(v==3)
            else:
                click=rng.poisson(e*(a-b)**2-np.log1p(-d),n)>0
            target=d if a==b else p
            se=np.sqrt(target*(1-target)/n)
            assert abs(click.mean()-target)<6*se
            put(name,h,e,d,p,click.mean(),target,f"{int(a)}{int(b)}",se,n)

# Upper limits for two small rates, lower limits for two large rates.
for n in [2000,5000,20000]:
    m=10000
    v=rng.binomial(n,[d,d,p,p],(m,4))
    u=v[:,:2].max(1)
    ell=v[:,2:].min(1)
    x=beta.ppf(.999,u+1,n-u)+.002
    y=beta.ppf(.001,ell,n-ell+1)-.002
    ok=(x<y)&(x+y<=1)&(y>0)&(x<1)
    high=np.ones(m)
    high[ok]=limit(x[ok],y[ok])
    hits=(high<np.exp(-1.01**2/2)).mean()
    put("design",h,e,d,p,hits,np.exp(-1.01**2/2),n,np.sqrt(hits*(1-hits)/m),m)
    print("N, power, median ceiling",n,hits,np.median(high))
save("twonulls-data",rows)
print(len(rows),"rows")
