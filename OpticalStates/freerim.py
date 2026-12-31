"""44S. A mixed boundary value problem, checked by a separate grid minimization."""
from math import pi, sin, cos, sqrt, log, exp
import numpy as np
from scipy.special import ellipk, ellipe, ellipkinc, ellipeinc
from scipy.integrate import quad
from scipy.sparse.linalg import LinearOperator, cg
from common import save


def exact(t,radius):
    x=np.cos(t)
    a=cos(radius)
    if radius==0:
        return np.where(np.abs(x)==1,x,0.),0.
    if radius==pi/2:
        return x,.5
    m=a*a
    ratio=ellipe(m)/ellipk(m)
    phi=np.arcsin(np.clip(x/a,-1,1))
    curve=x+ratio*ellipkinc(phi,m)-ellipeinc(phi,m)
    return np.where(abs(x)>=a,x,curve),ratio-(1-m)/2


def check(radius):
    a=cos(radius)
    m=a*a
    def avg(f):
        return quad(f,0,pi/2,epsabs=1e-11,epsrel=1e-11,limit=300)[0]
    def w(t):
        return 1/sqrt(cos(t)**2+sin(radius)**2*sin(t)**2)
    c=avg(lambda t:m*sin(t)**2*w(t))/avg(w)
    flux=2*avg(lambda t:m+(1-m)*sin(t)**2-c)/pi
    x=.5
    alt=x
    if x<a:
        alt+=quad(lambda t:(m*sin(t)**2-c)*w(t),0,np.arcsin(x/a),epsabs=1e-11)[0]
    y,e=exact(pi/3,radius)
    assert abs(alt-y)<1e-7 and abs(e-flux)<1e-7
    return dict(deg=180*radius/pi,energy=e,flux=flux,yes=float((1+y)/2),
                raw=.5*(1+alt),log_scale=e*log(4/radius))


def grid(n,radius,power=1):
    # Vary every unspecified scalar value. No constraint on its range or symmetry.
    t=2*pi*np.arange(n)/n
    fixed=abs(np.cos(t))>=cos(radius)-1e-13
    free=~fixed
    x=np.where(fixed,np.cos(t),0.)
    k=np.arange(n//2+1,dtype=float)**power
    def mult(v,wt):
        return np.fft.irfft(wt*np.fft.rfft(v),n=n)
    def op(v,wt):
        tmp=np.zeros(n)
        tmp[free]=v
        return mult(tmp,wt)[free]
    def operator(wt):
        return LinearOperator((free.sum(),)*2,matvec=lambda v:op(v,wt),dtype=float)
    b=-mult(x,k)[free]
    calls=[]
    u,flag=cg(operator(k),b,M=operator(1/(1+k)),rtol=2e-12,atol=1e-12,
              maxiter=400,callback=lambda v:calls.append(1))
    assert flag==0
    x[free]=u
    dx=mult(x,k)
    energy=x@dx/n
    assert abs(x).max()<1+1e-8
    assert abs(x+np.roll(x,n//2)).max()<1e-7
    return x,energy,max(abs(dx[free])),len(calls)


def local(t,d):
    u=np.arccos(np.cos(t))
    return np.where((u<=d)|(u>=pi-d),np.cos(t),cos(d)*(pi-2*u)/(pi-2*d))


def main():
    costs=[check(d*pi/180) for d in [.01,.1,1,2,5,7.5,15,30,45,60,75,85,89,90]]
    save("freerim-energy",costs)
    rows=[]
    for degree in [7.5,15,30]:
        d=degree*pi/180
        ref=float((1+exact(pi/3,d)[0])/2)
        last=None
        for n in (192,384,768,1536,3072,6144,12288):
            x,e,res,count=grid(n,d)
            p=(1+x[n//6])/2
            rows.append(dict(deg=degree,n=n,model="disk",energy=e,residual=res,iters=count,
                             p=p,reference=ref,extrapolated="" if last is None else 2*p-last))
            last=p
        if degree==15:
            assert abs(rows[-1]["extrapolated"]-ref)<.003
        x,e,res,count=grid(3072,d,2)
        rows.append(dict(deg=degree,n=len(x),model="line",energy=e,residual=res,iters=count,
                         p=(1+x[len(x)//6])/2,reference=float((1+local(pi/3,d))/2),extrapolated=""))
    save("freerim-grid",rows)
    d=pi/12
    t=np.arange(721)*pi/720
    c,e=exact(t,d)
    h=local(t,d)
    y,_=exact(t,pi/6)
    assert np.max(np.diff(c))<1e-10
    save("freerim-data",[dict(deg=i/4,disk=.5*(1+c[i]),wide=.5*(1+y[i]),
                              line=.5*(1+h[i]),qubit=.5*(1+cos(u))) for i,u in enumerate(t)])
    p=float((1+exact(pi/3,d)[0])/2)
    gap=(.75-p)/2-.005
    assert gap>0
    save("freerim-test",[dict(n=n,p=p,threshold=(p+.75)/2,margin=gap,tail=exp(-2*n*gap**2))
                         for n in (100,500,1000,5000,10000)])


if __name__=="__main__":
    main()
