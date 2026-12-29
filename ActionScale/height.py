"""Check the smoothing energy comparison in the line and circle coordinates."""
from math import pi,log,exp,sqrt,ceil
import numpy as np
from scipy.special import jv
from scipy.integrate import quad
from common import save
from pulse import lift


def bessel(a,N):
    A=1/(2*sqrt(pi)*a)
    n=np.arange(1,N+1)
    return pi*A*A/2+2/pi*np.dot(n,jv(n,pi*A)**2)


def profile(t,a):
    return a/(sqrt(pi)*(t*t+a*a))


def controls():
    rows=[]
    for u in (0.,.25,1.,3.):
        a=.5+u
        Q=1/(2*a)
        E=Q**2
        V=2*Q**3
        def density(t,k):
            x=profile(t,a)
            dt=-2*t*x/(t*t+a*a)
            da=x*(t*t-a*a)/(a*(t*t+a*a))
            tangent=np.array([1.,np.cos(pi*x),-np.sin(pi*x)])/sqrt(2.)
            return (x*x,np.sum(lift(x)**2),np.sum((tangent*dt)**2),np.sum((tangent*da)**2))[k]
        integ=lambda f:2*quad(f,0,np.inf,epsabs=1e-12,epsrel=1e-12)[0]
        q,f,v,w=[integ(lambda t:density(t,k)) for k in range(4)]
        assert max(abs(q-Q),abs(v-V),abs(w-V))<1e-8
        e=bessel(a,32)
        assert e<E
        rows.append(dict(u=u,Q=Q,E=E,variance=V,F=f,clock2=v,depth2=w,bent=e,
                         gap=E-e,p0=exp(-Q),p1=exp(-f),error=exp(-f)-exp(-Q)))
    save("height-data",rows)
    delta=rows[0]["gap"]
    tol=delta/2-.01
    assert tol>0
    n=ceil(2.1/(.01*tol*tol))
    save("height-test",[dict(gap=delta,cut=1-delta/2,bias=.01,var=2.1,
                      tol=tol,n=n,risk=2.1/(n*tol**2))])


def circle():
    rows=[]
    for u in (0.,.25,1.,3.):
        a=.5+u
        A=1/(2*sqrt(pi)*a)
        exact=bessel(a,32)
        for M in (8,16,32,64,128,256,512):
            theta=2*pi*np.arange(M)/M
            X=A*(1+np.cos(theta))
            dist=4*np.sin((theta[:,None]-theta[None,:])/2)**2
            np.fill_diagonal(dist,1.)
            def energy(z):
                # Fill in the removable diagonal with the squared angular speed.
                num=np.sum((z[:,:,None]-z[:,None,:])**2,axis=0)
                geom=num/dist
                np.fill_diagonal(geom,(A*np.sin(theta))**2)
                return 2*pi*geom.mean()
            e=energy(lift(X))
            lin=energy(X[None,:])
            assert abs(lin-pi*A*A)<1e-9
            rows.append(dict(u=u,M=M,reference=exact,N=M//8,cutoff=bessel(a,M//8),
                        quadrature=e,error=abs(e-exact),linear=lin))
        assert abs(e-exact)<1e-8
    save("height-circle",rows)


def line():
    rows=[]
    for B,n in [(16,k) for k in (2,4,8,16,32,64,128)]+[(k,64) for k in (32,64,128,256,512)]:
        N=B*n
        t=(np.arange(N)-N//2)/n
        w=2*pi*np.fft.fftfreq(N,1./n)
        x=profile(t,.5)
        z=lift(x)
        def energy(z):
            spec=np.sum(abs(np.fft.fft(z,axis=-1))**2,axis=0)/(n*N)
            return np.dot(abs(w),spec),np.dot(w*w,spec)
        e,v=energy(z)
        lin,_=energy(x[None,:])
        # Numerical derivative in smoothing, using h independent of the time grid.
        h=1e-5
        depth=(lift(profile(t,.5+h))-lift(profile(t,.5-h)))/(2*h)
        rows.append(dict(box=B,n=n,linear=lin,E=e,error=abs(e-bessel(.5,32)),
                        clock2=v,depth2=np.sum(depth*depth)/n))
    save("height-line",rows)


def stability():
    rows=[]
    # A gain attenuation is a realizable near-saturation example.
    for deficit in (1.e-2,1.e-4,1.e-6,1.e-8):
        for S in (1.,10.,100.,1000.,10000.):
            q=1/(1+2*S)
            # Tail estimate uses the local bound along the straight label segment to zero.
            limit=2*sqrt(S*deficit)+2*S*deficit+q
            rows.append(dict(deficit=deficit,S=S,Qtail=q,
                      bound=min(1.,limit),actual=exp(-(1-deficit))-exp(-1)))
    save("height-stability",rows)


if __name__=="__main__":
    controls()
    circle()
    line()
    stability()
