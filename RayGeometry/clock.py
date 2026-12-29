"""Energy calibration across inputs and phase twists hidden on individual orbits."""
from math import pi,cos,sin,sqrt,log,exp,ceil
import numpy as np
from scipy.linalg import expm
from common import save


def label(theta,k):
    return np.array([cos(theta),sin(theta)*np.exp(1j*k*cos(theta)**2)])


def overlap(x,y):
    return np.exp(-.5*np.sum(abs(x)**2+abs(y)**2)+np.vdot(x,y))


def ket(z,m):
    # Construct using finite skew-adjoint displacement matrices.
    a=np.diag(np.sqrt(np.arange(1,m)),1)
    def part(t):
        return expm(t*a.T-t.conjugate()*a)[:,0]
    return np.kron(part(z[0]),part(z[1]))


def contrast():
    cases=[]
    cut=[]
    for t in (pi/6,pi/8):
        for k in (0.,2*pi,8*pi):
            x,y=label(pi/4,k),label(t,k)
            target=overlap(x,y)
            phase=np.angle(target)
            swap=abs(target)**2
            for m in (2,3,5,8,12,16,24):
                u,v=ket(x,m),ket(y,m)
                z=np.vdot(u,v)
                tri=u[0]*z*np.conj(v[0])
                err=max(abs(z-target),abs(np.angle(tri)-phase),abs(abs(z)**2-swap))
                cut.append(dict(theta=t,k=k,m=m,swap=abs(z)**2,
                                phase=np.angle(tri),error=err))
            assert err<1e-8
            cases.append(dict(theta=t,k=k,swap=swap,phase=phase,vacuum=abs(overlap(0*x,x))**2,
                      one_mean=np.vdot(x,x).real,clock2=np.vdot(y,y).real))
    save("clock-data",cases)
    save("clock-cutoff",cut)
    a,b=[r["swap"] for r in cases[:2]]
    tol=(a-b)/2-.005
    n=ceil(2*log(100)/tol**2)
    save("clock-test",[dict(gap=a-b,cut=(a+b)/2,bias=.005,tol=tol,n=n,
                       risk=exp(-n*tol**2/2))])


def derivatives():
    rows=[]
    for t in (pi/4,pi/6,pi/8):
        for k in (0.,2*pi,8*pi):
            exact=sqrt(1+(k*sin(t)*sin(2*t))**2)
            for h in (1e-2,1e-3,1e-4,1e-5,1e-6):
                x=label(t,k)
                y=label(t+h,k)
                chord=sqrt(-np.expm1(-np.linalg.norm(y-x)**2))/h
                numeric=np.linalg.norm((y-label(t-h,k))/(2*h))
                rows.append(dict(t=t,k=k,h=h,exact=exact,ray_speed=chord,
                                 centered=numeric,error=abs(numeric-exact)))
            assert abs(numeric-exact)<1e-7
    save("clock-speed",rows)
    rows=[]
    for t in np.linspace(.001,pi/2-.001,201):
        x=label(pi/4,0)
        rows.append(dict(theta=t,untwisted=abs(overlap(x,label(t,0)))**2,
                  twist=abs(overlap(label(pi/4,2*pi),label(t,2*pi)))**2,
                  alias=abs(overlap(label(pi/4,8*pi),label(t,8*pi)))**2,
                  speed=sqrt(1+(2*pi*sin(t)*sin(2*t))**2)))
    save("clock-scan",rows)


def transport():
    # Treat two different frequencies. Use matrices on the number grid and
    # finite differences of the adjacent preparation, independently of the target connection.
    rows=[]
    z=np.array([.65+.21j,-.31+.36j])
    h=np.array([.13-.4j,.72-.15j])
    for frequencies in ((1.,2.3),(1.,.002),(1.,0.)):
        w=np.array(frequencies)
        m=20
        energies=(w[0]*np.arange(m)[:,None]+w[1]*np.arange(m)[None,:]).ravel()
        for u in (0.,.05,.25,.5,1.,4.,10.,100.,1000.,10000.):
            y=z*np.exp(-w*u)
            k=h*np.exp(-w*u)
            damp=np.exp(-energies*u)
            def filtered(ray):
                state=ket(ray,m)*damp
                return state/np.linalg.norm(state)
            v=filtered(z)
            eps=1e-5
            d=(filtered(z+eps*h)-filtered(z-eps*h))/(2*eps)
            phase=np.vdot(v,d).imag
            known=np.vdot(y,k).imag
            E=np.vdot(v,energies*v).real
            clock=(energies-E)*v
            slope=-2*np.vdot(clock,d).imag
            expected=-2*np.vdot(w*y,k).imag
            err=max(abs(phase-known),abs(slope-expected),abs(E-np.vdot(y,w*y).real))
            assert err<1e-8
            rows.append(dict(second=w[1],u=u,phase=phase,target=known,
                      derivative=slope,expected=expected,energy=E,error=err))
    save("clock-transport",rows)


if __name__=="__main__":
    contrast()
    derivatives()
    transport()
