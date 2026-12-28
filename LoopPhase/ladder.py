"""29Y. Optimal temporal return at fixed mean frequency change."""
from math import sqrt,pi,cos,sin,tan,hypot
import numpy as np
from scipy.optimize import brentq,minimize_scalar
from common import save
from null_cost import gate
from translate import device,scores,recipe

NS=(1,2,3,4,8,16,5,7,12,17)
RATES=(0.,.01,.1,.25,.4,.5,.6,.8,.95,1.)
SEED=2912701


def rate(plan):
    return .5*plan[1:].sum()


def phases(N,t,tail=False):
    m=N//2
    b=pi-(m+1)*t if tail else .5*(pi-m*t)
    c=sin(t)/tan(b)
    return b,c,hypot(1,c)


def template(N,t,tail=False):
    # Rows w, u and v. u and v label the input battery level.
    m=N//2
    if not t:
        p=np.zeros((3,N+1))
        p[0,0]=1
    elif tail and t>=pi/(m+1):
        return complete(N)
    else:
        b,c,q=phases(N,t,tail)
        g=2*c/(q+c)
        p=np.zeros((3,N+1))
        p[:,::2]=np.sin(b+t*np.arange(m+1))**2
        p[1,0]=0.
        p[0,0]/=g
        if not tail:
            p[2,2*m]=0.
            p[0,2*m]/=g
        p/=p[0].sum()
    return (p+p[[0,2,1],::-1])/2


def complete(N):
    m=N//2
    p=np.zeros((3,N+1))
    p[:,1:2*m:2]=np.sin(pi*np.arange(1,m+1)/(m+1))**2
    p/=p[0].sum()
    return (p+p[[0,2,1],::-1])/2


def frontier(N,f):
    if f<0 or f>1 or 2*f>N:
        raise ValueError("infeasible rate")
    if not N:
        return np.array([[1.],[0.],[0.]]),0.,0.,"fixed"
    if N==1:
        return np.array([[.5,.5],[0.,f],[f,0.]]),.5*(1-sqrt(1-2*f)),0.,"single"
    m=N//2
    last=pi/(m+1)
    mid=pi/(m+2) if N%2 else last
    if f==1:
        return complete(N),.5*(1-cos(last)),last,"complete"
    a=template(N,mid)
    b=template(N,mid,True) if N%2 else complete(N)
    if f<=rate(a):
        t=brentq(lambda x: rate(template(N,x))-f,0,mid,xtol=1.e-14)
        p=template(N,t)
        branch="ends"
    elif f<=rate(b):
        mix=(f-rate(a))/(rate(b)-rate(a))
        p=(1-mix)*a+mix*b
        t=mid
        branch="mixture"
    else:
        assert N%2
        t=brentq(lambda x: rate(template(N,x,True))-f,mid,last,xtol=1.e-14)
        p=template(N,t,True)
        branch="tail"
    _,c,q=phases(N,t,branch=="tail")
    # Stable version of (1 - (1-f)q - f cos t)/2.
    error=f*sin(t/2)**2-.5*(1-f)*c*c/(q+1)
    return p,error,t,branch


def scalar(N,f,tol):
    # Minimize the supporting functions directly without a reference profile.
    if N<=1:
        return .5*(1-sqrt(1-2*f))
    m=N//2
    end=pi/(m+1)
    if f==1:
        return .5*(1-cos(end))
    def value(t):
        _,_,q=phases(N,t,N%2 and t>pi/(m+2))
        return (1-f)*q+f*cos(t)
    cuts=[0.,pi/(m+2),end] if N%2 else [0.,end]
    vals=[value(t) for t in (cuts[:-1] if N%2 else cuts)]
    for a,b in zip(cuts,cuts[1:]):
        vals.append(minimize_scalar(value,bounds=(a,b),method="bounded",
                                    options={"xatol":tol}).fun)
    return .5*(1-min(vals))


