"""40M. Compare one history in two orders. No new quantum dynamics."""
from math import pi,sqrt,exp
import numpy as np
from scipy.linalg import expm
from scipy.special import roots_legendre
from scipy.stats import poisson
from common import save


def branches(a,t,tau,m,k,*,common=False,error=0.):
    # Flat photon density on [0.1,3.1]. Integrate in the scaled coordinate.
    b=a*(1+error)
    z,w=roots_legendre(k)
    x=b*(1.6+1.5*z)
    wt=w*1.5*b
    original=x/b
    s=tau/(a-1)
    # A coherent push made by exponentiating the truncated drive.
    # The two diagonal clock propagators make its random phase immaterial.
    c=np.diag(np.sqrt(np.arange(1,m)),1)
    v=expm(sqrt(t)*(c.T-c))[:,0]
    # Allow a frequency-dependent phase correlated with the internal label.
    j=np.arange(m)
    source=np.exp(1j*.23*np.outer(original,j))*v/sqrt(3.)
    after=source/sqrt(b)*np.exp(-1j*s*x[:,None])*np.exp(-1j*j*(a*s if common else s))
    before=source*np.exp(-1j*a*s*(original[:,None]+j))/sqrt(b)
    return np.vdot(after,wt[:,None]*before)


def characteristic(t,tau):
    return np.exp(t*(np.exp(-1j*tau)-1))


def design():
    rows=[]
    grid=[]
    for a in [1.1,1.1**2]:
        for t in [.5,.2,0.]:
            for tau in [0.,.7,2.2,pi,2*pi]:
                y=characteristic(t,tau)
                d=branches(a,t,tau,20,48)
                assert abs(y-d)<1.e-9
                rows.append(dict(a=a,t=t,tau=tau,real=d.real,imag=d.imag,visibility=abs(d),
                                 error=abs(d-y)))
    save("scaled-data",rows)
    # The same relative miscalibration gives a larger error for a longer leg.
    for error in [0.,.003,.08]:
        for m in [3,6,10,18]:
            for k in [2,4,8,24,56]:
                a=1.1
                tau=pi
                mu=a*error*tau/(a-1)
                expect=characteristic(.5,tau)*np.exp(1j*1.6*mu)*np.sinc(1.5*mu/pi)
                z=branches(a,.5,tau,m,k,error=error)
                if m==18 and k==56:
                    assert abs(z-expect)<1.e-9
                grid.append(dict(m=m,k=k,scale_error=error,real=z.real,imag=z.imag,
                                 discrepancy=abs(z-expect),poisson_tail=poisson.sf(m-1,.5)))
    save("scaled-grid",grid)
    controls=[]
    for name,t,common,error,env in [("ideal",.5,False,0.,1.),("always_running",.5,True,0.,1.),
                    ("beam_only",0.,False,0.,1.),("path_leak",0.,False,0.,exp(-1.)),
                    ("wrong_scale",0.,False,.05,1.),("phase",0.,False,0.,np.exp(.8j))]:
        z=branches(1.1,t,pi,20,64,common=common,error=error)*env
        controls.append(dict(name=name,x=z.real,y=z.imag,visibility=abs(z)))
    save("scaled-controls",controls)


def diagnostics():
    a=1.1
    rows=[]
    for s in [.1,.5,1.,2.,3.]:
        # Bounded diagonal generator on the integers translated by the scale.
        h=2+.05*np.tanh(np.array([0,1,2]))
        c=(a*h[0]-h[1])/(a-1)
        square=abs(np.exp(1j*(h[2]-a*a*h[0])*s)-np.exp(-1j*(a*a-1)*c*s))
        # Noncommuting example. The first input alone looks like a valid clock.
        H=np.diag([11.,12.])
        V=np.array([[1.,1.],[1.,-1.]])/sqrt(2)
        def z(u):
            return V.T@expm(1j*u*H)@V@expm(-1j*u*a*H)
        M=z(s)
        fitted=(np.exp(-1.1j*s)+np.exp(-.1j*s))/2
        assert abs(M[0,0]-fitted)<1.e-12
        rows.append(dict(s=s,square_error=square,scalar_fit=abs(M[0,0]-fitted),
                         group_error=np.linalg.norm(z(2*s)-M@M,2)))
    save("scaled-diagnostic",rows)
    rows=[]
    for tau in np.linspace(0,2*pi,161):
        x=characteristic(.5,tau)
        rows.append(dict(tau=tau,x=x.real,y=x.imag,visibility=abs(x),common=1.,
                         loss=exp(-1)))
    save("scaled-curve",rows)


def decision():
    n=600
    bias=.02
    cut=.54
    d=1/sqrt(2)-bias-cut
    e=cut-exp(-1)-bias
    save("scaled-test",[dict(n=n,bias=bias,cut=cut,min_plus=138,max_plus=462,
                             size=exp(-n*d*d/2),miss=4*exp(-n*e*e/2))])


if __name__=="__main__":
    design()
    diagnostics()
    decision()
