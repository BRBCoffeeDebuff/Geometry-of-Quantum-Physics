"""44Q. Endpoint calibration and entropy of a covariant hemisphere record."""
from math import acos,asin,cos,exp,log,log2,pi,sin,sqrt
import numpy as np
from scipy.integrate import quad
from common import save

def quad1(f,x,y):
    return quad(f,x,y,epsabs=2e-11,epsrel=2e-11,limit=200)[0] if y-x>1e-14 else 0.


def g(z,a):
    return 2*z if z<a else 1+a


def direct(t,a):
    if t>pi/2:
        return 1-direct(pi-t,a)
    if t<=0:
        return 0.
    s=sin(t)
    def miss(z):
        k=z*cos(t)/(s*sqrt(1-z*z))
        return g(z,a)*acos(min(1.,k))/pi
    return quad1(miss,0,min(s,a))+quad1(miss,a,s)


def slope(t,a):
    s=sin(t)
    if s<=a or s==0:
        return s/2
    return (s*s*asin(a/s)+sqrt(s*s-a*a))/(pi*s)


def integral(t,a):
    if t>pi/2:
        return 1-integral(pi-t,a)
    u=asin(a)
    return quad1(lambda x:slope(x,a),0,min(u,t))+quad1(lambda x:slope(x,a),u,t)


def entropy(a):
    return 1+((a*a*(log(2*a)-.5) if a else 0)+(1-a*a)*log(1+a))/log(2)


def inverse(a,w):
    # Second Abel integral after t=w sin^2(u) removes the terminal singularity.
    def val(u):
        s=sqrt(w)*sin(u)
        return 4*s*s*slope(asin(s),a)
    h=asin(min(1.,a/sqrt(w)))
    observed=quad1(val,0,h)+quad1(val,h,pi/2)
    target=4*min(sqrt(w),a)**3/3+max(0,w-a*a)*(1+a)
    assert abs(observed-target)<1e-7
    return dict(a=a,w=w,observed=observed,target=target,error=abs(observed-target))


def kl(x,y):
    return x*log2(x/y)+(1-x)*log2((1-x)/(1-y))


def sample(rng,a,size):
    u=rng.random(size)
    z=np.where(u<a*a,np.sqrt(u),(u+a)/(1+a))
    v=np.sqrt(1-z*z)*np.cos(rng.uniform(0,2*pi,size))
    info=np.log2(2*np.where(z<a,2*z,1+a))
    for t in [pi/24,pi/12,pi/3,pi/2,pi*11/12]:
        yes=(z*cos(t)+v*sin(t)>0).mean()
        q=1-direct(t,a)
        yield dict(a=a,trials=size,deg=round(t*180/pi,6),q=q,sample=yes,se=sqrt(q*(1-q)/size),
                   mean_info=info.mean(),se_info=info.std(ddof=1)/sqrt(size))


def main():
    rng=np.random.default_rng(4417)
    data=[]
    costs=[]
    inv=[]
    sampling=[]
    for k in [0,192,96,48,24,12,8,6,4,3,2]:
        d=pi/k if k else 0
        a=sin(d)
        floor=1.
        if k>=2:
            for j in range(k,max(2*k,32)+1):
                floor=max(floor,1+kl(sin(pi/(2*j))**2,1/j))
        actual=entropy(a)
        def rel(z):
            return g(z,a)*log2(2*g(z,a))
        ref=quad1(rel,0,a)+quad1(rel,a,1)
        assert abs(actual-ref)<1e-7 and actual+1e-7>=floor
        costs.append(dict(k=k,deg=180*d/pi,a=a,info=actual,reference=ref,floor=floor,heldout=1-direct(pi/3,a)))
        for w in [.0007,.01,.05,.25,.8,.99]:
            inv.append(inverse(a,w))
        if k in [0,2,12,24,6]:
            for deg in range(181):
                t=deg*pi/180
                f=direct(t,a)
                h=integral(t,a)
                assert abs(f-h)<1e-7
                if t<=d or t>=pi-d:
                    assert abs(f-sin(t/2)**2)<1e-7
                data.append(dict(k=k,deg=deg,miss=f,check=h,error=abs(f-h),
                                 angle=2*asin(sqrt(max(0.,min(1.,f)))),ideal=sin(t/2)**2))
            for size in [5000,50000,500000]:
                sampling.extend(sample(rng,a,size))
    save("endbands-data",data)
    save("endbands-cost",costs)
    save("endbands-abel",inv)
    save("endbands-sampling",sampling)
    q=1-direct(pi/3,sin(pi/12))
    threshold=(q+.75)/2
    margin=.75-threshold-.005
    save("endbands-test",[dict(n=n,alternative=q,ideal=.75,threshold=threshold,margin=margin,
                               tail=exp(-2*n*margin**2)) for n in [5000,10000]])


if __name__=="__main__":
    main()
