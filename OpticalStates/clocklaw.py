"""51L. Time translation, analytic continuation and measured relative entropy."""
from math import sin,cos,cosh,sinh,exp,log,log1p,pi,sqrt,atan
import numpy as np
from scipy.integrate import quad
from scipy.special import rel_entr
from common import save


def integral(f,a,b):
    return quad(f,a,b,epsabs=3.e-12,epsrel=2.e-11,limit=300)[0]


def binary(v,t):
    return np.array([(1-v)/2+v*cos(t/2)**2,(1-v)/2+v*sin(t/2)**2])


def direct(v,s,tau,shift=0.):
    state=np.exp(-(tau+1j*s)*np.array([shift,shift+1.]))/sqrt(2)
    Z=np.vdot(state,state).real
    mixer=np.array([[1,1],[1,-1]])/sqrt(2)
    q=v*abs(mixer@state)**2/Z+(1-v)/2
    return q,Z


def audit(v,tau):
    # Sum periodic copies of the Cauchy kernel analytically. Two endpoints
    # can have integrable divergences at unit visibility.
    q,Z=direct(v,0.,tau)
    assert abs(q-binary(v/cosh(tau),0.)).max()<1.e-11
    qs,zs=direct(v,0.,tau,2.)
    assert abs(q-qs).max()<1.e-11 and abs(log(zs/Z)+4*tau)<1.e-10
    def one(x):
        return rel_entr(q,binary(v,x)).sum()*sinh(tau)/(pi*(cosh(tau)-cos(x)))
    value=integral(one,0,pi)
    cap=-log(Z)
    if v==1:
        assert abs(value-cap)<1.e-8
    assert value<=cap+1.e-8 and cap<=tau+1.e-10
    return dict(visibility=v,tau=tau,integral=value,log_cap=cap,mean_cap=tau,
                gap=cap-value,per_height=value/tau)


def continuum(a,tau):
    # Positive frequency amplitude sqrt(2a)*exp(-a omega), inverse Fourier readout.
    b=a+tau
    worst=0.
    for d in [-2.,-.31,0.,.7,4.]:
        re=integral(lambda x:exp(-x)*cos(d*x/b),0,np.inf)
        im=integral(lambda x:exp(-x)*sin(d*x/b),0,np.inf)
        density=(re*re+im*im)/(pi*b)
        worst=max(worst,abs(density-b/(pi*(b*b+d*d))))
        def integrand(u):
            y=b*np.tan(u)
            return log(b*(a*a+(y-d)**2)/(a*(b*b+y*y)))/pi
        div=integral(integrand,-pi/2,pi/2)
        worst=max(worst,abs(div-log(((a+b)**2+d*d)/(4*a*b))))
    val=integral(lambda u:log(((a+b)**2+(tau*np.tan(u))**2)/(4*a*b))/pi,-pi/2,pi/2)
    thin=integral(lambda x:2*log1p((x/(2*a))**2)/(pi*x*x),0,np.inf)
    cap=log1p(tau/a)
    assert max(worst,abs(val-cap),abs(thin-1/a))<1.e-8
    return dict(a=a,tau=tau,mean_energy=.5/a,kl=val,log_cap=cap,
                thin=thin,thin_cap=1/a,max_direct_error=worst)


def main():
    checks=[audit(v,t) for v in [0.,.43,.83,1.] for t in [.02,.05,.2,.6,1.,2.,4.]]
    save("clocklaw-data",checks)
    cont=[continuum(a,t) for a in [.5,1.,3.] for t in [.01,.2,.8,3.]]
    save("clocklaw-continuum",cont)
    thin=integral(lambda x:-log1p(-sin(x/2)**2)/(pi*2*sin(x/2)**2),0,pi)
    assert abs(thin-1)<1.e-8
    rows=[]
    for t in np.linspace(0,pi,241):
        p=direct(1.,t,0.)[0]
        r=direct(1.,t+pi,0.)[0]
        assert abs(p-binary(1.,t)).max()<1.e-10
        rows.append(dict(t=t,clock=p[0],opposite=r[0],error=np.minimum(p,r).sum()/2,
                         early=0.,program=max(cos(t),0.)**2))
    save("clocklaw-pair",rows)
    # For continuous Cauchy readings, test a half-line decision manually.
    for a in [.5,1.,3.]:
        e=integral(lambda y:a/(pi*(a*a+y*y)),pi/2,np.inf)
        assert abs(e-atan(2*a/pi)/pi)<1.e-9
    print(thin,max(abs(z["gap"]) for z in checks if z["visibility"]==1),
          max(z["max_direct_error"] for z in cont))


if __name__=="__main__":
    main()
