"""Driven ground states and the work of a force switch, with finite-time controls."""
from math import exp,log,sqrt,ceil,pi
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
from common import save


def H(z,n,edge=None):
    link=np.sqrt(np.arange(1,n)) if edge is None else np.array(edge)
    off=np.diag(-link*z,-1)
    return np.diag(np.arange(n))+off+off.T.conj()


def ground(z,n,edge=None):
    vals,U=eigh(H(z,n,edge))
    return vals[0],vals[1]-vals[0],U[:,0]


def direct(x,y,n,edge=None):
    a,_,u=ground(x,n,edge)
    b,g,v=ground(y,n,edge)
    R=np.vdot(u,H(y,n,edge)@u).real-b
    F=abs(np.vdot(u,v))**2
    N=np.vdot(u,np.arange(n)*u).real
    return np.array([a,b,g,R,F,N])


def exact(x,y,spin):
    if spin:
        s,t=sqrt(1+4*abs(x)**2),sqrt(1+4*abs(y)**2)
        a,b=(1-s)/2,(1-t)/2
        R=a-b-2*(x.conjugate()*(y-x)).real/s
        F=.5*(1+(1+4*(x.conjugate()*y).real)/(s*t))
        return np.array([a,b,t,R,F,(1-1/s)/2])
    R=abs(x-y)**2
    return np.array([-abs(x)**2,-abs(y)**2,1.,R,exp(-R),abs(x)**2])


def data():
    rows=[]
    grid=[]
    for x,y in [(.5,-.5),(.5,.5j),(.5,.6),(.25j,.72-.17j),(.0,.3)]:
        for spin in (False,True):
            ref=exact(x,y,spin)
            for n in ([2] if spin else [2,3,4,6,8,12,16,24]):
                cur=direct(x,y,n)
                err=max(abs(cur-ref))
                grid.append(dict(x=x,y=y,spin=int(spin),n=n,error=err,
                     p=cur[4],excess=cur[3],gap=cur[2]))
            assert err<1e-8
            a,b,g,R,F,N=cur
            assert (1-F)*g<=R+1e-12
            rows.append(dict(x=x,y=y,spin=int(spin),e0=a,e1=b,gap=g,
               work=R+b-a,excess=R,probability=F,energy=N,distance2=1-F,
               bound=R/g,input_cost=abs(x-y)**2))
    save("force-data",rows)
    save("force-cutoff",grid)
    p,q=[r["probability"] for r in rows[:2]]
    gap=q-p
    tol=gap/2-.005
    n=ceil(log(100)/(2*tol**2))
    save("force-test",[dict(p=p,q=q,cut=(p+q)/2,bias=.005,tol=tol,n=n,
                 risk=exp(-2*n*tol**2))])


def ramp(t,n,m=None):
    x,y=.5,-.5
    u=ground(x,n)[2].astype(complex)
    v=ground(y,n)[2]
    A,B=H(x,n),H(y,n)
    if m is None:
        if t>0:
            s=solve_ivp(lambda r,w:-1j*t*((1-r)*A+r*B)@w,[0.,1.],u,
                  method="DOP853",rtol=2e-12,atol=2e-14)
            assert s.success
            u=s.y[:,-1]
    else:
        for j in range(m):
            c=(j+.5)/m
            d,U=eigh((1-c)*A+c*B)
            u=U@(np.exp(-1j*t/m*d)*(U.T.conj()@u))
    assert abs(np.linalg.norm(u)-1)<1e-9
    return abs(np.vdot(v,u))**2


def time():
    rows=[]
    for t in np.r_[0.,.01,.025,.05,.1,.2,.3,.4,.5,.75,1.,1.25,1.5,1.75,2.,
                   np.linspace(2.25,7.,20),[2*pi]]:
        ref=exp(-np.sinc(t/(2*pi))**2)
        oscillator=ramp(t,18)
        spin=ramp(t,2)
        rows.append(dict(t=t,oscillator=oscillator,analytic=ref,
                    spin=spin,osc_bias=oscillator-exp(-1),spin_bias=spin-.5))
        assert abs(oscillator-ref)<1e-8
    save("force-time",sorted(rows,key=lambda x:x["t"]))
    grid=[]
    for n in (2,14):
        for t in (.1,2.):
            ref=ramp(t,n)
            for m in (4,16,64,256,1024,4096,8192):
                p=ramp(t,n,m)
                grid.append(dict(n=n,t=t,m=m,prob=p,reference=ref,error=abs(p-ref)))
            assert abs(p-ref)<1e-8
    save("force-steps",grid)


def controls():
    rows=[]
    for k in (0.,pi,4*pi):
        x,y=.5,.6
        go=lambda z:z*np.exp(1j*k*abs(z)**2)
        a,b,g,R,F,N=direct(go(x),go(y),24)
        rows.append(dict(k=k,x=x,y=y,excess=R,probability=F,gap=g,energy=N,
                      supposed=abs(x-y)**2,ratio=(1-F)/abs(x-y)**2))
    assert rows[-1]["ratio"]>2
    save("force-twist",rows)
    rows=[]
    for r in np.linspace(0.,.28,141):
        h=.001
        a,b,g,R,F,N=direct(r,r+h,3,[1.,10.])
        rows.append(dict(r=r,p=F,energy=N,gap=g,chord2=(1-F)/h**2,curvature=R/h**2,
                      upper=R/(g*h**2)))
    assert max(row["chord2"] for row in rows)>2
    save("force-link",rows)


if __name__=="__main__":
    data()
    time()
    controls()
