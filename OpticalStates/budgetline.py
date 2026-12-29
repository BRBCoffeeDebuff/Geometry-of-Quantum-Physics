"""40A. Optimize joint signal and vacuum on the local cubic photon."""
import numpy as np
from math import pi,sqrt,log,exp
from scipy.optimize import brentq
from scipy.special import roots_legendre,loggamma
from scipy.stats import binom
from common import save
from retune import run_pair,number_check,weight,hyper

const=1/(256*pi**6)


def profile(x,L,a):
    # real axis or shifted by i*pi, with the analytic logarithm in the strip
    if np.iscomplexobj(x):
        return (1+np.exp(a*(L-x)))**(-1/a)
    return np.exp(-np.logaddexp(0.,a*(L-x))/a)


class Gate:
    def __init__(self,width=2.,order=18,stop=144,independent=False):
        nodes,weights=roots_legendre(order)
        j=np.arange(0,stop,width)
        t=((nodes[None,:]+1)*width/2+j[:,None]).ravel()
        w=np.tile(weights*width/2,len(j))
        # x = 2 pi times stretched frequency
        if independent:
            x=np.r_[t,-t]
            self.w=np.tile(w,2)/(2*pi)
            k=x/(2*pi)
            H=np.exp(2*np.real(loggamma(2+1j*k)))/6
            self.v=72*H**2*weight(k)*self.w
        else:
            v=w*t**3*(1+(t/(2*pi))**2)**2*np.exp(-t)/(2*pi**2*(-np.expm1(-t))**3)
            x=np.r_[-t,t]
            self.v=np.r_[v*np.exp(-t),v]
            self.w=np.tile(w,2)/(2*pi)
        self.x=x
        self.q=np.exp(-x)
        self.rev=np.roll(self.v,len(t))
        self.norm=self.v.sum()

    def turn(self,d,a):
        def eq(L):
            f=profile(self.x,L,a)
            return (self.rev@f**2)/(self.v@f**2)-d
        return brentq(eq,-16.,-log(d)+28.,xtol=1e-13,rtol=1e-15)

    def freq(self,L,a,z,A):
        if a==1:
            return ""
        k=self.x/(2*pi)
        F=hyper(k)*(profile(self.x,L,a)-z*profile(-self.x,L,a))
        h=k+.5j
        P=hyper(h)*(profile(h*2*pi,L,a)-z*profile(-h*2*pi,L,a))
        return 144*(self.w@(abs(k*F)**2+abs(h*P)**2))/A

    def eval(self,d,a):
        L=self.turn(d,a)
        f=profile(self.x,L,a)
        g=profile(-self.x,L,a)
        A0=self.v@(f*f)
        B0=self.v@(g*g)
        S=self.v@(f*g)
        z=2*S/(A0+B0+sqrt((A0+B0)**2-4*S*S))
        P=f-z*g
        Q=g-z*f
        A=self.v@(P*P)
        B=self.v@(Q*Q)
        u=(self.v@P)**2/A
        v=(self.v@Q)**2/B
        rho=B/A
        assert rho<=d*(1+1e-10)
        dark=rho*(1-rho)
        y=(1-rho)**2*u
        h=(1-rho)**2*2*rho*v
        rest=1-u-v
        assert min(u,v,rest)>-1e-10
        p=y+h+dark*rest
        J=(1-rho)*y
        err=(rho*y+h+dark*rest)/p
        e=self.freq(L,a,z,A)
        assert abs(self.v@(P*Q))/sqrt(A*B)<1.e-10
        return dict(d=d,a=a,L=L,rho=rho,p=p,dark=dark,joint=J,error=err,plus=u,minus=v,
                    outside=rest,cost=e,asymptote=const*d*log(1/d)**8,alpha=z,A=A)

    def upper(self,d):
        L=self.turn(d,1.)
        f=profile(self.x,L,1.)
        a=self.v@(f*f)
        dual=(1+exp(L)*d)*(self.v@f)
        check=(self.v@f)**2/a
        assert abs(dual/check-1)<1.e-10
        return dual


