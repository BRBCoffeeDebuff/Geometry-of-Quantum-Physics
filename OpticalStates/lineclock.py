"""44W. Continuous pole factorization, independent Cayley charts and cavity ODE."""
from math import pi,exp,sqrt,isqrt
from fractions import Fraction as F
import numpy as np
from scipy.optimize import minimize
from scipy.integrate import solve_ivp
from fastring import spectral_design,realize,offdiag
from common import save


def design(x,w):
    # x is detuning in units of Omega. All frequencies here are real.
    num=np.array([np.poly(np.delete(x,j))*np.sqrt(w[j]) for j in range(len(x))])
    roots=np.roots(sum(np.convolve(h,h) for h in num))
    q=np.poly(roots[roots.imag<0])*sqrt(sum(w))
    assert len(q)==len(x)
    phase=np.polyval(q,x)/np.array([np.polyval(h,t) for h,t in zip(num,x)])
    def response(y):
        return np.array([a*np.polyval(h,y) for h,a in zip(num,phase)])/np.polyval(q,y)
    d=-np.imag(np.polyval(np.polyder(q),x)/np.polyval(q,x))
    return response,d


def cayley(label,x,w):
    vals=[]
    y=np.linspace(-1.427,1.428,137)
    f,d=design(x,w)
    for g in [.37,1.,3.2]:
        def z(t):
            return (t-1j*g)/(t+1j*g)
        s=z(x)
        wt=2*g/(x*x+g*g)
        _,steps,a,_=spectral_design(s,w*wt,8192)
        K=offdiag(s)+np.diag(steps)
        circuit,iso,rho=realize(s,K)
        h=np.array([circuit(u) for u in z(y)]).T
        err=np.max(np.abs(h-f(y)))
        cost=w@d
        diff=max(abs(steps*wt-d))
        assert max(err,diff,iso)<1e-7
        vals.append(dict(case=label,N=len(x),scale=g,cost=cost,delay_error=diff,
                         amplitude_error=err,coupler=iso,loop=rho))
    return vals


def step(x,tend,resolution):
    # Rotating frame. Drive 1 from an empty cavity. Numerically integrate the mode.
    def rhs(t,v):
        return (1j*x-1)*v+sqrt(2.)
    s=solve_ivp(rhs,(0,tend),np.array([0j]),rtol=1e-11,atol=1e-13,
                max_step=1/resolution,method="RK45")
    a=s.y[0,-1]
    reflected=1-sqrt(2.)*a
    power=abs((1-1j*reflected)/2)**2
    return dict(x=x,duration=tend,steps_per_unit=resolution,steps=len(s.t)-1,p=power,
                stored=abs(a)**2/2,p_error=power-(.5-x/(1+x*x)),
                time_error=abs(a)**2/2-1/(1+x*x))


def cost(x):
    return sum(design(x,np.ones(len(x)))[1])


def comparison():
    rows=[]
    for n in range(2,6):
        base=np.linspace(-1.,1.,n)
        def nodes(y):
            v=np.exp(np.r_[y,0.])
            return np.r_[-1.,-1.+2*np.cumsum(v)/v.sum()]
        if n==2:
            best=base
        else:
            fit=minimize(lambda y:cost(nodes(y)),np.zeros(n-2),method="Nelder-Mead",
                         options={"xatol":1e-9,"fatol":1e-11,"maxiter":800})
            best=nodes(fit.x)
        move=base.copy()
        if n>=3:
            move[1]+=.04
        for label,v in [("equal",base),("one_shift",move),("search",best)]:
            rows.append(dict(n=n,mode=label,settings=" ".join(f"{t:.10f}" for t in v),total=cost(v)))
    return rows


def certificate():
    rows=[]
    for a,amin in [(F(1,3),"1.1337790"),(F(7,20),"1.1366322")]:
        b=1+a*a
        c=a*a
        lo,cl=F(amin),F(isqrt(int(b*c*10**28/2)),10**14)
        hi,ch=lo+F(1,10**7),cl+F(1,10**14)
        def B(A):
            return (A*A+b/2)/2
        def sign(A,C):
            return B(A)**2-2*A*C-b*b/2+3*c
        assert cl**2<b*c/2<ch**2
        assert sign(lo,cl)<0<sign(hi,ch)
        assert lo*B(lo)>ch
        def delay(A,C,Csub,x):
            num=A*x**4+(A*B(A)-3*Csub)*x*x+B(A)*C
            power=(4*x**3-2*b*x)**2/4
            return num/power
        lower=2*sum(delay(lo,cl,ch,x) for x in (1,a))
        upper=2*sum(delay(hi,ch,cl,x) for x in (1,a))
        if a==F(1,3):
            assert lower>F("10.4878")
        else:
            assert upper<F("10.4813")
        rows.append(dict(a=str(a),Amin=amin,Amax=float(hi),Cmin=str(cl),Cmax=str(ch),
                         lower=float(lower),upper=float(upper)))
    save("lineclock-certificate",rows)


def main():
    certificate()
    charts=[]
    for name,x,w in [
            ("two",[-1.,1.],[1.,1.]),("priced",[-1.,1.],[1.,4.]),
            ("off",[-1.,-.27,1.],[1.,1.,1.]),("four",[-1.,-.4,.4,1.],[1.]*4),
            ("five",[-1.,-.42,0,.42,1.],[1.]*5)]:
        charts.extend(cayley(name,np.array(x),np.array(w)))
    save("lineclock-charts",charts)
    save("lineclock-settings",comparison())
    runs=[step(x,t,r) for x in [-1.,-.5,0.,.83,1.] for t in [1.,4.,10.,20.]
          for r in [2,32,128]]
    assert max(abs(q["p_error"]) for q in runs if q["duration"]==20)<1e-7
    save("lineclock-ode",runs)
    x=np.linspace(-2,2,801)
    f,d=design(np.array([-1.,1.]),np.ones(2))
    power=abs(f(x)[0])**2
    assert max(abs(power-(.5-x/(1+x*x))))<1e-7
    save("lineclock-data",[dict(x=t,cavity=p,path=(1-np.sin(t*pi/2))/2,
                                delay_cavity=1/(1+t*t),delay_path=pi/4) for t,p in zip(x,power)])
    save("lineclock-memory",[dict(cap=b,lower=1+exp(-2*b),simple_path_fits=int(b>=pi/2))
                          for b in [0.,.1,.5,1,pi/2,2,3,4,8]])
    p=.5*(1+1/sqrt(2))
    gap=(.9-p)/2-.005
    save("lineclock-test",[dict(n=n,p=p,threshold=(.9+p)/2,gap=gap,tail=exp(-2*n*gap**2))
                           for n in [2000,5000,10000]])


if __name__=="__main__":
    main()
