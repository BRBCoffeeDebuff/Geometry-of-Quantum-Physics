"""Discrete scale comparisons on complete action-normalized spectra."""
from math import exp,pi,cos,log,log2,sin,ceil,sqrt
import numpy as np
from scipy.integrate import quad
from common import save


def predicted(width,k,d):
    return 1+.25*exp(-.5*(2*pi*k*width)**2)*cos(2*pi*k*d)


def evaluation():
    rows=[]
    grid=[]
    for k in (1,53):
        for width in (.0015,.01,.07):
            for d in (0.,1/106,1.,log2(3.)):
                F=predicted(width,k,d)
                def f(t):
                    return np.exp(-.5*t*t)*(1+.25*np.cos(2*pi*k*(d+width*t)))/sqrt(2*pi)
                val=quad(f,-10,10,epsabs=1e-12,epsrel=1e-12,limit=600)[0]
                assert abs(F-val)<1e-8
                rows.append(dict(k=k,width=width,octaves=d,scale=2**d,
                        cost=F,quadrature=val,error=abs(F-val),p=exp(-F),
                        reference=exp(-1)))
                for m in (4,8,16,32,64,128,256,512,1024):
                    u=-10+(np.arange(m)+.5)*20/m
                    value=np.mean(f(u))*20
                    grid.append(dict(k=k,width=width,d=d,m=m,grid=value,error=abs(value-F)))
                assert abs(F-value)<1e-8
    save("boost-data",rows)
    save("boost-grid",grid)
    diff=exp(-predicted(.0015,53,1/106))-exp(-predicted(.0015,53,0))
    tol=diff/4-.005
    n=ceil(log(400)/(2*tol**2))
    save("boost-test",[dict(gap=diff,threshold=diff/2,bias=.005,tol=tol,
                  n=n,launches=2*n,risk=4*exp(-2*n*tol**2))])


def near():
    rows=[]
    smallest=1.
    for k in range(1,100001):
        x=k*log2(3)
        err=abs(x-round(x))
        if err<smallest:
            smallest=err
            rows.append(dict(k=k,cycles=round(x),error=err,
                      max_change=.5*abs(sin(pi*err)),peak_to_trough=.5,
                      scale=2**(.5/k),width=.0015*53/k))
    save("boost-approx",rows)
    rows=[]
    for d in np.linspace(0,2/53,401):
        rows.append(dict(octaves=d,scale=2**d,
                    fine=exp(-predicted(.0015,53,d)),medium=exp(-predicted(.01,53,d)),
                    broad=exp(-predicted(.07,53,d)),slow=exp(-predicted(.0015,1,d))))
    save("boost-scan",rows)


if __name__=="__main__":
    evaluation()
    near()
