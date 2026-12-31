"""Three evaluations of boundary wave action and a disjoint-pulse control."""
from math import pi,log,exp
from itertools import product
import numpy as np
from scipy.integrate import quad
from scipy.fft import dst,idst
from common import save

delays=(2.,2.25,3.,4.,8.)
one=4*log(2)/pi


def triangle(t):
    return np.maximum(0.,1-np.abs(t-1))


def exact(d):
    edges=(1,-2,1)
    def F(x):
        return x**2*log(abs(x)) if x else 0.
    return sum(edges[i]*edges[j]*F(d+i-j) for i,j in product(range(3),repeat=2))/(2*pi)


def real(d):
    # Integrate voltage autocorrelations against a log kernel, independently
    # of both the continuum endpoint formula and the field solver.
    ramp=lambda z:max(0.,1-abs(z))
    def integrand(x):
        r=2*ramp(x)-ramp(x-1)-ramp(x+1)
        return -r*log(abs(x+d))/pi
    return quad(integrand,-2,2,points=[-1,0,1],epsabs=1e-12,epsrel=1e-12)[0]


def spectral(n,order):
    nodes,weights=np.polynomial.legendre.leggauss(order)
    w=(pi*(np.arange(n)[:,None]+.5+.5*nodes)).ravel()
    factor=np.tile(weights,n)*w*np.sinc(w/(2*pi))**4/2
    return {d:factor@np.cos(w*d) for d in (0.,)+delays}


def continuum():
    assert abs(exact(0.)-one)<1e-12
    rows=[]
    for n,order in ((4,28),(32,28),(256,28),(2048,8),(2048,28)):
        table=spectral(n,order)
        for d in table:
            r=real(d)
            assert abs(r-exact(d))<1e-10
            for sign in ((0,) if d==0 else (1,-1)):
                mult=2 if d else 1
                predicted=mult*(one+sign*r)
                band=mult*(table[0.]+sign*table[d])
                tail=8*(1 if not sign else 4)/(pi*(n*pi)**2)
                if n==2048 and order==28:
                    assert abs(predicted-band)<1e-6
                rows.append(dict(delay=d,sign=sign,cutoff_pi=n,order=order,energy=2*mult,
                       real=predicted,spectral=band,err=predicted-band,tail_cap=tail))
    save("boundary-check",rows)
    save("boundary-data",[dict(delay=d,energy=4,overlap=exact(d),same=2*(one+exact(d)),
          reversed=2*(one-exact(d)),contrast=-4*exact(d)/one,
          long_delay=-1/(pi*d*d)) for d in np.linspace(2,8,241)])
    controls=[]
    for n in (64,256,1024):
        for b,a in ((.5,1.),(1.,1.),(3.,1.),(1.,2.)):
            w=np.linspace(0,2*b,2*n+1)
            f=a*triangle(w/b)
            energy=np.sum(np.diff(f)**2)*n/b
            assert abs(energy-2*a*a/b)<1e-10
            controls.append(dict(grid=n,width=b,height=a,energy=energy,action=a*a*real(0.)))
    save("boundary-scaling",controls)
    save("boundary-infrared",[dict(low=10.**(-k),upper=1.,
          box_action_band=quad(lambda w:np.sinc(w/(2*pi))**2/(pi*w),10.**(-k),1.,epsabs=1e-11)[0])
          for k in range(1,9)])


def field(d,sign,L,n):
    # The discrete Dirichlet problem has zero left, right and top boundaries.
    # The discrete sine basis solves the horizontal tridiagonal system.
    N=int(L*n)
    height=N//2
    x=np.arange(1,N)/n-L/2
    f=triangle(x+d/2+1)
    if sign:
        f+=sign*triangle(x-d/2+1)
    a=dst(f,type=1,norm="ortho")
    angle=pi*np.arange(1,N)/N
    k=2*np.arcsinh(np.sin(angle/2))
    def level(j):
        ratio=np.exp(-j*k)*np.expm1(-2*(height-j)*k)/np.expm1(-2*height*k)
        return idst(a*ratio,type=1,norm="ortho")
    first,second=level(1),level(2)
    curvature=4*first-np.r_[0.,first[:-1]]-np.r_[first[1:],0.]-f-second
    assert np.max(abs(curvature))<1e-10
    value=f@(f-first)+.5*np.sum(np.diff(np.r_[0.,f,0.])**2)
    i=N//2
    delta=.2
    penalty=4*delta**2+2*delta*curvature[i]
    if L==16 and n==16:
        # Sum all individual bond energies, including the top and both walls.
        A=np.pad(np.array([level(j) for j in range(height+1)]),((0,0),(1,1)))
        def total(M):
            return (np.diff(M,axis=0)**2).sum()+(np.diff(M,axis=1)**2).sum()-.5*np.diff(M[0])@np.diff(M[0])
        assert abs(total(A)-value)<1e-10
        A[1,i+1]+=delta
        assert abs(total(A)-value-penalty)<1e-10
    return value,penalty


def grid():
    rows=[]
    for d in (0.,)+delays:
        for sign in ((1,-1) if d else (0,)):
            target=(1 if d==0 else 2)*(one+sign*exact(d))
            for L,n in ((16,16),(32,16),(64,16),(128,16),(128,32),(128,64),(128,128)):
                val,pen=field(d,sign,L,n)
                if n==128:
                    assert abs(val/target-1)<.01
                rows.append(dict(delay=d,sign=sign,L=L,points_per_unit=n,minimum=val,continuum=target,
                       relative=val/target-1,one_point_penalty=pen))
    save("boundary-grid",rows)


def phase():
    rows=[]
    for n in (256,512,1024):
        x=np.arange(n)*2*pi/n
        f=np.cos(3*x)+.31*np.sin(7*x+.32)-.2*np.cos(13*x)
        w=np.fft.fftfreq(n)*n
        J=lambda u:np.fft.ifft(-1j*np.sign(w)*np.fft.fft(u)).real
        deriv=lambda u:np.fft.ifft(1j*w*np.fft.fft(u)).real
        h=J(f)
        area=2*pi*np.mean(f*deriv(h))
        true=pi*(3+.31**2*7+.2**2*13)
        assert max(np.max(abs(J(h)+f)),abs(area-true))<1e-10
        rows.append(dict(n=n,quarter_err=max(abs(J(h)+f)),area=area,action=true,
                         inner=2*pi*np.mean(h*f),literal_delay_error=max(abs(h-np.roll(f,n//4)))))
    save("boundary-phase",rows)


def test():
    rng=np.random.default_rng(3307001)
    n=65536
    a,b=[.005+.8*2*(1+s*exact(3)/one) for s in (1,-1)]
    outcome=rng.poisson(np.array([a,b])*n)
    # Chernoff using two independent Poisson means bounded by two.
    # Noise in either direction has centered log-mgf bounded by
    # 4 n (exp(t)-1-t) at positive t.
    def ln_risk(margin):
        t=log(1+margin/4)
        return n*(4*(exp(t)-1-t)-margin*t)
    save("boundary-test",[dict(n=n,same=a,reversed=b,difference=b-a,
                     first=outcome[0],second=outcome[1],observed=(outcome[1]-outcome[0])/n,
                     reject=outcome[1]-outcome[0]>.05*n,
                     false_alarm=exp(ln_risk(.04)),miss=exp(ln_risk(b-a-.06)))])


if __name__=="__main__":
    continuum()
    grid()
    phase()
    test()
