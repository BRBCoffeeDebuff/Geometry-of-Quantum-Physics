"""40P. Two positive output frequencies, two fixed gates and two colors."""
from math import ceil, log, exp, sqrt, pi
from fractions import Fraction as F
import numpy as np
from scipy.special import roots_legendre
from common import save
from pairtime_bounds import certificates


def mesh(m,a=.4):
    x,w=roots_legendre(m)
    p=np.array([0.,a-.05,a+.05,1.])
    r=(p[:-1,None]+np.diff(p)[:,None]*(x+1)/2).ravel()
    return r,(np.diff(p)[:,None]*w/2).ravel()


def kernel(x,y,b):
    d=x[:,None]-y[None,:]
    return b/pi*np.sinc(b*d/pi)*np.sinc(.001*b*d/pi)


def solve(bands,m=40,a=.4):
    r,w=mesh(m,a)
    P=abs(r-a)<.05
    v=np.sqrt(w)
    K=np.mean([kernel(r,r,b) for b in bands],axis=0)*np.outer(v,v)
    eig,X=np.linalg.eigh(K+np.diag(P.astype(float)))
    g=X[:,-1]*np.sign(X[P,-1].sum())/v
    value=eig[-1]
    def amplitude(z):
        k=np.mean([kernel(z,r,b) for b in bands],axis=0)
        return (k@(w*g))/(value-(abs(z-a)<.05))
    peak=np.linalg.eigvalsh(K[np.ix_(P,P)])[-1]
    return value,amplitude,peak


def direct(g,b,m=48,k=60,h=12,a=.4,shift=0.,span=1.):
    # At fixed total, propagate the pair directly to a delay. Integrating over
    # common arrival time removes cross terms between different totals.
    r,w=mesh(m,a)
    E,p=roots_legendre(h)
    t,v=roots_legendre(k)
    f=g(r)
    mass=np.vdot(f,w*f).real
    share=np.sum((abs(r-a)<.05)*w*abs(f)**2)/mass
    coincidence=0.
    for energy,weight in zip(b*(1+.001*E),p/2):
        phases=np.exp(-1j*energy*np.outer(span*t+shift,r))
        field=phases@(w*f)*sqrt(energy/(2*pi*mass))
        coincidence+=weight*span*(v@abs(field)**2)
    return mass,share,coincidence


def name(bands):
    return "+".join(map(str,bands))


def check():
    data=[]
    grid=[]
    for bands,a in [((2,),.4),((14,),.4),((2,14),.4),((6,),.4),((2,14),.5)]:
        val,g,peak=solve(bands,48,a)
        for b in bands:
            norm,share,time=direct(g,b,a=a)
            data.append(dict(case=name(bands),a=a,b=b,total=val,share=share,time=time,
                             single_score=(share+time)/2,strict_share_time=peak,
                             LP=(1+sqrt(peak))/2))
        for m,n,k,h in [(3,48,60,12),(6,48,60,12),(12,48,60,12),(32,48,60,12),
                        (48,4,60,12),(48,12,60,12),(48,48,4,12),(48,48,10,12),
                        (48,48,60,1),(48,48,60,2),(48,64,80,16)]:
            s,y,_=solve(bands,m,a)
            norm,share,time=np.mean([direct(y,b,n,k,h,a) for b in bands],axis=0)
            grid.append(dict(case=name(bands),a=a,solver=m,frequencies=n,times=k,totals=h,
                             eigen=s,direct=share+time,norm=norm,error=abs(share+time-val)))
            if n==64:
                assert max(abs(share+time-val),abs(norm-1),abs(s-val))<1.e-8
    save("pairtime-data",data)
    save("pairtime-grid",grid)


def alternatives():
    rows=[]
    _,g,_=solve((2,14))
    _,g2,_=solve((2,))
    _,g14,_=solve((14,))
    flat=lambda r:np.ones_like(r)
    for label,shapes,window,offset,loss in [
        ("common",[g,g],[1.,1.],0.,0.),("adapted",[g2,g14],[1.,1.],0.,0.),
        ("wrong_pair",[g14,g2],[1.,1.],0.,0.),("flat",[flat,flat],[1.,1.],0.,0.),
        ("phase_only",[g,lambda r:g(r)*np.exp(8j*r)],[1.,1.],0.,0.),
        ("clock_rescaled",[g2,g2],[1.,1/7],0.,0.),
        ("offset",[g,g],[1.,1.],.2,0.),("loss",[g2,g14],[1.,1.],0.,.03)]:
        a,b=[direct(f,x,span=t,shift=offset)[1:] for f,x,t in zip(shapes,[2,14],window)]
        rate=(sum(a)+sum(b))/4
        rows.append(dict(case=label,share1=a[0],time1=a[1],share2=b[0],time2=b[1],
                         detected=1-loss,conditional=rate,score=(1-loss)*rate))
    save("pairtime-controls",rows)
    r,w=mesh(100)
    rows=[]
    for x,y,z,t in zip(r,g2(r),g14(r),g(r)):
        rows.append(dict(r=x,slow=y,fast=z,shared=t))
    save("pairtime-shapes",rows)
    rows=[]
    for b in np.linspace(2.,20.,91):
        low=solve((2,),24)[0]
        high=solve((b,),24)[0]
        common=solve((2,b),24)[0]
        rows.append(dict(b=b,shared=common/2,adapted=(low+high)/4,
                         gap=(low+high-2*common)/4))
    save("pairtime-curve",rows)


def decision(bounds):
    b={r['case']:r for r in bounds}
    U=F(str(b['2+14']['above']))/2
    L=(F(str(b['2']['below']))+F(str(b['14']['below'])))/4
    bias=F(2,1000)
    mid=(L+U)/2
    slack=(L-U)/2-bias
    assert slack>0
    n=ceil(log(100)/(8*float(slack)**2))
    cut=(4*n*mid).__floor__()+1
    save("pairtime-test",[dict(shared_upper=float(U),adapted_lower=float(L),
         bias=float(bias),threshold=float(mid),per_group=n,launches=4*n,cut=cut,
         each_bound=exp(-8*n*float(slack)**2),previous=exp(-8*(n-1)*float(slack)**2))])


if __name__=="__main__":
    decision(certificates())
    check()
    alternatives()
