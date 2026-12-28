"""29V. One fixed, initially blank pointer. Read at a single terminal time."""
from math import pi,acos,asin,sqrt
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import solve_ivp
from scipy.optimize import brentq,minimize
from speed import root,histogram,poisson_matrix
from when import kernel
from null_cost import gate
from common import save

NS=(2,3,4,8,5,12)
SEED=2912401


class Curve:
    def __init__(self,n,S,N=128):
        self.n=n
        self.S=S
        self.p=histogram(n,S)
        self.z=self.p[0]
        t,w=roots_legendre(N)
        phi=(t+1)*pi/4
        u=sqrt(S)*np.sin(phi)
        self.dl=w*pi/4*sqrt(S)*np.cos(phi)*np.array(
            [np.linalg.norm(root(n,v)[1]) for v in u])
        r=np.sin(pi*np.arange(n)/n)**2
        # p0(s)-p0(S), computed without subtracting two nearly equal values.
        self.gap=np.mean(np.exp(-np.outer(u*u,r))*
                         (-np.expm1(-np.outer(S*np.cos(phi)**2,r))),axis=1)
        self.rho=np.sqrt(self.z+self.gap)
        self.length=self.dl.sum()

    def price(self,b,constant=False):
        theta=asin(sqrt(min(1.,max(0.,b/self.z))))
        if not theta:
            return 0. if constant else float(self.length)
        def total(k):
            return k*np.sum(self.dl/self.rho/np.sqrt(self.gap+self.z*(1-k*k)))
        upper=sqrt(self.z)
        if total(1.)*upper<=theta+1.e-11:
            assert abs(total(1.)*upper-theta)<1.e-9
            k=1.
        else:
            k=brentq(lambda k: upper*total(k)-theta,0,1,xtol=1.e-14)
        if constant:
            return k*upper
        return k*upper*theta+np.dot(self.dl,np.sqrt(self.gap+self.z*(1-k*k))/self.rho)


def fill(p,R,budget):
    caps=p.copy()
    caps[0]=min(caps[0],budget)
    if sum(caps)<R-1.e-12:
        raise ValueError("report rate exceeds capacity")
    t=R
    for i,c in enumerate(sorted(caps)):
        if t/(len(p)-i)<=c+1.e-14:
            return np.minimum(caps,t/(len(p)-i))
        t-=c
    return caps


def correct(b):
    return np.sum(np.sqrt(b))**2/len(b)


def pointer(p,b):
    # Rows indexed by arrival. Columns 0...n-1 blank, n...2n-1 labelled.
    n=len(p)
    F=np.exp(2j*pi*np.outer(np.arange(n),np.arange(n))/n)
    return np.column_stack((F*np.sqrt(np.maximum(0.,p-b)),(F*np.sqrt(b))@F.conj().T/sqrt(n)))


def physical_check(curve,name,b):
    n,S,p=curve.n,curve.S,curve.p
    V=pointer(p,b)
    confusion=abs(V[:,n:])**2
    reports=np.sum(confusion,axis=1)
    flags=abs(np.fft.fft(V[:,n:],axis=0)/n)**2
    measured=np.sum(flags,axis=1)
    deviation=max(np.max(abs(V@V.conj().T-kernel(n,S))),
                  np.max(abs(reports-b.sum())),np.max(abs(measured-b)),
                  abs(np.trace(confusion)/n-correct(b)))
    assert deviation<1.e-9
    endpoint=acos(sqrt(max(0,p[0]-b[0])))
    L=curve.price(b[0])
    assert L>=endpoint-1.e-9 and L>=curve.length-1.e-9
    if n<=3:
        assert abs(endpoint-L)<1.e-9
    return dict(n=n,S=S,case=name,reports=b.sum(),correct=correct(b),
                wrong=b.sum()-correct(b),bright_report=b[0],endpoint=endpoint,
                path=L,unread=curve.length,extra=L-curve.length,check=deviation)


def designs(n,S):
    c=Curve(n,S)
    p=c.p
    R=n*p.min()
    yield physical_check(c,"unread",np.zeros(n))
    yield physical_check(c,"perfect",np.full(n,R/n))
    yield physical_check(c,"always",p)
    yield physical_check(c,"free",np.r_[0.,np.full(n-1,R/n)])
    yield physical_check(c,"free_scaled",np.r_[0.,p[1:]*((n-1)*p.min()/p[1:].sum())])
    if n==4 and S==4:
        for cap in np.linspace(0,.15,61):
            yield physical_check(c,"scan",fill(p,.6,cap))


