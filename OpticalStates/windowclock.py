"""46X. Inference from a positive interval of real controls."""
from math import atan,pi,sqrt,log,exp
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad
from scipy.stats import binom
from common import save
from shortmask import device,d,C,optical

s=.01


def power(q,h=.0002,alpha=.005):
    if q<=2*h:
        return dict(n='',cut='',alpha='',beta='')
    for start in range(1,1000001,20000):
        ns=np.arange(start,start+20000)
        k=binom.ppf(1-alpha,ns,h).astype(int)+1
        a=binom.sf(k-1,ns,h)
        b=binom.cdf(k-1,ns,q-h)
        ind=np.flatnonzero((a<=alpha)&(b<=alpha))
        if len(ind):
            j=ind[0]
            return dict(n=ns[j],cut=k[j],alpha=a[j],beta=b[j])
    raise ArithmeticError


def clock():
    X,v,W,_=device(pi/2)
    freq=(X@C[0]-C[0,:,None]).ravel()
    part=(W*v[:,None,:]).transpose(0,2,1).reshape(-1,2)/d
    miss=lambda x:1-np.linalg.norm(np.exp(1j*x*freq)@part)**2
    data=[]
    tests=[]
    for mode in ('positive','uniform','signed','offset'):
        a,b={'positive':(0.,1.),'uniform':(0.,1.),'signed':(-1.,1.),'offset':(.07,.47)}[mode]
        A,B=atan(a/s),atan(b/s)
        theta=(B-A)/pi
        def q(u):
            return a+(b-a)*u if mode=='uniform' else s*np.tan(A+(B-A)*u)
        answer,err=quad(lambda u:miss(q(u)),0.,1.,epsabs=1.e-13,epsrel=1.e-12)
        for n in (16,64,256,1024,4096):
            m=(np.arange(n)+.5)/n
            x=q(m)
            z=np.exp(1j*x[:,None]*freq)@part
            approx=1-(abs(z)**2).sum()/n
            for i in (0,n//2,n-1):
                assert abs(optical(X,v,W,x[i],C[0])[0]-miss(x[i]))<1.e-9
            h=np.max(np.diff(q(np.arange(2*n+1)/(2*n))))
            data.append(dict(law=mode,n=n,left=a,right=b,theta=theta,miss=answer,
                             quadrature_error=err,midpoint=approx,bias=approx-answer,
                             max_angle_error=h))
        if mode=='uniform':
            diff=freq[:,None]-freq
            gram=part.conj()@part.T
            exact=1-(gram*np.sinc(diff/(2*pi))*np.exp(-.5j*diff)).sum().real
            assert abs(exact-answer)<1.e-9
        if mode in ('positive','uniform'):
            tests.append(dict(law=mode,miss=answer,limit=answer/2,**power(answer)))
    save("windowclock-data",data)
    save("windowclock-test",tests)


def analytic():
    rows=[]
    for a,b in [(0.,1.),(-1.,1.),(.07,.47)]:
        p=lambda x:s/(pi*(x*x+s*s))
        theta=(atan(b/s)-atan(a/s))/pi
        assert abs(quad(p,a,b,epsabs=1.e-13)[0]-theta)<1.e-10
        for err in (1.e-3,1.e-6,1.e-10,1.e-20):
            def outer(z):
                return 2*np.exp((np.log(z-b)-np.log(z-a))*log(err/2)/(1j*pi))
            actual=abs(outer(1j*s))
            estimate=2*(err/2)**theta
            assert abs(actual/estimate-1)<1.e-10
            assert abs(abs(outer(complex((a+b)/2)))/err-1)<1.e-9
            assert abs(abs(outer(complex(b+1)))-2)<1.e-10
            rows.append(dict(left=a,right=b,theta=theta,err=err,interior=actual,
                             theory=estimate,linear_overshoot=actual/err))
    save('windowclock-power',rows)
    rows=[]
    # Integrate in scaled real coordinates using a bounded rational test function.
    for u in (.1,1.,5.,100.):
        density=lambda y:u*(1+u)/(pi*(1+y*y)*(y*y+u*u))
        mass=2*quad(density,0,np.inf)[0]
        var=2*quad(lambda y:y*y*density(y),0,np.inf)[0]
        assert max(abs(mass-1),abs(var-u)/u)<1.e-9
        for R in (10.,1000.,100000.):
            norm=2*quad(lambda y:density(y)*(y*y+u*u)/(1+(y/R)**2),0,np.inf,
                        epsabs=1.e-12,epsrel=1.e-12)[0]
            factor=(1+u)/(1+1/R)/sqrt(norm)
            assert abs(factor/sqrt((1+1/u)/(1+1/R))-1)<1.e-9
            rows.append(dict(a=s*u,rms=s*sqrt(var),mass=mass,cut=R*s,
                             factor=factor,limit=sqrt(1+1/u)))
    save('windowclock-rms',rows)


def sign():
    P=np.diag([1.,0.])
    Q=np.full((2,2),.5)
    v=np.array([1,1j])/sqrt(2)
    rows=[]
    for end in (P,Q):
        def overlap(x,rev=False):
            left,right=(P,end) if rev else (end,P)
            return np.vdot(v,expm(.5j*x*left)@expm(.5j*x*right)@v)
        for x in (.01,.3,1.,2.,pi):
            asym=abs(overlap(x)-overlap(-x).conjugate())
            assert abs(asym-(0 if end is P else 2*np.sin(x/4)**2))<1.e-9
            reverse=abs(overlap(x)-overlap(-x,True).conjugate())
            assert reverse<1.e-9
            rows.append(dict(steps="same" if end is P else "rotated",x=x,
                             fixed_order_error=asym,reversed_error=reverse))
    save("windowclock-sign",rows)


if __name__=="__main__":
    clock()
    analytic()
    sign()