def scan(g,d):
    upper=g.upper(d)
    rows=[]
    for a in [1.,.75,.5,.25,.125]:
        v=g.eval(d,a)
        assert 0<v["joint"]<=upper*(1+1e-11)
        p,b,e,res=number_check(v)
        assert max(abs(b/v["dark"]-1),abs(p/v["p"]-1),abs(e/v["error"]-1),res)<1e-8
        v.update(upper=upper,eff=v["joint"]/upper,
                 scaled=v["joint"]/v["asymptote"],
                 price=v["cost"]*pi/(2*log(1/d)) if a<1. else "")
        rows.append(v)
    return rows


def compare(d):
    k=brentq(lambda k:run_pair(k)["rho"]-d,1.,23.,xtol=1.e-13)
    v=run_pair(k)
    return dict(d=d,K=k,p=v["p"],dark=v["d"],error=v["error"],joint=v["p"]*(1-v["error"]),
                cost=v["energy"])


def grid(src):
    out=[]
    for step,n,stop in [(8.,6,104),(8.,6,160),(8.,14,160),(4.,30,160)]:
        g=Gate(step,n,stop,True)
        for d,rows in src.items():
            a=g.upper(d)
            y=g.eval(d,.5)
            ref=rows[2]
            dif=max(abs(y[k]/ref[k]-1) for k in ["p","dark","joint","error","plus","cost"])
            up=abs(a/ref["upper"]-1)
            out.append(dict(d=d,width=step,nodes=n,end=stop,relative=dif,upper_error=up,
                           norm_error=abs(1-g.norm)))
            if n==30:
                assert max(dif,up)<1e-8 and abs(g.norm-1)<1e-10
    save("budgetline-grid",out)


def actual(ref):
    # Direct time derivative of the inverse transform, no contour shift.
    L,z,A=ref["L"],ref["alpha"],ref["A"]
    out=[]
    for step,m in [(.08,2048),(.04,4096),(.02,8192),(.01,16384)]:
        k=np.fft.fftfreq(m,d=1/(step*m))
        s=np.fft.fftfreq(m,d=step/(2*pi))
        h=hyper(k)*(profile(2*pi*k,L,.5)-z*profile(-2*pi*k,L,.5))
        deriv=np.fft.fft(-1j*k*h)*step/(2*pi)
        for end in (10,16,22,26):
            take=abs(s)<end
            cost=72/A*4*pi*np.sum((1+np.cosh(s[take]))*abs(deriv[take])**2)*2*pi/(step*m)
            out.append(dict(step=step,levels=m,end=end,cost=cost,relative=abs(cost/ref["cost"]-1)))
    save("budgetline-time",out)
    assert out[-1]["relative"]<1e-8


if __name__=="__main__":
    g=Gate()
    src={10.**(-i):scan(g,10.**(-i)) for i in (2,4,6,8,16,24,32)}
    save("budgetline-data",sum(src.values(),[]))
    save("budgetline-carrier",[compare(d) for d in src])
    grid(src)
    actual(src[1.e-4][2])
    from budgetline_cert import enclose,test
    enclose()
    test()
    curve=[]
    for d in np.logspace(-2,-32,61):
        u=g.upper(d)
        v=g.eval(d,.5)
        c=compare(d)
        curve.append(dict(d=d,upper=u,smooth=v["joint"],carrier=c["joint"],
            smooth_cost=v["cost"],carrier_cost=c["cost"],asymptote=v["asymptote"]))
    save("budgetline-curve",curve)
    d=1.e-4
    ref=compare(d)
    a=brentq(lambda a:g.eval(d,a)["cost"]-ref["cost"],.25,.5)
    v=g.eval(d,a)
    save("budgetline-same",[dict(d=d,old=ref["joint"],new=v["joint"],
          cost_old=ref["cost"],cost_new=v["cost"],a=a,ratio=v["joint"]/ref["joint"])])
