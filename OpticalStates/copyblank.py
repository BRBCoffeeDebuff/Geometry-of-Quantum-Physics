"""Two-copy cancellation versus any single positive reader of a Gaussian location mixture."""
import numpy as np
from scipy.special import ndtr,ndtri
from scipy.stats import poisson,beta
from scipy.optimize import root,linprog
from common import save

rng=np.random.default_rng(55701)
rows=[]


def put(case,d,b,l,k,u,v,w="",z="",s="",n=""):
    rows.append(dict(case=case,d=d,blank=b,mean=l,threshold=k,
                     left=u,right=v,value=w,reference=z,se=s,trials=n))


def phi(x):
    return np.exp(-x*x/2)/np.sqrt(2*np.pi)


def certificate(d,b,l,k,start):
    x,y=poisson.sf(k-1,b),poisson.sf(k-1,l)
    c=-ndtri(x)
    g=lambda r:ndtr(r-c)
    h=lambda r:phi(r-c)

    def conditions(v):
        a,r=v
        s=(g(r)-g(a))/(r-a)
        return (s-(h(a)+h(r))/2,g(a)+(d-a)*s-y)

    sol=root(conditions,start,tol=1e-12)
    a,r=sol.x
    assert max(abs(np.array(conditions((a,r)))))<1e-9 and 0<a<d<r
    A=(h(r)-h(a))/(2*(r-a))
    B=h(a)-2*A*a
    C=g(a)-A*a*a-B*a
    v=(r-d)*(d-a)
    assert A>0 and 2*A>max((c-a)*h(a),(c-r)*h(r))
    put("candidate",d,b,l,k,a,r,v,y,c,(d-a)/(r-a))
    put("coefficients",d,b,l,k,A,B,C,g(d),x,y)
    if B>0:
        put("fails_orientation",d,b,l,k,a,r,B)
        return
    assert abs(A*(d*d+v)+B*d+C-y)<1e-9
    for t in np.linspace(0,6,301):
        Q=A*t*t+B*t+C
        assert Q>=g(t)-1e-10
        put("curve",d,b,l,k,t,Q,g(t),g(d))
    for step in [.08,.02,.005,.001]:
        m=np.arange(0,7+step/2,step)
        p=linprog(m**2-d**2,A_ub=-np.array([g(m),m]),b_ub=[-y,-d],
                  A_eq=np.ones((1,len(m))),b_eq=[1.],method="highs",
                  options={"primal_feasibility_tolerance":1e-10,
                           "dual_feasibility_tolerance":1e-10})
        assert p.success and p.fun>=v-1e-7
        if step==.001:
            assert abs(p.fun-v)<1e-5
        put("grid",d,b,l,k,step,p.fun,v,p.fun-v)
    if k!=2 or d!=2:
        return
    prob=(d-a)/(r-a)
    # A dark record has two whitened coordinates, only one has variable displacement.
    for n in [10000,200000]:
        draw=lambda:np.where(rng.random(n)<prob,r,a)
        S=draw()
        light=S+rng.normal(size=n)
        actual=(light>c).mean()
        se=np.sqrt(y*(1-y)/n)
        assert abs(actual-y)<6*se
        put("direct",d,b,l,k,a,r,actual,y,se,n)
        for label,t,excess in [("independent",draw(),v),("common",S,0.)]:
            dark=(rng.normal(size=(n,2))-rng.normal(size=(n,2)))/np.sqrt(2)
            dark[:,0]+=(S-t)/np.sqrt(2)
            obs=np.sum(dark*dark,axis=1)-2.
            err=obs.std(ddof=1)/np.sqrt(n)
            assert abs(obs.mean()-excess)<6*err
            put(label,d,b,l,k,a,r,obs.mean(),excess,err,n)
            unobs=dark[:,1]**2-1
            put("hidden_"+label,d,b,l,k,a,r,unobs.mean(),0.,unobs.std(ddof=1)/np.sqrt(n),n)
    # A new deterministic mean has no extra dark variance.
    shifted=c+ndtri(y)
    put("shifted",d,b,l,k,shifted,0.,g(shifted),y)
    # Zero mean and unit covariance are not enough for a general signal-dependent law.
    p=.21
    u,w=d-np.sqrt(p/(1-p)),d+np.sqrt((1-p)/p)
    assert abs((1-p)*u+p*w-d)<1e-10 and u<c<w
    put("not_additive",d,b,l,k,u,w,p,0.)



def bracket():
    # Rational enclosures for the primary two-contact certificate only.
    from fractions import Fraction as F
    from math import factorial
    half=F(1,2)
    p=F("0.39894228040143267")
    q=F("0.39894228040143269")
    assert 2*F("3.14159265358979324")*p*p<1<2*F("3.14159265358979323")*q*q

    def expneg(x,integral=False):
        assert 0<=x<=6
        t=[(-x)**j/(factorial(j)*((2*j+1) if integral else 1)) for j in range(54)]
        return sum(t),sum(t[:-1])

    def normleft(x):
        # 0 <= x <= 3.2; lower tail at -x and density at x
        el,eh=expneg(x*x/2)
        al,ah=expneg(x*x/2,True)
        return half-q*x*ah,half-p*x*al,p*el,q*eh

    def pois(t):
        u,v=expneg(F(t))
        return 1-(1+F(t))*v,1-(1+F(t))*u

    cl,ch=F("3.163663795163"),F("3.163663795164")
    xl,xh=pois(".04")
    yl,yh=pois(".84")
    assert normleft(ch)[1]<xl<xh<normleft(cl)[0]
    for i,(a,z1,z2) in enumerate([("1.19136645","2.969940363","2.969940365"),
                                  ("1.19136646","2.969940356","2.969940358")]):
        a,z1,z2=map(F,[a,z1,z2])
        def band(l,r):
            return normleft(ch-l)[0],normleft(cl-r)[1],normleft(ch-l)[2],normleft(cl-r)[3]
        g,h,p1,p2=band(a,a)
        l,r,s,t=band(z1,z1)
        assert r-g-(z1-a)*(p1+s)/2<0
        l,r,s,t=band(z2,z2)
        assert l-h-(z2-a)*(p2+t)/2>0
        l,r,_,_=band(z1,z2)
        if i==0:
            assert g+(2-a)*(l-h)/(z2-a)>yh
        else:
            assert h+(2-a)*(r-g)/(z1-a)<yl
    assert F(".78432630")<(2-F("1.19136646"))*(F("2.969940356")-2)
    assert (2-F("1.19136645"))*(F("2.969940365")-2)<F(".78432633")


def main():
    bracket()
    for z in [(2.,.04,.84,2,(1.2,3.)),(2.,.04,.84,3,(1.7,4.4)),
              (1.5,.04,.49,2,(1.2,3.)),(1.,.01,.21,1,(.2,2.2))]:
        certificate(*z)
    m=200000
    x=beta.ppf(.998,157,m-156)+.00005
    y=beta.ppf(.002,41131,m-41131+1)-.003
    assert x<ndtr(-3.06)
    need=(y-ndtr(2.02-3.06))/(phi(1)/2)
    # Two independent mean-square averages with variance at most 12 each.
    monitor=np.sqrt(2*12/(m*.002))+.05
    assert need>monitor
    put("design",2.,.04,.84,2,x,y,need,monitor,"",m)
    save("copyblank-data",rows)
    print(len(rows),rows[-1])


if __name__=="__main__":
    main()
