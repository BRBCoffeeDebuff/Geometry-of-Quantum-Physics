"""38R. Blank return, momentum and kinetic cost for a phase on a ring."""
from math import pi, sqrt, log, ceil, exp
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import roots_legendre
from common import save

TAU=2*pi


def mask(x,d):
    if d==0:
        return x
    return np.where(x<TAU*(1-d),x/(1-d),(TAU-x)/d)


def coeff(k,r,d):
    # Integrate on rising and falling pieces with the phase as variable.
    g=lambda a:np.exp(1j*pi*a)*np.sinc(a)
    return (1-d)*g(r-k*(1-d))+d*g(r+k*d)


def raw():
    rows=[]
    plot=[]
    trunc=[]
    accuracy=[]
    for d in (0.,.5,.1,.02):
        for r in (.5,1.,2.,3.):
            e='infinite' if d==0 and r!=round(r) else r*r if d==0 else r*r/(d*(1-d))
            p=abs(coeff(r,r,d))**2 if r==round(r) else ''
            if p!='':
                assert abs(p-(np.sinc(r*d)/(1+d))**2)<1e-13
            rows.append(dict(fall=d,progress_times_n=r,blank=abs(coeff(0,r,d))**2,
                target=p,mean='undefined' if e=='infinite' else (r if d==0 else 0.),
                kinetic=e))
            for cap in (4,16,64,256,1024,4096,16384):
                k=np.arange(-cap,cap+1)
                probs=abs(coeff(k,r,d))**2
                trunc.append(dict(fall=d,r=r,cap=cap,total=probs.sum(),mean=k@probs,
                    absolute=abs(k)@probs,second=(k*k)@probs))
            for n in (200,800,3200,12800,51200,204800,819200):
                x=np.arange(n)*TAU/n
                wave=np.exp(1j*r*mask(x,d))
                spec=np.fft.fft(wave)/n
                k=np.arange(-16,17)
                err=max(abs(spec[k]-coeff(k,r,d)))
                direct=np.mean(abs(np.roll(wave,-1)-wave)**2)*(n/TAU)**2
                accuracy.append(dict(fall=d,r=r,n=n,blank=abs(spec[0])**2,
                     amplitude_error=err,gradient=direct))
                if r in (1.,2.,3.) and n==819200:
                    assert err<1e-9
                if n==3200 and r==1:
                    for j in range(-24,10):
                        plot.append(dict(fall=d,k=j,p=abs(spec[j])**2,exact=abs(coeff(j,r,d))**2))
    save('fold-data',rows)
    save('fold-grid',accuracy)
    save('fold-trunc',trunc)
    save('fold-orders',plot)


def smooth():
    # Heat-smooth the triangle of equal slopes by its cosine series.
    rows=[]
    for sigma in [.3,.1,.03,.01,0.]:
        for m in (256,1024,4096):
            x=TAU*np.arange(m)/m
            if sigma==0:
                f=mask(x,.5)
                kinetic=4.
            else:
                k=np.arange(1,ceil(10/sigma),2)
                a=-8*np.exp(-.5*(sigma*k)**2)/(pi*k*k)
                f=pi+np.cos(np.outer(x,k))@a
                kinetic=(a*k)@(a*k)/2
            b=abs(np.exp(1j*f).mean())**2
            rows.append(dict(sigma=sigma,grid=m,kinetic=kinetic,blank_one=b,
                   blank_two=abs(np.exp(2j*f).mean())**2,span=max(f)-min(f)))
    save('fold-smooth',rows)
    # A smooth profile with a nonuniform ready density. Work in angle density dtheta.
    rows=[]
    for n in [1,2,3,11]:
        for u in [.5,.75]:
            f=lambda x:pi*(1-1.5*np.cos(x)+.5*np.cos(x)**3)
            w=lambda x:.75*np.sin(x)**3
            avg=lambda fn:quad(lambda x:w(x)*fn(x),0,pi,epsabs=1e-12)[0]
            z=complex(avg(lambda x:np.cos(n*f(x))),avg(lambda x:np.sin(n*f(x))))
            assert abs(z)<1e-10
            q=avg(lambda x:(1.5*pi*np.sin(x)**3))
            rows.append(dict(n=n,rising_mass=u,blank=abs(z)**2,
                 initial=avg(lambda x:2.25/np.tan(x)**2),
                 mean=n*(2*u-1)*q,energy_gain=n*n*avg(lambda x:(1.5*pi*np.sin(x)**3)**2)))
    save('fold-ready',rows)


def integral(x,eps):
    # Cumulative return length over one excursion. x in [0,2pi].
    h=sqrt(1-4*eps*eps)
    r=2*eps/(1+h)
    y=np.tan(x/4)
    return 2*eps/h*np.log((y+r)/(r*(1+r*y)))


def optimized():
    rows=[]
    checks=[]
    for t in (.1,.03,.01,.003,.001,.0003,.0001,.00003,.00001,.000003,.000001):
        w=lambda x:t/(np.sin(x/2)+2*t)
        # Independent simultaneous integration of W, the overlap, kinetic cost and return.
        def ode(x,y):
            p=w(x)
            a=np.exp(1j*y[0])*(1-p+p*np.exp(1j*x))
            return np.array([p,a.real-1,a.imag,1/p+1/(1-p),np.cos(x)])
        v=solve_ivp(ode,(0,TAU),np.zeros(5),method='DOP853',rtol=2e-12,atol=2e-14)
        assert v.success
        d,h,j,e,b=v.y[:,-1]/TAU
        loss=-2*h-h*h-j*j
        assert abs(b)<1e-10
        # Quadrature on a dyadic partition towards both turning points.
        knots=[0.]+sorted(pi/2**i for i in range(ceil(-np.log2(t))+1))
        for order in (4,8,16,32):
            z,weight=roots_legendre(order)
            x=np.concatenate([a+(b-a)*(1+z)/2 for a,b in zip(knots,knots[1:])])
            wx=np.concatenate([(b-a)*weight/(2*TAU) for a,b in zip(knots,knots[1:])])
            x=np.r_[x,TAU-x]
            wx=np.r_[wx,wx]
            W=integral(x,t)
            P=w(x)
            c=wx@(np.exp(1j*W)*(1-P+P*np.exp(1j*x)))
            gap=1-abs(c)**2
            cost=wx@(1/P+1/(1-P))
            checks.append(dict(eps=t,order=order,loss=gap,cost=cost,
                 loss_error=abs(loss-gap),energy_rel=abs(e-cost)/e,
                 length_error=abs(d-wx@P)))
        assert abs(loss-gap)<1e-9 and abs(e-cost)/e<1e-9 and abs(d-wx@P)<1e-9
        bound=8*(1+sqrt(1-loss))/pi**2-loss
        assert e*loss>=bound-1e-10
        simple_loss=1-(np.sinc(d)/(1+d))**2
        simple_cost=1/(d*(1-d))
        rows.append(dict(eps=t,fall=d,cost=e,loss=loss,product=e*loss,
                product_lower=bound,simple_loss=simple_loss,simple_cost=simple_cost,
                simple_product=simple_loss*simple_cost))
    save('fold-price',rows)
    save('fold-ode',checks)


def test():
    p=(np.sinc(.1)/1.1)**2
    diff=1-p
    t=diff/2-.01
    n=ceil(log(100)/(2*t*t))
    save('fold-test',[dict(skew_plus=p,shift_plus=1.,threshold=(1+p)/2,
         bias=.01,trials=n,risk=exp(-2*n*t*t))])


if __name__=='__main__':
    raw()
    smooth()
    optimized()
    test()
