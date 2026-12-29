"""A displaced on/off meter can have a second input that the displacement never reaches."""
from math import exp,pi,sqrt,log,ceil
import numpy as np
from scipy.special import roots_legendre,roots_hermite
from common import save


def event(z,h,eta=1.,dark=0.):
    # Local columns are vacuum, aligned one and orthogonal one.
    t=abs(z)**2
    v=np.array([1,z,0],complex)*np.exp(-t/2)
    f=np.outer(v,v.conj())
    # Embed a surviving excitation or a loss to vacuum.
    src=np.array([0,sqrt(1-h),1j*sqrt(h)],complex)
    rho=eta*np.outer(src,src.conj())
    rho[0,0]+=1-eta
    return (1-dark)*np.trace(f@rho).real


def quiet(z):
    u=np.array([1,z,0],complex)*np.exp(-abs(z)**2/2)
    return np.outer(u,u.conj())


def split(h,r):
    v=np.array([1,0,0],complex)
    x=np.array([0,sqrt(1-h),1j*sqrt(h)],complex)
    return sqrt(r)*np.kron(x,v)+sqrt(1-r)*np.kron(v,x)


def joint(psi,a,b):
    F,G=quiet(a),quiet(b)
    I=np.eye(3)
    return np.array([np.vdot(psi,np.kron(X,Y)@psi).real
                     for X in [F,I-F] for Y in [G,I-G]])


def remote():
    rows,grid=[],[]
    for r,a in [(.5,0j),(.5,.6-.3j),(.37,.22+.7j)]:
        for h in [0,.3,.12,1]:
            psi=split(h,r)
            expect=exp(-abs(a)**2)*(1-r+r*(1-h)*abs(a)**2)
            area=(1-h)*exp(-abs(a)**2)*(1-r+r*abs(a)**2)
            for b in [0j,1+0j,1j,-1+0j,.2-.7j]:
                q=joint(psi,a,b)
                assert q.min()>=-1e-13 and abs(sum(q)-1)<1e-12
                assert abs(q[0]+q[1]-expect)<1e-12
                assert abs(q[0]-(1-h)*exp(-abs(a)**2-abs(b)**2)
                           *abs(sqrt(r)*a+sqrt(1-r)*b)**2)<1e-12
                rows.append(dict(h=h,r=r,a_real=a.real,a_imag=a.imag,b_real=b.real,b_imag=b.imag,
                                 both=q[0],A_only=q[1],B_only=q[2],neither=q[3],A=q[0]+q[1],
                                 joint_integral=area,conditional_area=area/expect))
            for d in [1,2,4,8,12,20,32]:
                t,w=roots_legendre(d)
                angles=2*pi*np.arange(5)/5
                z=np.sqrt(20*(1+t))[:,None]*np.exp(1j*angles)
                # Independent contraction with the bright part of the two receiver bras.
                amp=np.stack([np.ones_like(z),z.conjugate(),0*z],axis=-1)
                A=np.array([1,a.conjugate(),0])*np.exp(-abs(a)**2/2)
                Q=abs(amp@(A@psi.reshape(3,3)))**2*np.exp(-abs(z)**2)
                value=20*w@np.mean(Q,axis=1)
                grid.append(dict(h=h,r=r,a_real=a.real,a_imag=a.imag,radial=d,angles=len(angles),
                                 integral=value,full=area,error=abs(value-area)))
            assert abs(value-area)<1e-8
    save("area-remote",rows)
    save("area-radial",grid)


def scans():
    rows,heat=[],[]
    for h,eta,d in [(0,1,0),(.3,1,0),(.12,1,0),(.3,.95,.0001),(0,.7,0),(1,1,0)]:
        c=(1-eta)*(1-d)
        b=eta*(1-h)*(1-d)
        for cap in [1,2,4,8,16,40]:
            x,w=roots_legendre(48)
            t=(x+1)*cap/2
            direct=cap/2*w@np.array([event(sqrt(y),h,eta,d) for y in t])
            full=c+b
            val=full-exp(-cap)*(c+(1+cap)*b)
            assert abs(direct-val)<1e-10
            rows.append(dict(h=h,eff=eta,dark=d,power=cap,area=direct,tail=full-val,full=full,
                             after_dark_correction=full/(1-d)))
        for u in [0j,.3+0j,1j,.7-.2j,2+0j,3+0j]:
            target=exp(-abs(u)**2/2)/2*(c+b*(.5+abs(u)**2/4))
            for n in [2,4,8,16,32,56]:
                x,w=roots_hermite(n)
                t=abs(u-(x[:,None]+1j*x[None,:]))**2
                noisy=w@((c+b*t)*np.exp(-t))@w/pi
                # Classical density Q/area with the same mixture of radial laws.
                ref=(w@((c+b*(x[:,None]**2+x[None,:]**2))*np.exp(-t))@w/pi/full
                     if full else exp(-abs(u)**2))
                heat.append(dict(h=h,eff=eta,dark=d,x=u.real,y=u.imag,grid=n,
                                 noisy=noisy,reference=ref,analytic=target,error=abs(noisy-target)))
            assert abs(noisy-target)+abs(noisy-full*ref)<1e-8
    save("area-data",rows)
    save("area-heat",heat)


def trials():
    a=event(1,0,.95,.0001)
    b=event(1,.30,.95,.0001)
    m=(a-b)/2-.002
    N=ceil(log(100)/(2*m*m))
    save("area-test",[dict(aligned=a,mismatch=b,midpoint=(a+b)/2,launches=N,
                           bias=.002,risk=exp(-2*N*m*m))])
    from scipy.special import gammainc
    save("area-truncation",[dict(n=n,cap=8,visible=gammainc(n+1,8),actual=1.)
                             for n in [0,1,2,4,8,16,32,64]])


if __name__=="__main__":
    scans()
    remote()
    trials()
