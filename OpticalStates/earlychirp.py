"""42D. An early chirp and a later tone. Bounds for the positive-frequency correction."""
from math import sqrt,pi,exp,log,ceil
from functools import lru_cache
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import solve_ivp
from scipy.optimize import minimize
from common import save
from spread import lower

C=2/sqrt(3)
CASES=["chirp","flat","reverse"]


def pulse(s):
    return C*(1+np.cos(4*pi*s))


@lru_cache(None)
def grid(n):
    return roots_legendre(n)


def order(L):
    return int(48+np.ceil(L*.52))


def response(L,pitch,b,t,name,n):
    # pitch is offset divided by Lambda. Remove carrier globally.
    u,w=grid(n)
    chi=float(name=="chirp")
    high=.5
    if name=="reverse":
        chi,high=0.,-.5
    s=u/4
    r=(t-.25)/2
    v=r*(u+1)-.25
    A=np.sum((w/4)*pulse(s)*np.exp(-b*(t+.5-s)+1j*L*((pitch-high)*s-.5*chi*s*s)))
    B=np.sum((w*r)*pulse(v)*np.exp(-b*(t-.5-v)+1j*L*((pitch+high)*v-.5*(name=="reverse")*v*v)))
    return 2*b*sqrt(2)*A*B


def drive(L,pitch,b,t,name,tol):
    # Integrate two independently driven, damped cavities in the rotating frame.
    terms=[]
    for i in range(2):
        high=(.5 if name!="reverse" else -.5)*(-1)**i
        chirp=(i==0 and name=="chirp") or (i==1 and name=="reverse")
        def rhs(s,y):
            return -b*y+sqrt(2*b)*pulse(s)*np.exp(1j*L*((pitch-high)*s-.5*chirp*s*s))
        ode=solve_ivp(rhs,(-.25,.25 if i==0 else t-.5),[0j],method="DOP853",
                      rtol=tol,atol=tol*.02)
        assert ode.success
        terms.append(ode.y[0,-1])
    return sqrt(2)*terms[0]*terms[1]*exp(-b*(t+.25))


def error_cap(L):
    return 4*1300/(sqrt(10*pi)*(3.5*L)**2.5)


def settings(L,name,n):
    def neg(x):
        pitch,b,t=x
        return -L**3*abs(response(L,pitch,b,t,name,n))**2
    winner=None
    # Candidate settings only. No claim of global numerical optimization.
    for target in (.5,-.5,.35,.65):
        hit=minimize(neg,(target,.9,.5),method="Nelder-Mead",
                     bounds=[(-1.,1.),(.02,12.),(.25,.75)],
                     options={"xatol":1.e-9,"fatol":1.e-12,"maxiter":230})
        if winner is None or hit.fun<winner.fun:
            winner=hit
    return winner.x,-winner.fun/L**3


def products():
    rows=[]
    conv=[]
    controls=[]
    for L in (32,64,128,256,512,1024,2048,4096):
        e=error_cap(L)
        for name in CASES:
            n=order(L)
            target=-.5 if name=="reverse" else .5
            h=response(L,target,.5,.5,name,n)
            if L<=1024:
                pars,prob=settings(L,name,n)
                delta=abs(sqrt(prob)-abs(response(L,*pars,name,n*2)))
                assert delta<1.e-7
                controls.append(dict(L=L,case=name,pitch=pars[0],decay=pars[1],stop=pars[2],
                            probability=prob,scaled=L**3*prob,refinement=delta))
            rows.append(dict(L=L,case=name,reference=abs(h)**2,correction=e,
                             low=max(0.,abs(h)-e)**2,high=(abs(h)+e)**2,
                             scaled=L**3*abs(h)**2,second=L**2*abs(h)**2,
                             floor=lower(1.,L)))
            for m in [n//4,n//2,n,2*n]:
                y=response(L,target,.5,.5,name,m)
                conv.append(dict(L=L,case=name,n=m,method="quadrature",
                                 tol="",error=abs(h-y),probability=abs(y)**2))
                if m==2*n:
                    assert abs(h-y)<1.e-7
            if L in (64,256,1024):
                for tol in (1.e-6,1.e-10):
                    y=drive(L,target,.5,.5,name,tol)
                    conv.append(dict(L=L,case=name,n="",method="ode",tol=tol,
                                     error=abs(h-y),probability=abs(y)**2))
                    if tol<1.e-7:
                        assert abs(h-y)<1.e-7
    save("earlychirp-data",rows)
    save("earlychirp-retune",controls)
    save("earlychirp-grid",conv)


def clip_check():
    # Spectral integrals in a finite subset of the modified tail. The proof
    # bounds the entire semi-infinite tail independently.
    rows=[]
    for L in [32,64,128,256]:
        for n in [48,144,220]:
            t,w=grid(n)
            x=(10*t-14.)*L
            nodes,weights=grid(int(7*L)+60)
            s=nodes/4
            M=np.exp(1j*x[:,None]*s)*weights*pulse(s)/4/sqrt(2*pi)
            h=M@np.exp(-1j*L*(s+s*s)/2)
            k=M@np.exp(1j*L*s/2)
            estimate=10*L*max(w@(abs(h)**2),w@(abs(k)**2))
            tau=error_cap(L)/4
            assert estimate<tau*tau
            rows.append(dict(L=L,n=n,partial_tail=estimate,tail_bound=tau**2,
                 time_cap=(.75+1/(4*L))/(1-2*tau),
                 frequency_ratio=sqrt(16*pi*pi/3+(9/16)*L*L)/L/(1-2*tau)))
    save("earlychirp-tail",rows)


def decision():
    L=256
    p=abs(response(L,.5,.5,.5,"chirp",order(L)))
    d=error_cap(L)+1.e-7
    high=(p+d)**2
    low=max(0,p-d)**2
    g=.7*.6/2*.999**2
    save("earlychirp-test",[dict(L=L,ideal=p*p,low=low,high=high,
                    low_score=g*low,high_score=g*high,bias=.00001,
                    margin_optimistic=g*high/2-.00001)])


if __name__=="__main__":
    products()
    clip_check()
    decision()
