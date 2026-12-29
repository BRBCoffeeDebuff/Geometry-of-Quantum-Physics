"""40T. Filling cost around one time, and a late choice on an early current."""
from math import exp,pi,log,sqrt,ceil
import numpy as np
from scipy.special import ndtr, roots_legendre,zeta
from scipy.integrate import quad
from common import save


def mesh(n,a,b):
    z,w=roots_legendre(n)
    return a+(b-a)*(z+1)/2,w*((b-a)/2)


def trace_energy(L):
    def integrand(d):
        # The two signs of time give two different kernels in log radius.
        q=exp(-d)
        k=q/(-np.expm1(-d))**2+q/(1+q)**2
        gap=(d*d/L)*(1-d/(3*L)) if d<=L else d-L/3
        return 2/pi*k*gap
    return sum(quad(integrand,a,b,epsabs=1.e-12,epsrel=1.e-12)[0]
               for a,b in [(0,L),(L,np.inf)])


def capacity():
    rows=[]
    odd=np.arange(1.,200.,2.)
    for L in [1.,2.,4.,8.,12.,16.,24.,32.,64.,128.]:
        series=pi/L-8/(pi*L**2)*(7*zeta(3)/8-np.sum(np.exp(-L*odd)/odd**3))
        e=trace_energy(L)
        assert 0<e<pi/L and abs(e-series)<1.e-10
        rows.append(dict(log_ratio=L,core=exp(-L),trial=pi/L,boundary=e,series=series,
                         ratio=e/(pi/L),error=abs(series-e)))
    save("lightline-capacity",rows)


def shape(x,derivative):
    return (-6*x*(1-x*x)**2 if derivative else (1-x*x)**3)


def metric(m,d):
    # Positive-frequency norm, via the real-space difference quotient including
    # the two exterior half lines. Each point lies strictly inside (-1,1).
    x,w=mesh(m,-1,1)
    y,v=mesh(m+1,-1,1)
    a,b=shape(x,d),shape(y,d)
    inside=w@(((a[:,None]-b)/(x[:,None]-y))**2)@v
    outside=2*w@(a*a*(1/(1-x)+1/(1+x)))
    return (inside+outside)/(4*pi)


def calibrate():
    rows=[]
    for m in (3,5,9,16,32):
        x,w=mesh(m,-1,1)
        energy=w@shape(x,True)**2
        norm=metric(m,False)
        slope=metric(m,True)
        c=sqrt(norm)/energy
        rows.append(dict(nodes=m,norm=norm,derivative=slope,gradient=energy,amplitude=c,
                         mean=c*energy/sqrt(norm),occupation=c*c*slope))
    save("lightline-calibration",rows)


def coherent(n,alpha):
    return np.cumprod(np.r_[np.exp(-abs(alpha)**2/2),alpha/np.sqrt(np.arange(1,n))])


def simulate(m,mu,phase,n=28,k=96,aperture=12.):
    # Early measured oscillator and the late pulse mode. Any unmeasured
    # orthogonal displacement in the early port drops out at each late number.
    psi=np.outer(coherent(n,m/2),coherent(n,sqrt(mu)))
    psi=psi*np.exp(1j*phase*np.outer(np.arange(n),np.arange(n)))
    x,w=mesh(k,0,aperture)
    H=np.zeros((k,n))
    H[:,0]=(2*pi)**(-.25)*np.exp(-x*x/4)
    H[:,1]=x*H[:,0]
    for j in range(2,n):
        H[:,j]=(x*H[:,j-1]-sqrt(j-1)*H[:,j-2])/sqrt(j)
    prob=w@np.sum(abs(H@psi)**2,axis=1)
    clicks=np.sum(abs(psi[1:,:])**2)
    return prob,1-np.vdot(psi,psi).real,clicks


def law(m,mu):
    return .5+(ndtr(m)-.5)*exp(-2*mu)


def controls():
    rows=[]
    for setting,m,mu,center,phi in [
        ("off",1,0,4,pi),("on",1,1,4,pi),("identity",1,1,4,0),
        ("weak",1,.25,4,pi),("far",1,1,10,pi),("vacuum",0,1,4,pi),
        ("reverse",-1,1,4,pi),("strong",1,3,4,pi)]:
        assert center-1>1
        pr,lost,clicks=simulate(m,mu,phi)
        exact=law(m,mu) if phi else ndtr(m)
        assert max(abs(pr-exact),abs(clicks-(1-exp(-m*m/4))),abs(lost))<1.e-7
        rows.append(dict(case=setting,mean=m,late=mu,center=center,phase=phi,ideal=exact,
                         fock=pr,early_mode_click=clicks,omitted=lost,error=abs(pr-exact)))
    save("lightline-data",rows)
    grid=[]
    for n,k,ap in [(3,96,12),(6,96,12),(10,96,12),(28,5,12),(28,12,12),
                   (28,24,12),(28,96,3),(28,96,6),(28,96,12),(48,160,15)]:
        p,lost,_=simulate(1,1,pi,n,k,ap)
        grid.append(dict(n=n,k=k,aperture=ap,omitted=lost,positive=p,error=abs(p-law(1,1))))
    save("lightline-grid",grid)
    rows=[]
    for mu in np.linspace(0,3,121):
        rows.append(dict(late=mu,local=ndtr(1.),global_rule=law(1,mu),vacuum=.5))
    save("lightline-curve",rows)


def decision():
    gap=law(1,0)-law(1,1)
    threshold=gap/2
    bias=.01
    slack=threshold-bias
    n=ceil(log(100)/slack**2)
    save("lightline-test",[dict(gap=gap,bias=bias,threshold=threshold,n=n,
             cut=int(n*threshold)+1,each=exp(-n*slack**2),previous=exp(-(n-1)*slack**2))])


if __name__=="__main__":
    capacity()
    calibrate()
    controls()
    decision()
