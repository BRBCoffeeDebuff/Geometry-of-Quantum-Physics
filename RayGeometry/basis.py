"""Equal-frequency calibration and a contraction that changes bright superpositions."""
from math import sqrt,log,ceil,exp
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import factorial
from common import save


def project(z):
    a=abs(z)
    if sum(a)<=1:
        return z.copy()
    u=np.sort(a)[::-1]
    slack=(np.cumsum(u)-1)/np.arange(1,len(z)+1)
    threshold=slack[np.flatnonzero(u>slack)[-1]]
    return np.maximum(0,a-threshold)*np.exp(1j*np.angle(z))


def independent(z):
    if sum(abs(z))<=1:
        return z.copy()
    a,b=abs(z)
    p=minimize_scalar(lambda x:(a-x)**2+(b-1+x)**2,
                      bounds=(0.,1.),method="bounded",options={"xatol":1e-14})
    return np.array([p.x,1-p.x])*np.exp(1j*np.angle(z))


def design():
    rows=[]
    cut=[]
    for f in (.7,.5,1.):
        h=np.array([sqrt(f),1j*sqrt(1-f)])
        L=sum(abs(h))
        for r in (.001,.01,.05,.1,.2,.3,.4,.5,.6,.7,.75,.8,.85,.9,.95,1.):
            z=project(r*h)
            err=np.linalg.norm(z-independent(r*h))
            assert err<1e-8
            mu=np.linalg.norm(z)**2
            prob=exp(-mu)
            ideal=r*r*exp(-r*r)
            flag=mu*prob
            q=(r*L)**2
            d=sqrt(-np.expm1(-2*q)*max(L*L-1.,0.))
            guarantee=0. if q>1 else r*r*max(exp(-q)-d,0.)**2
            good=max(0.,1-(d*exp(q))**2) if q<=1 else 0.
            fidelity=abs(np.vdot(h,z))**2/mu
            assert guarantee<flag+1e-12 and good<fidelity+1e-12
            rows.append(dict(f=f,r=r,L=L,mean=mu,first=abs(z[0])**2/mu,
                     ordinary=exp(-r*r),vacuum=prob,perfect=ideal,flag=flag,lower=guarantee,
                     fidelity=fidelity,bound=good,projection_error=err))
            if r in (.1,1.):
                for m in (2,3,5,8,12,16,24):
                    n=np.arange(m)
                    psi=np.outer(z[0]**n,z[1]**n)/np.sqrt(np.outer(factorial(n),factorial(n)))
                    psi/=np.linalg.norm(psi)
                    one=np.array([psi[1,0],psi[0,1]])
                    vac=abs(psi[0,0])**2
                    vv=np.linalg.norm(one)**2
                    delta=max(abs(vac-prob),abs(vv-flag),
                               abs(abs(np.vdot(h,one))**2/vv-fidelity))
                    cut.append(dict(f=f,r=r,m=m,vac=vac,one=vv,error=delta))
                assert delta<1e-8
    save("basis-data",rows)
    save("basis-cutoff",cut)
    g=rows[15]["vacuum"]-exp(-1)
    tol=g/2-.005
    count=ceil(log(100)/(2*tol**2))
    save("basis-test",[dict(gap=g,cut=exp(-1)+g/2,tol=tol,bias=.005,n=count,
                        risk=exp(-2*count*tol**2))])


def precision():
    rows=[]
    for m in (2,3,4,8,16,32,64):
        for loss in (.01,.001):
            # Balanced directions. Choose r making the lower fidelity bound 1-loss.
            r=sqrt(np.log1p(loss/(m-1))/(2*m))
            q=r*r*m
            d=sqrt((1-exp(-2*q))*(m-1))
            prob=r*r*(exp(-q)-d)**2
            rows.append(dict(m=m,loss=loss,r=r,ideal=r*r*exp(-r*r),
                             guaranteed=prob,one_success=ceil(log(.01)/log(1-prob))))
    save("basis-precision",rows)


if __name__=="__main__":
    design()
    precision()
