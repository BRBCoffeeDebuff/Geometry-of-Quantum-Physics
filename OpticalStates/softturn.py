"""45N. Conditional response speed and the price of two equal detector bits."""
from math import pi,exp,sin,cos,log,sqrt,atan
import numpy as np
from scipy.integrate import quad_vec
from scipy.special import expit,logit
from numpy.polynomial.legendre import leggauss
from common import save


def intercept(u,k):
    if k==1:
        return np.zeros_like(u)
    return k*np.log(np.sin(pi*u/k)/np.sin(pi*(1-u)/k))


def exact_integral(x,k):
    # Integrate in b/k with the density, without quantile inversion.
    theta=np.arcsin(sqrt(x))
    dx=x*(1-x)
    h=min(theta,pi/2-theta)*.00012
    def fun(t):
        z=k*(logit(x)+t)
        p=expit(z)
        v=p*expit(-z)
        def angle(u):
            return atan(exp(k*(log(np.tan(u))+t/2)))
        speed=(8*(angle(theta+h)-angle(theta-h))-(angle(theta+2*h)-angle(theta-2*h)))/(12*h)
        return np.array([1.,p,v,k*k*v/dx,speed*speed])
    if k==1:
        return fun(0.)
    def density(t):
        return k*sin(pi/k)/(2*pi*(np.cosh(t)+cos(pi/k)))
    values,_=quad_vec(lambda t:fun(t)*density(t),-60.,60.,
                      points=[0.,-logit(x)],epsabs=1.e-11,epsrel=1.e-11)
    return values


def speed():
    table=[]
    grids=[]
    for k in (1.,1.25,2.,3.5,4.,8.):
        for x in (.0001,.01,.125,.25,.5,.7,.875,.99,.9999):
            norm,first,c,price,fd=exact_integral(x,k)
            truth=x*(1-x)/k
            assert max(abs(norm-1),abs(first-x),abs(c-truth),abs(price-k),abs(price-fd))<1.e-8
            table.append(dict(k=k,x=x,norm=norm,left=first,right=1-first,both=c,blank=c,
                              left_only=first-c,right_only=1-first-c,price=price,finite_diff=fd))
            for n in (16,64,256,1024,4096):
                u=(np.arange(n)+.5)/n
                z=k*logit(x)+intercept(u,k)
                q=expit(z)
                v=np.mean(q*expit(-z))
                grids.append(dict(k=k,x=x,n=n,mean_error=abs(q.mean()-x),
                                  both_error=abs(v-truth),speed_error=abs(k*k*v/(x*(1-x))-k)))
    save("softturn-data",table)
    save("softturn-grid",grids)


def simulate():
    rng=np.random.default_rng(451401)
    rows=[]
    for n in (20000,200000):
        for k in (1.,1.25,2.,3.5,4.,8.):
            for x in (.125,.5,.7):
                p=expit(k*logit(x)+intercept(rng.random(n),k))
                L=rng.random(n)<p
                R=rng.random(n)>=p
                c=x*(1-x)/k
                rows.append(dict(n=n,k=k,x=x,blank=sum_np(~L&~R),left=sum_np(L&~R),
                         right=sum_np(~L&R),both=sum_np(L&R),expected=c,
                         z=(sum_np(L&R)-n*c)/sqrt(n*c*(1-c))))
    save("softturn-mc",rows)


def sum_np(a):
    return int(a.sum())


def records(theta,case):
    x=sin(theta)**2
    if case.startswith("bridge"):
        c=x*(1-x)/float(case[6:])
        return np.array([c,x-c,1-x-c,c])
    if case=="threshold":
        return np.array([0,x,1-x,0])
    d=.0002
    def off(x):
        s=.9*x
        if case=="coherent":
            return exp(-s)
        f=.01 if case=="mix" else 0.
        return (1-s)*(1-f*s)
    l,r=(1-d)*off(x),(1-d)*off(1-x)
    b=(1-d)**2*off(1.)
    return np.array([b,r-b,l-b,1-l-r+b])


def experiment():
    a,b=pi/6,pi/3
    delta=b-a
    K=2.
    slope=.45
    penalty=2*K*delta**2
    vec=np.array([.5,1.,0.,.5])
    same=np.array([1.,0.,0.,1.])
    rows=[]
    rr=[]
    for case in ("one","mix","coherent","threshold","bridge1","bridge2","bridge4","bridge8"):
        A=records(a,case)
        B=records(b,case)
        avg=quad_vec(lambda t:records(t,case),a,b,epsabs=1.e-13)[0]/delta
        u,w=leggauss(32)
        check=np.array([records(a+(y+1)*delta/2,case) for y in u])
        assert max(abs(w@check/2-avg))<1.e-10
        for loc,v in (("a",A),("b",B),("scan",avg)):
            assert abs(v.sum()-1)<1.e-10 and min(v)>-1.e-10
            rr.append(dict(case=case,location=loc,blank=v[0],left=v[1],right=v[2],both=v[3]))
        rise=vec@(B-A)
        err=same@avg
        witness=2*slope*rise-slope**2-penalty*err
        rows.append(dict(case=case,rise=rise,same=err,
                    k_lower=rise**2/(2*delta**2*err) if err>0 else "inf",score=witness))
    save("softturn-record",rr)
    save("softturn-score",rows)
    S=min(r["score"] for r in rows if r["case"] in ("one","mix"))
    bias=.002*(4*slope+penalty)
    gap=S/2-bias
    assert gap>0.
    scale=2*(2*slope)**2+penalty**2
    out=[]
    for n in (1500,3000,4500,6000,9000):
        out.append(dict(n=n,total=3*n,bias=bias,threshold=S/2,gap=gap,
                        either_error=exp(-2*n*gap**2/scale)))
    save("softturn-test",out)


if __name__=="__main__":
    speed()
    simulate()
    experiment()
