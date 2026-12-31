"""44X. The final-exit criterion and explicit short circuits."""
from math import pi,sqrt,exp,sin,cos,acos,asin
import numpy as np
from scipy.optimize import linprog
from common import save


def limits(x,b,e):
    a=2*asin(sqrt(e))
    low=np.maximum(0.,pi-a-b*(1-x))
    high=np.minimum(pi,a+b*(1+x))
    return (1+np.cos(high))/2,(1+np.cos(low))/2


def angles(n,b,e):
    x=np.linspace(-1.,1.,n+1)
    c=np.isclose(x,-.5).astype(float)
    assert c.sum()==1
    a=2*asin(sqrt(e))
    D=np.diff(np.eye(n+1),axis=0)
    bounds=[(0,a)]+[(0,pi)]*(n-1)+[(pi-a,pi)]
    def solve(sign):
        fit=linprog(sign*c,A_ub=np.vstack((D,-D)),b_ub=(2*b/n)*np.ones(2*n),
                    bounds=bounds,method="highs")
        assert fit.success
        return sign*fit.fun
    return (1+cos(solve(-1)))/2,(1+cos(solve(1)))/2


def sweep():
    x=np.linspace(-1,1,2001)
    rows=[]
    for e in (0.,1e-5,.001):
        for b in [pi/2,pi/2+.01,pi/2+.1]:
            lo,hi=limits(-.5,b,e)
            for n in (4,16,64,256):
                l,h=angles(n,b,e)
                assert max(abs(l-lo),abs(h-hi))<1e-7
                rows.append(dict(n=n,e=e,B=b,min_lp=l,max_lp=h,lower=lo,upper=hi))
    save("lastwave-lp",rows)
    b=pi/2+.01
    e=.00001
    lo,hi=limits(x,b,e)
    p=.5*(1-np.sin(pi*x/2))
    r=.5-x/(1+x*x)
    save("lastwave-data",[dict(x=t,p=q,lo=l,hi=h,resonant=y)
                           for t,q,l,h,y in zip(x,p,lo,hi,r)])
    upper=limits(-.5,b,e)[1]
    gap=(.9-upper)/2-.005
    save("lastwave-test",[dict(n=n,upper=upper,decision=(.9+upper)/2,gap=gap,tail=exp(-2*n*gap*gap))
                           for n in (10000,20000,30000)])


def tail():
    rows=[]
    for eps in (.1,.03,.01,.003,.001,.0003,.0001,.00003,.00001):
        def p(x):
            y=x+.5
            f=np.exp(1j*(x+1)*pi/2)*(y-1j*eps)/(y+1j*eps)
            return abs((1+f)/2)**2
        rows.append(dict(width=eps,tail_energy=eps,tail_norm=sqrt(2),
                         left_bad=1-p(-1),right_bad=p(1),p=p(-.5)))
    save("lastwave-tail",rows)
    gate=[]
    for b in (.2,.5,pi/2,3.,5.,10.):
        x=np.linspace(-4,4,20001)
        q=1-2*(1-np.exp((-1+1j*x)*b))/(1-1j*x)
        gate.append(dict(gate=b,peak_power=max((1+abs(q)**2)/2),
                         discarded_l1=sqrt(2)*exp(-b),discarded_l2_squared=exp(-2*b)))
    save("lastwave-gate",gate)


def circuits():
    rows=[]
    for n in (65,513,4097):
        rng=np.random.default_rng(4424)
        x=np.linspace(-1,1,n)
        for tag in ("shortest","loss","phaseoffset","bypass","extra","cascade"):
            e=.00001
            a=2*asin(sqrt(e))
            d=pi/2
            offset=0.
            if tag=="phaseoffset":
                offset=-a
            if tag=="bypass":
                d=pi/2-a
                offset=a
            if tag=="extra":
                d+=.01
                offset=-.01
            h=np.ones((n,2),complex)/sqrt(2)
            h[:,1]*=np.exp(1j*(d*(1+x)+offset))
            h=h@np.array([[1.,1.],[1.,-1.]])/sqrt(2)
            if tag=="loss":
                h*=sqrt(1-e)
            if tag=="cascade":
                for delay in (.007,.01,.003):
                    v=rng.normal(size=2)+1j*rng.normal(size=2)
                    v/=np.linalg.norm(v)
                    h+=(np.exp(1j*x*delay)-1)[:,None]*(h@v.conj())[:,None]*v[None,:]
                    d+=delay
            p=abs(h[:,0])**2
            leak=max(e,1-p[0],p[-1])
            low,high=limits(x,d,leak)
            excess=max(0,max(low-p),max(p-high))
            assert excess<1e-7
            ang=2*np.arccos(np.sqrt(np.clip(p,0,1)))
            rows.append(dict(case=tag,n=n,duration=d,endpoint=leak,
                             violation=excess,max_slope=np.max(abs(np.diff(ang)))*(n-1)/2,
                             held=p[(n-1)//4],power=max((abs(h)**2).sum(axis=1))))
    save("lastwave-circuits",rows)


if __name__=="__main__":
    sweep()
    tail()
    circuits()
