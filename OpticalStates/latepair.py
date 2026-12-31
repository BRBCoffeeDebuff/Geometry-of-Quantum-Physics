"""51M. Test a moving pair using one common time anchor."""
from math import exp,log,sqrt,atan,pi,ceil,log1p
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq,minimize
from common import save


def invert(C):
    a=exp(-C)
    return .5*a/(1+sqrt(-np.expm1(-C)))


def solve(B,r,n=0):
    # d = 1, u = 2|x|/r. Return uniform mean error of the relaxed optimum.
    if B==0:
        return .5,0.
    if n:
        u=(np.arange(n)+.5)/n
        mean=lambda f:np.mean(f(u))
    else:
        mean=lambda f:quad(f,0,1,epsabs=2e-14,epsrel=1e-12)[0]
    w=lambda u:4/(1+r*u)**2
    def E(a,u):
        z=exp(a)*w(u)
        return 2*z/(1+2*z+np.hypot(1,2*z))
    def residual(a):
        def cost(u):
            e=E(a,u)
            return -w(u)*np.log(4*e*(1-e))
        return r*mean(cost)-2*pi*B
    a=brentq(residual,-500,30,xtol=1.e-13)
    return mean(lambda u:E(a,u)),exp(a)


def discrete(B,r,n):
    w=4/(1+r*(np.arange(n)+.5)/n)**2
    cap=2*pi*B/r
    def cost(y):
        return w@(y-np.log(2-np.exp(-y)))/n
    def jac(y):
        return w*(1-np.exp(-y)/(2-np.exp(-y)))/n
    con=dict(type="ineq",fun=lambda y:cap-cost(y),jac=lambda y:-jac(y))
    obj=lambda y:np.exp(-y).mean()/2
    start=np.full(n,cap/w.mean())
    scale=obj(start)
    res=minimize(lambda y:obj(y)/scale,start,jac=lambda y:-np.exp(-y)/(2*n*scale),
                 method="SLSQP",bounds=[(0,None)]*n,constraints=con,
                 options={"ftol":2.e-12,"maxiter":500})
    assert res.success and abs(cost(res.x)-cap)<1.e-8
    return obj(res.x)


def one(B,r):
    W=4*r/(1+r)
    flat=invert(2*pi*B*(1+r)**2/(4*r))
    weighted=invert(2*pi*B/W)/(1+r)
    opt,lag=solve(B,r)
    cont=.5 if B==0 else atan(1/B)/pi
    # Frequencies 0 and 2B, interval centered on maximal separation for this readout.
    def error(x):
        p=[]
        for t in [x-.5,x+.5]:
            state=np.array([1.,1j*np.exp(-2j*B*t)])/sqrt(2)
            p.append(abs(np.array([[1,1],[1,-1]])@state)**2/2)
        return np.minimum(*p).sum()/2
    points=[pi*(k+.5)/(2*B) for k in range(8)] if B else []
    late=quad(error,0,r/2,points=[z for z in points if z<r/2])[0]*2/r
    early=(1-abs(np.sin(B)))/2
    assert max(flat,weighted)<=opt+1.e-10 and opt<=min(late,cont)+1.e-10
    assert early<=late+1.e-12
    if B==pi/2 and r==1:
        assert abs(late-(.5-1/pi))<1.e-12
    return dict(B=B,r=r,flat=flat,weighted=weighted,relaxed=opt,lagrange=lag,
                continuous=cont,late=late,early=early,
                zero_95=ceil(log(.05)/log1p(-opt)))


def main():
    rows=[one(B,r) for B in [0.,.05,.3,.8,1.,pi/2,2.3,3.] for r in [.125,.37,.6,1.]]
    save("latepair-data",rows)
    grid=[]
    for B,r in [(pi/2,1.),(.8,.37),(2.3,.37)]:
        val=solve(B,r)[0]
        for n in [8,16,32,128,512,2048]:
            mid=solve(B,r,n)[0]
            other=discrete(B,r,n) if n<=32 else None
            if other is not None:
                assert abs(other-mid)<1.e-8
            if n==2048:
                assert abs(mid-val)<1.e-8
            grid.append(dict(B=B,r=r,n=n,dual=mid,primal=other,quad=val,bias=mid-val))
    save("latepair-mesh",grid)
    curve=[one(B,1.) for B in np.linspace(0,2.8,113)]
    save("latepair-curve",curve)
    print(rows[23],max(abs(x["primal"]-x["dual"]) for x in grid if x["primal"] is not None))


if __name__=="__main__":
    main()
