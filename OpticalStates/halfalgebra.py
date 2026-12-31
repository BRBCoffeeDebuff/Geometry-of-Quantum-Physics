"""43A. Two opposite rays, Mellin ratio and finite receiver windows."""
from math import pi,sqrt,log,ceil,asin,exp
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre,gamma
from common import save


def spectral(s,factor=1.):
    def integrals(k,cross):
        a=pi*k*factor
        v=k*exp(-(s*k)**2)
        if not cross:return v/np.tanh(a)
        return -2*v*exp(-a)/(-np.expm1(-2*a))
    return [2*s*s*quad(integrals,0,12/s,args=(b,),epsabs=2.e-12,epsrel=2.e-12)[0]
            for b in (False,True)]


def direct(s,M,n):
    # Quadrature on the actual t>0 axis with a C1 zero taper at both ends.
    nodes,wt=roots_legendre(n)
    x=np.concatenate([(nodes+1)*.5+i for i in range(-M,M)])
    taper=np.clip(M-abs(x),0.,1.)
    w=.5-.5*np.cos(pi*taper)
    dw=-np.sign(x)*pi*.5*np.sin(pi*taper)
    t=np.exp(s*x)
    weights=.5*s*t*np.tile(wt,2*M)
    h=w*np.exp(-.5*x*x)
    dh=(dw-w*x)*np.exp(-.5*x*x)/(s*t)
    delta=t[:,None]-t[None,:]
    np.fill_diagonal(delta,1.)
    slope=(h[:,None]-h[None,:])/delta
    np.fill_diagonal(slope,dh)
    ext=1/(t-exp(-M*s))+1/(exp(M*s)-t)
    V=(.5*(weights@(slope**2)@weights)+weights@(h*h*ext))/pi
    cross=-(weights*h)@(1/(t[:,None]+t[None,:])**2)@(weights*h)/pi
    return V,cross


def study():
    data=[]
    for s in (.25,.5,1.,2.):
        V,C=spectral(s)
        for M in (2,3,4,6,8):
            for n in (6,12,24,48):
                u,v=direct(s,M,n)
                data.append(dict(s=s,log_widths=M,n=n,variance=u,covariance=v,correlation=v/u,
                         target_V=V,target_C=C,error_V=u-V,error_C=v-C,
                         score=.5+asin(.8*v/u)/pi,target=.5+asin(.8*C/V)/pi))
        assert max(abs(u-V),abs(v-C))<1.e-7
    save("halfalgebra-data",data)
    ratio=[]
    for k in (.03,.1,.25,.5,1.,2.,4.):
        def mass(q):
            return abs(1j*np.exp(-pi*q/2)*gamma(1+1j*q))**2/pi
        ratio.append(dict(k=k,positive=mass(k),negative=mass(-k),logratio=log(mass(-k)/mass(k)),
                     predicted=2*pi*k,wrong=pi*k,swap=-2*pi*k))
        assert abs(ratio[-1]["logratio"]-2*pi*k)<1.e-11
    save("halfalgebra-ratio",ratio)


def decision():
    rows=[]
    samples=[]
    rng=np.random.default_rng(4301)
    for s in (.25,.5,1.,2.):
        V,C=spectral(s)
        U,D=spectral(s,.5)
        for eta in (0.,.5,.8,1.):
            rho=eta*C/V
            p=.5+asin(rho)/pi
            margin=(.5-p)/2-.005
            n=ceil(log(100)/(2*margin**2)) if margin>0 else "unresolved"
            rows.append(dict(s=s,eta=eta,rho=rho,same=p,independent=.5,wrong_sign=1-p,
                      wrong_half=.5+asin(eta*D/U)/pi,threshold=(.5+p)/2,margin=margin,trials=n))
            if s==1. and eta==.8:
                for tag,c in (("vacuum",C/V),("redraw",0.)):
                    for N in (n,32768,262144):
                        a,b,e,f=rng.normal(size=(4,N))
                        x=sqrt(eta)*a+sqrt(1-eta)*e
                        y=sqrt(eta)*(c*a+sqrt(1-c*c)*b)+sqrt(1-eta)*f
                        phat=np.mean((x>0)==(y>0))
                        target=.5+asin(eta*c)/pi
                        se=sqrt(target*(1-target)/N)
                        samples.append(dict(law=tag,n=N,seed=4301,measured=phat,target=target,
                                         se=se,z=(phat-target)/se))
    save("halfalgebra-score",rows)
    save("halfalgebra-sampling",samples)


if __name__=="__main__":
    study()
    decision()
