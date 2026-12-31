"""Smooth affine-covariant pure-state counterexample on the harmonic half-plane."""
from math import sqrt,pi,comb,factorial,exp,log,ceil
import numpy as np
from scipy.special import roots_legendre,beta
from common import save

K=2*pi


def series(r,n):
    total=.5*r*r
    for j in range(1,n+1):
        theta=2*pi*sum(comb(2*j-1,2*k)*comb(2*(j+k),j+k)/4**(j+k)
                       for k in range(j))
        moment=(2*r*r/pi)**j*beta(3*j-1,j)*theta
        total+=(-1)**(j+1)*K**(2*j-2)*moment/factorial(2*j)
    return total


def coefficient(r,D,M,N,cuts=None):
    # t = (a+s) tan(theta/2), u = s/(a+s)
    a=.5/D
    u,w=roots_legendre(M)
    l,h=(0.,1.) if cuts is None else tuple(s/(s+a) for s in cuts)
    u=(u+1)*(h-l)/2+l
    w=w*(h-l)/2
    s=a*u/(1-u)
    angle=np.arange(N)*2*pi/N
    z=np.cos(angle)
    A=r/sqrt(D*pi)*s**1.5/(a+s)**2
    y=A[:,None]*(z*(1+z))
    # y^2 times the area density is smooth through the apparent endpoint singularities.
    m=r*r/(D*pi*a)*u[:,None]*z**2*(1+z)
    q=m*(.5+.5*np.sinc(y)**2)
    def integral(v):
        return (2*pi/N)*np.sum(v*w[:,None])
    raw=integral(m)
    F=integral(q)
    broken=integral(q*s[:,None])
    if cuts is not None:
        return raw,F,broken
    Z=np.stack([y,np.sin(K*y)/K,-2*np.sin(K*y/2)**2/K],axis=0)/sqrt(2.)
    sp=np.sum(abs(np.fft.fft(Z,axis=-1)/N)**2,axis=0)
    freq=abs(np.fft.fftfreq(N)*N)
    E=2*pi*np.sum(w*(sp@freq)/(a*u*u))
    Elinear=2*pi*np.sum(w*((abs(np.fft.fft(y)/N)**2)@freq)/(a*u*u))
    # Independent direct angular differences versus harmonic coefficients.
    E2=0.
    dt=4*np.sin((angle[:,None]-angle[None,:])/2)**2
    np.fill_diagonal(dt,1.)
    for j in range(M):
        v=Z[:,j,:]
        diff=np.sum((v[:,:,None]-v[:,None,:])**2,axis=0)/dt
        np.fill_diagonal(diff,(A[j]*np.sin(angle)*(1+2*z))**2)
        E2+=2*pi*w[j]*diff.mean()/(a*u[j]**2)
    # Time speed squared and smoothing speed squared coincide by Parseval.
    V=np.sum(w*(96*r*r*s/(D*(2*(s+a))**5))*a/(1-u)**2)
    return raw,F,E,E2,Elinear,V


def compare():
    rows=[]
    refine=[]
    for r in (.25,.5,1.,2.):
        for D in (1.,3.):
            exact=series(r,24)
            for M,N in [(4,16),(8,16),(16,16),(32,16),(64,16),(64,32),(64,64),(64,128),(64,256)]:
                raw,F,E,E2,linear,V=coefficient(r,D,M,N)
                refine.append(dict(r=r,D=D,M=M,N=N,F=F,cost_error=abs(F-exact),
                       E=E,energy_error=abs(E-E2),E_linear=linear,V=V))
            assert max(abs(F-exact),abs(E-E2),abs(raw-r*r),abs(linear-D*r*r),
                     abs(V-2*(r*D)**2))<1e-8
            assert E<linear
            rows.append(dict(r=r,D=D,Q=raw,F=F,series=exact,ordinary=exp(-raw),p=exp(-F),
                    E=E,E_direct=E2,ceiling=linear,clock2=V,depth2=V))
    save("bend-data",rows)
    save("bend-refine",refine)
    gap=rows[4]["p"]-rows[4]["ordinary"]
    tol=gap/2-.005
    assert tol>0
    n=ceil(log(100)/(2*tol**2))
    save("bend-test",[dict(gap=gap,bias=.005,tol=tol,n=n,
             cut=rows[4]["ordinary"]+gap/2,risk=exp(-2*n*tol**2))])


def controls():
    rows=[]
    for D in (1.,3.):
        for lower,upper in ((.1,2.),(.01,10.),(.001,100.)):
            for follow in (False,True):
                mult=D if follow else 1.
                raw,F,broken=coefficient(1.,D,96,128,(lower/mult,upper/mult))
                rows.append(dict(D=D,follow=int(follow),lo=lower,hi=upper,
                         retained=raw,cost=F,wrong_measure=broken))
    save("bend-window",rows)
    rows=[]
    for r in np.linspace(.01,2.,200):
        cost=series(r,24)
        rows.append(dict(r=r,ratio=cost/r**2,ordinary=exp(-r*r),p=exp(-cost),
                     error12=abs(series(r,12)-cost)))
    save("bend-scan",rows)


if __name__=="__main__":
    compare()
    controls()
