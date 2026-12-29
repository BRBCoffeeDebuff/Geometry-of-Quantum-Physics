"""Positive simulation of a noisy readout and a bound for the sharp one."""
from math import log,ceil
import numpy as np
from scipy.special import roots_hermitenorm
from scipy.integrate import quad
from common import save


def gain(g):
    return np.diag([g,1/g])


def rotate(t):
    c,s=np.cos(t),np.sin(t)
    return np.array([[c,-s],[s,c]])


def direct(M,a,W,d=None):
    # One excitation then a symplectic stretch, readout loss and optional
    # independent output displacement of width W. d is a fixed output shift.
    C=M@M.T
    A=(2-a)*np.eye(2)+a*C+2*W
    D=np.linalg.inv(A)
    x=np.zeros(2) if d is None else d
    return (2/np.sqrt(np.linalg.det(A))*np.exp(-2*x@D@x)
            *(1-a*np.trace(C@D)+4*a*x@D@C@D@x))


def ordinary(M,a,s,n,shuffle):
    # Integrate y from the measured input scan with an ordinary coherent
    # blank-output response. Independent one-dimensional normal grids for
    # y and the difference between the commanded random references.
    k=s/(s-1)
    jitter=(s-1)*(k*k+1 if shuffle else (k-1)**2)
    x,w=roots_hermitenorm(n)
    x=x/np.sqrt(2)
    w=w/np.sqrt(2*np.pi)
    w2=np.outer(w,w)
    v=x[:,None]-np.sqrt(jitter)*x[None,:]
    rho=np.linalg.svd(M,compute_uv=False)
    marginal=[]
    # Rotate the jointly isotropic input and offset coordinates to the
    # singular directions, then separate the radial polynomial by addition.
    for g in rho:
        A=2-a+a*g*g
        f=w2*np.sqrt(2/A)*np.exp(-2*(g*v)**2/A)
        marginal.append((np.sum(f),np.sum(f*x[:,None]**2)))
    (p,u),(q,y)=marginal
    return (1-a)*p*q+a*(p*y+q*u)


def experiment():
    rows=[]
    a=.5
    for tag,M in [("main",gain(2)),("rotated",rotate(.37)@gain(1.3)@rotate(-.81))]:
        for s in [1.25,2.,4.]:
            k=s/(s-1)
            C=M@M.T
            for shuffled in [False,True]:
                b=s*(1+k) if shuffled else k
                y=direct(M,a,b*C)
                for n in [12,48,128,512]:
                    q=ordinary(M,a,s,n,shuffled)
                    rows.append(dict(case=tag,width=s,shuffled=int(shuffled),nodes=n,
                                     effective=b,predicted=y,ordinary=q,error=abs(y-q)))
                assert abs(y-q)<1e-8
    save("blur-data",rows)
    C=gain(2)**2
    p=direct(gain(2),a,2*C)
    q=direct(gain(2),a,6*C)
    gap=p-q
    assert gap/2>.001
    n=ceil(log(100)/(2*(gap/2-.001)**2))
    save("blur-test",[dict(sharp=direct(gain(2),a,0*C),matched=p,independent=q,
                           difference=gap,threshold=(p+q)/2,risk=.01,bias=.001,launches=n)])


def positive():
    data=[]
    for tag,M in [("main",gain(2)),("rotated",rotate(.37)@gain(1.3)@rotate(-.81))]:
        C=M@M.T
        for s in [1.25,2.,4.]:
            k=s/(s-1)
            for scale in [.5,1.,1.2]:
                H=scale*k*C
                D=np.block([[(s-1)*np.eye(2),s*M.T],[s*M,s*C+H]])
                least=np.linalg.eigvalsh(D)[0]
                assert (least < -1e-9)==(scale<1.)
                # Plane wave centered to minimize the joint form for fixed l.
                l=np.array([.37,.81])
                p=-k*M.T@l
                lhs=np.r_[p,l]@D@np.r_[p,l]
                rhs=l@(H-k*C)@l
                assert abs(lhs-rhs)<1e-10
                data.append(dict(case=tag,width=s,ratio=scale,min_eigen=least,
                                 joint=lhs,schur=rhs,absolute_error=abs(lhs-rhs)))
    save("blur-cov",data)
    # Bounded difference cos(p.u + l.w) before and after the two averages.
    rows=[]
    for scale in [.5,1.,1.2]:
        for f in [.25,.5,1.,1.5,2.,3.]:
            p=-4*f
            base=np.exp(-p*p/4)
            target=np.exp(-(2*(p+2*f)**2+scale*8*f*f)/4)
            rows.append(dict(ratio=scale,frequency=f,input=base,output=target,
                             amplification=target/base))
    save("blur-witness",rows)


def radial(h,eps):
    if eps==0:
        return 0.
    r=log(2/eps)/(h+.5)
    return (eps*np.expm1(h*r)/h if h else eps*r)+4*np.exp(-r/2)


def bound(g,s,eps):
    h=s/(s-1)
    return 2/np.pi*quad(lambda t: radial(h*((g*np.cos(t))**2+(np.sin(t)/g)**2),eps),
                        0,np.pi/2,epsabs=1e-13,epsrel=1e-13)[0]


def accuracy():
    data=[]
    for g in [1.,1.3,2.,3.]:
        M=gain(g)
        gap=abs(direct(M,.5,0*M)-direct(M,.5,0*M,np.array([1.,0.])))
        for s in [1.25,2.,4.]:
            for eps in [1e-2,1e-4,1e-8,1e-16,1e-32]:
                h=s/(s-1)*g**2
                b=bound(g,s,eps)
                points=(np.arange(1024)+.5)*np.pi/2048
                compare=np.mean([radial(s/(s-1)*((g*np.cos(t))**2+(np.sin(t)/g)**2),eps)
                                 for t in points])
                assert abs(b-compare)<1e-10
                e=eps*gap/2
                assert e<=min(1.,b)
                data.append(dict(gain=g,width=s,l1=eps,worst_axis=radial(h,eps),
                                 angular=b,sharp_bound=min(1.,b),physical_shift=e,
                                 check=abs(b-compare)))
    save("blur-stability",data)
    rows=[]
    for s in [1.25,2.,4.]:
        for R in [2.,4.,6.,8.]:
            tail=np.exp(-R*R/s)*(1+.5*R*R/(s*s))
            cost=s/(s-1)*np.trace(gain(2)**2)/2
            rows.append(dict(width=s,radius=R,tail=tail,added_width_cost=cost,reference_power=s*cost,
                             mean_input_power=s+.5,integrated=min(2.,1e-4+2*tail),
                             smoothed=min(1.,1e-4+tail)))
    save("blur-budget",rows)


if __name__=="__main__":
    experiment()
    positive()
    accuracy()
