"""Infimum over a free future. Compare causal integration with a real-time variational solve."""
from math import pi,sqrt,acosh,atan,log
import numpy as np
from scipy.linalg import solve,toeplitz
from scipy.integrate import quad
from common import save

one=4*log(2)/pi
triangle=([0.,1.,2.],[1.,-1.])
held=([0.,.75,1.25,2.5],[1.,-2.,.2])
deadlines=(.5,1.,4/3,2.,3.,4.,8.)


def front(spec,T):
    knots,vals=spec
    points=sorted(set([x for x in knots if x<T]+[T]))
    p=np.r_[np.array(vals,float),0.][:len(points)-1]
    return np.array(points),p


def terms(spec,T):
    knots,vals=front(spec,T)
    return list(zip(knots[:-1],np.diff(np.r_[0.,vals])))


def half(seq,t):
    return (2/sqrt(pi))*sum(q*sqrt(max(0.,t-a)) for a,q in seq)


def analytic(seq,T):
    def integral(a,b):
        x=T-max(a,b)
        d=abs(a-b)
        if x<=0:
            return 0.
        if d==0:
            return x**2/2
        return .5*((x+d/2)*sqrt(x*(x+d))-(d/2)**2*acosh(1+2*x/d))
    return 4/pi*sum(u*v*integral(a,b) for a,u in seq for b,v in seq)


def integrate(seq,T):
    return quad(lambda t:half(seq,t)**2,0,T,points=[a for a,q in seq],epsabs=2e-12,limit=150)[0]


def antiderivative(x):
    y=abs(np.asarray(x))
    return y*y*(.5*np.log(np.where(y==0,1.,y))-.75)/pi


def kernel(a,b,c,d):
    P=antiderivative
    return P(b-d)-P(a-d)-P(b-c)+P(a-c)


def optimize(spec,T,L,r):
    # Independent full log kernel, no causal filter or formula in the solve.
    k,v=front(spec,T)
    a,b=k[:-1],k[1:]
    old=kernel(a[:,None],b[:,None],a,b)
    dt=1/r
    n=int(L*r)
    start=T+np.arange(n)*dt
    end=start+dt
    linear=v@kernel(a[:,None],b[:,None],start,end)
    Q=toeplitz(kernel(start[0],end[0],start,end))
    mat=np.empty((n+1,n+1))
    mat[:-1,:-1]=Q
    mat[-1,:-1]=mat[:-1,-1]=dt
    mat[-1,-1]=0.
    x=solve(mat,-np.r_[linear,(b-a)@v],assume_a="sym")[:-1]
    value=v@old@v+2*linear@x+x@Q@x
    assert abs((b-a)@v+x.sum()*dt)<1e-10
    return value,dt*(x@x),x


def future(seq,T,width):
    # Invert a filter whose future response falls linearly to zero.
    last=half(seq,T)
    def wave(x):
        if x<=0:
            return sum(q for a,q in seq)
        smooth=sum(q*atan(sqrt((T-a)/x)) for a,q in seq)*2/pi
        if width==0:
            assert abs(last)<1e-12
            return smooth
        return smooth-2*last/sqrt(pi)/(sqrt(x)+sqrt(max(0.,x-width)))*min(1.,x/width)
    return wave


def check_future(seq,T,width):
    v=future(seq,T,width)
    last=half(seq,T)
    def verify(x):
        # Forward Abel integral with a change of variable at its singular end.
        old=half(seq,T+x)-sum(q for a,q in seq)*2*sqrt(x/pi)
        pts=[sqrt(x-width)] if 0<width<x else []
        new=2/sqrt(pi)*quad(lambda y:v(max(0.,x-y*y)),0,sqrt(x),points=pts,epsabs=1e-10,limit=250)[0]
        target=last*max(0.,1-x/width) if width else 0.
        return abs(old+new-target)
    err=max(verify(u) for u in (.001,.05,.5,2.,8.))
    assert err<1e-7
    pts=sorted(set([0.,width,1.,10.]))
    energy=sum(quad(lambda x:v(x)**2,a,b,epsabs=1e-10,limit=250)[0] for a,b in zip(pts,pts[1:]))
    energy+=quad(lambda x:v(x)**2,10,np.inf,epsabs=1e-10)[0]
    return dict(T=T,width=width,endpoint=last,extra_action=last**2*width/3,
             energy_after=energy,inverse_error=err,log_coefficient=last**2/pi)


def main():
    rows=[]
    grid=[]
    for name,spec in (("triangle",triangle),("held",held)):
        for T in deadlines if name=="triangle" else (.6,1.25,2.5,4.):
            seq=terms(spec,T)
            a=analytic(seq,T)
            area=integrate(seq,T)
            assert abs(a-area)<1e-7
            rows.append(dict(case=name,T=T,half=half(seq,T),causal=a,integrated=area,
                        as_fraction_of_triangle=a/one))
            for L,r in ((2,8),(8,8),(32,8),(32,16),(32,32)):
                val,energy,x=optimize(spec,T,L,r)
                assert val>=a-1e-7
                grid.append(dict(case=name,T=T,length=L,points_per_unit=r,value=val,
                          bound=a,excess=val-a,relative=val/a-1,energy_after=energy,first=x[0]))
                if name=="triangle" and T==2. and r==32:
                    assert val/a<1.02
                    save("credit-continuation",[dict(time=T+i/r,width=1/r,amplitude=y) for i,y in enumerate(x)])
    save("credit-check",rows)
    save("credit-grid",grid)
    seq=terms(triangle,10.)
    save("credit-data",[dict(t=t,voltage=(1 if t<1 else -1 if t<2 else 0),
                     half=half(seq,t),credit=analytic(seq,t),total=one)
                     for t in np.linspace(0,6,601)])
    fut=[check_future(terms(triangle,2.),2.,2.**(-k)) for k in (0,2,4,6,8,10,12,14)]
    fut.append(check_future(terms(triangle,4/3),4/3,0.))
    save("credit-energy",fut)
    # Broken rule and an easy compact continuation: another scaled triangle.
    # Use only the log kernel and the actual time bins to compute the totals.
    edges=np.arange(5.)
    v=np.array([1.,-1.,0.,0.])
    w=np.roll(v,2)
    k=kernel(edges[:-1,None],edges[1:,None],edges[:-1],edges[1:])
    scale=-(v@k@w)/(w@k@w)
    trials=[]
    for s in (0.,scale,.125,-.125):
        completed=v+s*w
        val=completed@k@completed
        trials.append(dict(scale=s,energy=completed@completed,early=one,final=val,
                    excess_fraction=1-val/one,margin_after_two_errors=1-val/one-.01,
                    reject_typical=1-val/one>.01,reject_worst=1-val/one>.02))
    # A finite compact continuation is the primary rejection comparison.
    finite=min(r["value"] for r in grid if r["case"]=="triangle" and r["T"]==2.)
    save("credit-rejection",[dict(early=one,future_upper=finite,overshoot=1-finite/one,
                worst_reading=1-finite/one-.01,threshold=.01,robust=1-finite/one>.02)])
    save("credit-test",trials)


if __name__=="__main__":
    main()