def direct(plan,dephase=False):
    w,u,v=plan
    up,down=np.divide(plan[1:],w,where=w>0,out=np.zeros_like(plan[1:]))
    assert np.max(plan[1:]-w)<1.e-12 and abs(u[0])+abs(v[-1])<1.e-12
    return scores(device(np.clip(up,0,1),np.clip(down,0,1)),w,dephase=dephase)[0]


def run():
    rng=np.random.default_rng(SEED)
    rows=[]
    designs=[]
    for N in NS:
        for f in (*RATES,*rng.uniform(.0001,.4999 if N==1 else .9999,12)):
            if 2*f>N:
                continue
            p,e,t,branch=frontier(N,f)
            s=direct(p)
            y=scalar(N,f,1.e-12)
            coarse=scalar(N,f,.03)
            relaxed=.5*(1-sqrt(max(0.,1-(2*f/N)**2)))
            assert max(abs(s["mean_error"]-e),abs(s["f"]-f),abs(y-e),relaxed-e)<1.e-8
            if f==1:
                assert abs(e-sin(pi/(2*(N//2+1)))**2)<1.e-10
            if f==.4 and N==2:
                assert abs(e-.5*(1-f-sqrt(1-2*f)))<1.e-10
            rows.append(dict(N=N,f=f,error=e,branch=branch,theta=t,direct=s["mean_error"],
                             flip=s["f"],coarse=coarse,scalar=y,relaxation=relaxed,
                             commutator=s["commutator"],unitarity=s["unitarity"]))
            if f in (.1,.4,.6,.95,1.):
                for k,(w,u,v) in enumerate(p.T):
                    designs.append(dict(N=N,f=f,k=k,w=w,up=u,down=v))
    return rows,designs


def checks():
    for N in NS:
        p,e,t,branch=frontier(N,.4)
        w,u,d=recipe(N)
        yield dict(N=N,f=.4,optimal=e,mixed=direct(p,True)["mean_error"],
                   fixed=scores(device(u,d),w)[0]["mean_error"],branch=branch,
                   entry=rate(template(N,pi/(N//2+2))) if N>1 else "")


def scaling():
    rows=[]
    for N in (2,3,4,5,16,17,64,65,256,257,1024,1025,4096,4097):
        for f in (.1,.4,.8,1.):
            p,e,t,branch=frontier(N,f)
            rows.append(dict(N=N,f=f,scaled=e*N*N,error=e,theta=t,branch=branch))
    return rows


def fractional():
    # Two copies on offset spectra. Sort actual energies before assigning bins.
    rows=[]
    for width in (1.99,2.,2.25,3.75,4.99,5.1,7.5):
        N=int(width)
        p,e,_,_=frontier(N,.4)
        energies=np.r_[np.arange(N+1),np.arange(N+1)+width-N]
        data=np.concatenate((.31*p,.69*p),axis=1)
        order=np.argsort(energies)
        bins=np.floor(energies[order]+1.e-12).astype(int)
        joined=np.array([np.bincount(bins,r[order]) for r in data])
        assert np.max(abs(joined-p))<1.e-12
        achieved=direct(joined)["mean_error"]
        assert abs(achieved-e)<1.e-8
        rows.append(dict(width=width,gaps=N,f=.4,error=e,coarsened=achieved))
    return rows


def cost():
    row=gate("mixed_optimized",5/6+.002,.88-.002,.01,.95,.002)
    rng=np.random.default_rng(SEED+1)
    trials=[]
    for label,r in (("bounded",5/6+.002),("external",.878)):
        y=rng.binomial(row["launches"],r,50000)
        trials.append(dict(**row,case=label,rate=r,replications=len(y),
                           rejected=np.mean(y>=row["cutoff"])))
    return trials


if __name__=="__main__":
    data,designs=run()
    save("ladder-data",data)
    save("ladder-designs",designs)
    save("ladder-control",list(checks()))
    save("ladder-scaling",scaling())
    save("ladder-cost",cost())
    save("ladder-width",fractional())