def independent(n,S,b,steps):
    # Optimize the segment angles directly. No geodesic parameter as input.
    times=S*np.sin(np.linspace(0,pi/2,steps+1))**2
    x=np.sqrt(poisson_matrix(n,times))
    end=asin(sqrt(b/x[-1,0]**2))
    a=x[:-1,0]*x[1:,0]
    h=np.sum(np.diff(x,axis=0)**2,axis=1)
    def function(z):
        d=z-z.mean()+end/steps
        chord=np.sqrt(h+4*a*np.sin(.5*d)**2)
        grad=a*np.sin(d)/(chord*np.sqrt(1-chord**2/4))
        return np.sum(2*np.arcsin(chord/2)),grad-grad.mean()
    sol=minimize(function,np.zeros(steps),method="L-BFGS-B",jac=True,
                 options={"ftol":1.e-15,"gtol":1.e-10,"maxiter":3000,"maxcor":16})
    return sol.fun,sol.nit,np.max(abs(sol.jac))


def validation():
    rows=[]
    for n in (2,4,5):
        c=Curve(n,4)
        small=Curve(n,4,48)
        for b in (c.p.min(),.85*c.z):
            L=c.price(b)
            for steps in (32,128,512):
                val,nit,grad=independent(n,4,b,steps)
                if steps==512:
                    assert abs(val-L)<1.e-4
                rows.append(dict(n=n,bright_report=b,steps=steps,continuous=L,
                                 low_order=small.price(b),direct=val,delta=L-val,
                                 iterations=nit,gradient=grad))
    return rows


def controls():
    # Two-slot perfect-at-stop device, read the flag twice instead.
    p=np.array([1.,0.])
    def turn(a):
        c,s=np.cos(a),np.sin(a)
        return np.array([[c,-s],[s,c]])
    U,V=turn(pi/4),turn(pi/3-pi/4)
    after=U@p
    direct=V@after
    branches=(V@np.diag(after))**2
    assert abs(direct[1]**2-.75)<1.e-12 and abs(branches[1,:].sum()-.5)<1.e-12
    # With an uncharged rotation before read, one may instead extract
    # success p_min from every Fourier output of the unread construction.
    n=4
    f=histogram(n,4)
    factor=np.sqrt(f.min()/f)
    return [dict(test="read twice",ideal=direct[1]**2,observed=branches[1,:].sum(),
                 defect="prior flag can become blank",rate=branches[0,1]/after[1]**2),
            dict(test="rotated reader",ideal=n*f.min(),observed=np.sum(f*factor**2),
                 defect="reports on initial blank",rate=factor[0]**2)]


def cost():
    L=Curve(4,4).length
    cap=.01*(2*L+.01)
    plan=gate("bright_and_label",cap+.002,.15-.002,.01,.95,.002)
    rng=np.random.default_rng(SEED)
    rows=[]
    for name,p in (("cap",cap+.002),("design",.148)):
        y=rng.binomial(plan["launches"],p,50000)
        rows.append(dict(**plan,case=name,rate=p,replications=len(y),
                         rejection=np.mean(y>=plan["cutoff"])))
    return rows


def integrate(n,tol):
    # Jointly propagate pointer angle, orthogonal completion and accumulated
    # speed using the prescribed generator rather than the terminal amplitudes.
    c=Curve(n,4)
    b=np.full(n,min(.6/n,c.p.min()))
    h=c.price(b[0],constant=True)
    alpha=np.arcsin(np.sqrt(b/c.p))
    def field(u,y):
        r,d=root(n,u)
        rate=h*np.linalg.norm(d)/(r[0]*sqrt(r[0]**2-h*h))
        phi=alpha.copy()
        phi[0]=y[0]
        x=np.r_[r*np.cos(phi),r*np.sin(phi)]
        dx=np.r_[d*np.cos(phi),d*np.sin(phi)]
        dx[0]-=rate*x[n]
        dx[n]+=rate*x[0]
        H=np.outer(dx,x)-np.outer(x,dx)
        return np.r_[rate,np.linalg.norm(dx),(H@y[2:].reshape(2*n,2*n)).ravel()]
    sol=solve_ivp(field,(0,2),np.r_[0.,0.,np.eye(2*n).ravel()],method="DOP853",
                  rtol=tol,atol=tol/10)
    assert sol.success
    y=sol.y[:,-1]
    U=y[2:].reshape(2*n,2*n)
    col=U[:,0]
    F=np.exp(2j*pi*np.outer(np.arange(n),np.arange(n))/n)
    V=np.column_stack((F*col[:n],(F*col[n:])@F.conj().T/sqrt(n)))
    err=np.max(abs(V-pointer(c.p,b)))
    unit=np.max(abs(U.T@U-np.eye(2*n)))
    if tol<=1.e-11:
        assert max(err,unit,abs(y[1]-c.price(b[0])))<1.e-9
    return dict(n=n,tol=tol,field_calls=sol.nfev,rotation=y[1],price=c.price(b[0]),
                amplitude_error=err,unitarity=unit)


if __name__=="__main__":
    save("pointer-data",[r for n in NS for S in (4,1,12) for r in designs(n,S)])
    save("pointer-check",validation())
    save("pointer-controls",controls())
    save("pointer-cost",cost())
    save("pointer-ode",[integrate(n,tol) for n in NS for tol in (1.e-6,1.e-12)])
