"""Time-dependent resonant absorption across unequal frequencies."""
from math import pi,sqrt,exp,log,ceil,cos,sin,acos
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.linalg import expm
from common import save


DURATION=pi/2


def speed(t,r,kind):
    if kind=="flat":
        return 1.
    # cos(theta_fast)=cos(t)^r. Factor 1-cos(t)^2 exactly for integer r.
    c=cos(t)
    v=r*c**(r-1)/sqrt(sum(c**(2*i) for i in range(r)))
    if kind=="ripple":
        # Integrates to zero over the exchange.
        v+=.1*sin(4*t)
    return v


def generator(v,r,lam):
    # Separate links, acting on the memory modes of matching bare frequencies.
    L=np.array([[1,lam*sqrt(r),v],[v,-lam*v/sqrt(r),1]])
    H=np.zeros((5,5))
    H[3:,:3]=L
    H[:3,3:]=L.T
    return H


def record(z,r):
    p=abs(z)**2
    E=(1+r)*p[2]+p[3]+r*p[4]
    rem=(1+r)*(p[0]+p[1])+r*p[3]+p[4]
    return dict(zero=p[0]+p[1],one=p[3]+p[4],both=p[2],hidden=p[1],
                memory_E=E,source_E=rem,error=abs(E+rem-1-r))


def target(t,r):
    c=cos(t)
    v=c**r
    return np.array([c*v,0.,-sin(t)*sqrt(max(0.,1-v*v)),-1j*sin(t)*v,-1j*c*sqrt(max(0.,1-v*v))])


def evolve(r,lam,kind,tol=1e-12):
    time=np.linspace(0,DURATION,201)
    z=np.eye(5,dtype=complex)[0]
    out=solve_ivp(lambda t,x:-1j*generator(speed(t,r,kind),r,lam)@x,(0.,DURATION),z,
                   method="DOP853",rtol=tol,atol=.01*tol,t_eval=time)
    assert out.success
    vals=[record(v,r) for v in out.y.T]
    err=max(np.max(abs(y-target(t,r))) for y,t in zip(out.y.T,time))
    if kind=="sheet" and tol<=1e-10:
        assert err<1e-7
    if tol<1e-10:
        assert max(d["error"] for d in vals)<1e-8
    area=quad(lambda t:speed(t,r,kind),0,DURATION,epsabs=1e-12)[0]
    assert abs(area-pi/2)<1e-10
    rows=[dict(r=r,lam=lam,kind=kind,t=t,fast=speed(t,r,kind),**d) for t,d in zip(time,vals)]
    return out.y[:,-1],dict(r=r,lam=lam,kind=kind,area=area,peak=max(abs(d["fast"])/r for d in rows),
         sheet_error=err,peak_hidden=max(d["hidden"] for d in vals),**vals[-1]),rows


def step(n,r,lam,kind):
    # Assemble from source and memory transition graphs in full product basis.
    # Five source vectors, four memory vectors, the extra source label is index 4.
    W1=np.zeros((5,5))
    W2=np.zeros((5,5))
    W1[0,1]=W1[2,3]=1.
    W2[0,2]=W2[1,3]=sqrt(r)
    W1[2,4]=lam*sqrt(r)
    W2[1,4]=-lam
    mem1=W1[:4,:4]
    mem2=W2[:4,:4]/sqrt(r)
    A=np.kron(W1,mem1.T)
    B=np.kron(W2,mem2.T)/sqrt(r)
    # The initial state has one of each species in the source.
    idx=[3*4,4*4,3,2*4+1,1*4+2]
    I=np.eye(20)[:,idx]
    A=A+A.T
    B=B+B.T
    assert np.linalg.norm((np.eye(20)-I@I.T)@A@I)<1e-12
    assert np.linalg.norm((np.eye(20)-I@I.T)@B@I)<1e-12
    A=I.T@A@I
    B=I.T@B@I
    # Exact per-step rotation increments from the accumulated angles.
    def angle(t):
        if kind=="flat":
            return t
        val=acos(cos(t)**r)
        return val+(.025*(1-cos(4*t)) if kind=="ripple" else 0.)
    dt=DURATION/n
    z=I.T@I[:,0]
    for i in range(n):
        z=expm(-1j*(dt*A+(angle((i+1)*dt)-angle(i*dt))*B))@z
    return z


def controls():
    data=[]
    profiles=[]
    checks=[]
    for r in (1,2,3,5):
        for lam in (0.,.5,1.):
            for kind in ("sheet","flat","ripple"):
                z,d,rows=evolve(r,lam,kind)
                data.append(d)
                if r==3 and lam==1:
                    profiles.extend(rows)
                    for n in (16,64,256,1024,4096):
                        w=step(n,r,lam,kind)
                        diff=max(abs(z-w))
                        checks.append(dict(kind=kind,n=n,error=diff,two=abs(w[2])**2,
                                    two_diff=abs(abs(w[2])**2-abs(z[2])**2),norm=abs(np.vdot(w,w)-1)))
                        if n==4096:
                            assert diff<1e-7
                if kind=="flat":
                    assert max(abs(z-expm(-1j*DURATION*generator(1.,r,lam))[:,0]))<1e-9
    save("collect-data",data)
    save("collect-time",profiles)
    save("collect-step",checks)
    other=next(d["both"] for d in data if d["kind"]=="flat" and d["r"]==3 and d["lam"]==1.)
    m=(1-other)/2-.005
    n=ceil(log(100)/(2*m*m)) if m>0 else -1
    save("collect-test",[dict(both_flat=other,both_sheet=1.,bias=.005,cut=(1+other)/2,
                              n=n,risk=exp(-2*n*m*m) if n>0 else 1.)])


def bands():
    rows=[]
    for low in (1.,.5,.25,.1,.05,.02,.01,.005,.001):
        for high in (6.,12.,24.):
            q=lambda x:exp(-2*x)*(1+2*x)
            e=lambda x:exp(-2*x)*(1+2*x+2*x*x)
            Q=1-q(low)+q(high)
            E=1-e(low)+e(high)
            u=quad(lambda x:4*x*exp(-2*x),low,high,epsabs=1e-13)[0]
            v=quad(lambda x:4*x*x*exp(-2*x),low,high,epsabs=1e-13)[0]
            assert max(abs(1-Q-u),abs(1-E-v))<1e-10
            rows.append(dict(low=low,high=high,T=pi/(2*low),lost_number=Q,lost_energy=E,
                           source_vac_floor=exp(-Q),full_target=exp(-2*Q),peak_rate=sqrt(low*high)))
    save("collect-bands",rows)


if __name__=="__main__":
    controls()
    bands()
