"""39R. Optimize the physical line weight at fixed mean radiated energy."""
import numpy as np
from math import pi,log
from scipy.linalg import eigh,solve_toeplitz
from scipy.optimize import brentq
from common import read,save

A0=log(2)/pi
X=2**25
Y=10**9


def mesh(n,a):
    # Cluster endpoints and the pulse reversal. Extra knots cover the early gate.
    t=np.linspace(0,1,n//2+1)
    t=.5*t*t*(3-2*t)
    u=np.r_[t,1-t[-2::-1]]
    if a:
        e=np.linspace(0,1,n//2+1)
        u=np.r_[-a*(1-e[:-1]**2*(3-2*e[:-1])),u]
    return np.rint(u*X)/X


def shape(t):
    return np.maximum(0,np.minimum(t,1-t))


class Fit:
    def __init__(self,n,a):
        t=mesh(n,a)
        self.t=t
        dx=np.diff(t)
        self.c=c=np.sqrt(dx)
        d=abs(t[:,None]-t[None,:])
        p=d*d*(np.log(np.where(d>0,d,1))*.5-.75)/pi
        K=(p[1:,1:]+p[:-1,:-1]-p[:-1,1:]-p[1:,:-1])/c[:,None]/c[None,:]
        self.l,self.U=eigh(K)
        h=shape(t)
        self.v=self.U.T@((h[1:]+h[:-1])*c/2)
        self.u=self.U.T@c

    def solution(self,E):
        # Solve in the zero-area subspace by eliminating a multiplier.
        q=1/(self.l+.25/E)
        offset=(q*self.u)@self.v/((q*self.u)@self.u)
        r=q*(self.v-offset*self.u)
        return r@self.v/A0,r,offset

    def threshold(self,m):
        # On long intervals the raw kernel may be indefinite on the mean.
        def fun(e):
            return self.solution(e)[0]*m-10.8
        if fun(2e5)<0:
            return None
        return brentq(fun,.05,2e5,xtol=1.e-10)

    def trial(self,E):
        _,r,c=self.solution(E)
        return self.U@r/self.c,c


def scan():
    grid=[]
    for a in [0,.25,4]:
        for n in [64,128,256,512,1024]:
            f=Fit(n,a)
            for m in ([15] if a else [15,16,20]):
                e=f.threshold(m)
                grid.append(dict(early=a,solver="clustered",copies=m,n=len(f.c),cost=e))
    # Independent two-column Toeplitz solves in a uniform physical clock.
    for n in [64,256,1024,2048]:
        t=np.arange(n+1)/n
        x=(t[1:]+t[:-1])/2
        h=shape(x)
        p=t*t*(np.log(np.where(t==0,1,t))/2-.75)/pi
        kernel=-n*np.diff(np.r_[p[1],p],n=2)
        def info(E):
            k=kernel.copy()
            k[0]+=.25/E
            r,c=solve_toeplitz(k,np.array([h,np.ones(n)]).T).T
            return h@(r-c*(sum(r)/sum(c)))/(n*A0)
        for m in [15,16,20]:
            u=10.8/m
            val=brentq(lambda E:info(E)-u,.05,2e5) if info(2e5)>u else ""
            grid.append(dict(early=0,solver="uniform",copies=m,n=n,cost=val))
    save("effort-grid",grid)


def angle(g,t,n):
    # Variance from the free log series in the cosine angle, integrated by parts.
    L=t[-1]-t[0]
    theta=np.arccos(np.clip(2*(t-t[0])/L-1,-1,1))
    jumps=np.diff(np.r_[0.,g,0.])
    total=(.25*L*jumps@(np.sin(theta)**2))**2
    for j in range(2,n+1,256):
        k=np.arange(j,min(j+256,n+1))
        q=np.cos((k-1)[:,None]*theta)/(k-1)[:,None]-np.cos((k+1)[:,None]*theta)/(k+1)[:,None]
        total+=np.sum((.25*L*(q@jumps))**2/k)
    return 2*total/pi


def checks():
    raw=read("effort-trial")
    control=[]
    for z in read("effort-bounds"):
        if z["side"]!="sufficient":
            continue
        m,a,E=int(z["copies"]),float(z["early"]),float(z["cost"])
        r=[w for w in raw if w["id"]==z["id"]]
        t=np.array([int(w["node"])/X for w in r])
        g=np.array([int(w["slope"])/Y for w in r[:-1]])
        dx=np.diff(t)
        g-=dx@g/(1+a)
        D=dx@g**2
        V=float(z["vacuum"])
        M=float(z["load"])
        p=E/D
        noise=1/(4*p)
        amp=2*np.sqrt(m/A0)*M
        for n in [1024,32768]:
            estimate=angle(g,t,n)
            control.append(dict(id=z["id"],modes=n,projected=estimate,vacuum=V,
                 absolute=abs(estimate-V),work=p*D,momentum_variance=p,added_noise=noise,
                 mean_at_one=amp,S=amp**2/(4*(V+noise)),omitting_noise=amp**2/(4*V)))
        assert abs(estimate-V)<1e-6 and abs(D-float(z["slope_norm2"]))<1e-10
    save("effort-check",control)
    from scipy.stats import chi2
    row=next(v for v in control if v["id"]=="20-0-s")
    V=row["vacuum"]
    predicted=V+row["added_noise"]
    threshold=(V+predicted)/2
    n=2000
    wrong=chi2.sf((n-1)*threshold/(V+.002),n-1)
    miss=chi2.cdf((n-1)*threshold/(predicted-.002),n-1)
    assert max(wrong,miss)<.005
    save("effort-test",[dict(blank=V,full=predicted,midpoint=threshold,n=n,
                            systematic=.002,false_alarm=wrong,miss=miss)])


def variants():
    # Same cubic knot interpolation as in 39Q.
    t=mesh(64,0)
    x=2*t-1
    w=np.rint(1e8*x*np.arccosh(1/np.where(x==0,1,np.abs(x)))/pi)/1e8
    dx=np.diff(t)
    g=np.diff(w)/dx
    v=angle(g,t,16384)
    d=dx@g**2
    h=dx@abs(w[1:]+w[:-1])/2
    rows=[]
    for name,load,vac,D in [("ramp",h,v,d),("polynomial",1/16,1/(12*pi),1/5)]:
        for m in [15,16,20]:
            gap=m*load**2/(A0*10.8)-vac
            rows.append(dict(weight=name,copies=m,asymptote=m*load**2/(A0*vac),D=D,
                          threshold=D/(4*gap) if gap>0 else "unreachable"))
    save("effort-controls",rows)
    f=Fit(1024,0)
    curves=[]
    for e in np.logspace(-3,4,141):
        eff=f.solution(e)[0]
        curves.append(dict(energy=e,information=eff,low=e/(12*A0),
           ideal=1/(2*log(2)),ramp=h*h/(A0*(v+d/(4*e))),
           polynomial=(1/16)**2/(A0*(1/(12*pi)+1/(20*e))),
           leading_coefficient=(1/(2*log(2))-eff)*e/log(4*e)))
    save("effort-data",curves)
    shapes=[]
    for e in (1.,38.1,2044.):
        g,_=f.trial(e)
        w=np.r_[0,np.cumsum(g*np.diff(f.t))]
        for t,y in zip(f.t,w):
            shapes.append(dict(energy=e,t=t,weight=y,relative=y/max(w)))
    save("effort-shape",shapes)


def certify():
    from effort_cert import verify
    data=[]
    for m,a,n,lo,hi,k in [(15,0,512,2010,2044,8),(16,0,256,37.9,38.1,4),
                           (20,0,128,6.5,6.57,4),(15,.25,128,11.5,11.63,4),
                           (15,4,128,4.6,4.7,4)]:
        solver=Fit(n,a)
        for side,E in [("necessary",lo),("sufficient",hi)]:
            g,c=solver.trial(E)
            for s,v in zip(solver.t,np.r_[g,0.]):
                data.append(dict(id=f"{m}-{a}-{side[0]}",copies=m,early=a,energy=E,side=side,
                         sub=k if side=="necessary" else 1,node=round(s*X),slope=round(v*Y),offset=round(c*Y)))
    save("effort-trial",data)
    verify()


if __name__=="__main__":
    certify()
    scan()
    checks()
    variants()
