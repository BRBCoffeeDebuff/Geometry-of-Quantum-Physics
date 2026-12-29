"""38M. Capped field amplitudes at fixed success rate and their cost."""
from math import pi,sqrt,exp,log,ceil,acos,sin,inf,erf,erfc
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import roots_legendre, ndtr
from common import save

P=1-1/sqrt(2)
RATES=(P,.1,.5,.8,.01,.99)


def density(x):
    return exp(-x*x/2)/sqrt(2*pi)


def tail(a):
    return erfc(a/sqrt(2))


def base(a):
    return (erf(a/sqrt(2))-2*a*density(a))/a**2+tail(a)


def excess(b):
    return (tail(b)+2*b*density(b))/b**2-tail(b)


def solution(p,delta=0.):
    s=1/sqrt(p)
    max_delta=excess(s)
    delta=min(delta,max_delta)
    solve=lambda f:brentq(f,1e-3,200,xtol=1e-14)
    a=solve(lambda v:base(v)-(p-delta))
    b=solve(lambda v:excess(v)-delta) if delta>0 else inf
    A=erf(a/sqrt(2))/a+tail(b)/b
    return a,b,A,A*A/p


def weighted(func,a,b):
    return 2*quad(lambda x:density(x)*func(x),a,b,epsabs=3e-14,epsrel=2e-13)[0]


def verify():
    rows=[]
    for p in RATES:
        gap=excess(1/sqrt(p))
        for r in (0.,.1,.5,.9,1.):
            a,b,A,v=solution(p,gap*r)
            assert a<=b+1e-10 and v<=1+1e-11
            b=max(b,a)
            norm=weighted(lambda x:(x/a)**2,0,a)+weighted(lambda x:1.,a,b)
            val=weighted(lambda x:x*x/a,0,a)+weighted(lambda x:x,a,b)
            tv=0.
            if np.isfinite(b):
                norm+=weighted(lambda x:(x/b)**2,b,inf)
                val+=weighted(lambda x:x*x/b,b,inf)
                tv=weighted(lambda x:(x/b)**2-1,b,inf)
            err=max(abs(tv-r*gap),abs(norm-p),abs(val-A))
            assert err<1e-10
            rows.append(dict(rate=p,tv=r*gap,part=r,a=a,b=b,overlap=A,
              one_if_signal=min(1.,v),joint_failure=max(0.,p*(1-v)),check=err))
    save('ceiling-data',rows)


def histograms():
    rows=[]
    F=solution(P)[-1]
    for extent in [3,5,8]:
        for n in [16,64,256,1024,4096]:
            # Include an overflow bin. Optimize masses by a feasible active set,
            # fixing a bin whenever its unconstrained mass exceeds the vacuum bin.
            z=np.linspace(0.,extent,n+1)
            phi=np.exp(-z*z/2)/sqrt(2*pi)
            diff=lambda t:t-np.r_[t[1:],0.]
            q=diff(2*ndtr(-z))
            t=diff(2*(ndtr(-z)+z*phi))
            r=diff(2*phi)
            fixed=np.zeros_like(q,dtype=bool)
            for it in range(n+1):
                m=q.copy()
                m[~fixed]=t[~fixed]*(P-sum(q[fixed]))/sum(t[~fixed])
                viol=m>q
                if not viol.any():
                    break
                fixed|=viol
            assert min(m)>=0 and abs(sum(m)-P)<1e-10
            upper=np.sum(np.sqrt(m*t))**2/P
            lower=(r@np.sqrt(m/q))**2/P
            assert lower<=F+1e-10 and upper>=F-1e-10
            rows.append(dict(extent=extent,bins=n,iterations=it+1,
                  lower=lower,upper=upper,gap=upper-lower,exact=F))
    save('ceiling-hist',rows)


def ramp(p,d,n):
    a,_,A,v=solution(p)
    # Fit the rate exactly, smoothing the angle over a layer of width d.
    z,w=roots_legendre(n)
    z=(1+z)/2
    def layer(t,fun):
        x=t-d*z
        alpha=2*np.arcsin(sqrt(d/(2*t)))
        return d*w@(np.exp(-x*x/2)/sqrt(2*pi)*fun(x,np.cos(alpha*z)))
    def rate(u):
        return base(u)+layer(u,lambda x,y:(y-x/u)*(y+x/u))
    t=brentq(lambda u:rate(u)-p,a,a+d,xtol=1e-14)
    assert a<=t<=a+d and abs(rate(t)-p)<1e-11
    alpha=2*np.arcsin(sqrt(d/(2*t)))
    # Remove the logarithmic endpoint singularity with x=t(1-exp(-u)).
    inner=2*quad(lambda u:density(t*(1-exp(-u)))/(t*(2-exp(-u))),0,log(t/d),
                 epsabs=3e-14,epsrel=3e-13)[0]
    outer=layer(t,lambda x,y:(alpha/d)**2)
    l2=(1/t-1/a)**2*weighted(lambda x:x*x,0,t-d)
    # Split the integral at the original contact. A single polynomial
    # rule across that kink masks the small remaining fidelity gap.
    delta=t-a
    for lo,hi in ((0.,delta/d),(delta/d,1.)):
        u=lo+(hi-lo)*z
        x=t-d*u
        residual=np.maximum(0.,(d*u-delta)/a)-2*np.sin(alpha*u/2)**2
        l2+=d*(hi-lo)*w@(np.exp(-x*x/2)/sqrt(2*pi)*residual**2)
    loss=a*l2/2
    loss+=2*delta**2*quad(lambda u:density(a+delta*u)*u*2*sin(alpha*delta*(1-u)/(2*d))**2,0,1)[0]
    fid_loss=loss*(2*A-loss)/p
    # Direct amplitude and gradient integration as a separate control.
    trial=weighted(lambda x:x*x/t,0,t-d)+layer(t,lambda x,y:x*y)+2*density(t)
    assert abs((A-trial)-loss)<1e-10
    direct=weighted(lambda x:1/((t-x)*(t+x)),0,t-d) if d>=1e-4 else None
    if direct is not None:
        assert abs(direct-inner)<1e-10
    return dict(rate=p,width=d,n=n,contact=t,mass=rate(t),one_if_signal=v-fid_loss,
                fidelity_gap=fid_loss,inner_cost=inner,layer_cost=outer,mean=inner+outer,
                predicted_slope=density(a)/(3*a))


def approach():
    rows=[]
    for p in RATES[:4]:
        for n in (20,80):
            prev=None
            for d in [.2,.1,.05,.02,.01,.005,.002,.001,.0005,.0002,.0001,
                      5e-5,2e-5,1e-5,5e-6,2e-6,1e-6]:
                t=ramp(p,d,n)
                t['observed_slope']=((t['mean']-prev['mean'])/
                     log(prev['fidelity_gap']/t['fidelity_gap'])) if prev else ''
                rows.append(t)
                prev=t
            assert abs(t['observed_slope']/t['predicted_slope']-1)<.001
    save('ceiling-ramp',rows)


def detector():
    rows=[]
    for eta in (.8,1.,.6):
        d=sqrt(1+(1/P-1)/eta)
        off=tail(d)
        floor=P*(off+2*eta*d*density(d))
        direct=weighted(lambda x:P*(1-eta+eta*x*x)-1,d,inf)
        gap=floor-off
        assert abs(gap-direct)<1e-11 and gap>.004
        m=gap/2-.002
        n=ceil(log(100)/(2*m*m))
        rows.append(dict(eta=eta,threshold=d,vacuum=off,forced=floor,difference=gap,
                    midpoint=(off+floor)/2,allowance=.002,n=n,risk=exp(-2*n*m*m)))
    save('ceiling-test',rows)


def curves():
    rows=[]
    for p in np.linspace(.04,.995,192):
        a,_,_,v=solution(p)
        rows.append(dict(p=p,cap=a,fidelity=v,tv=excess(1/sqrt(p))))
    save('ceiling-curve',rows)


if __name__=='__main__':
    verify()
    histograms()
    approach()
    detector()
    curves()
