"""Compare positive, common timing gates on two rotating real waves."""
from math import pi
import numpy as np
from scipy.optimize import linprog
from common import save

rows=[]


def near(x,y,tol=1e-8):
    assert np.max(abs(np.asarray(x)-y)) < tol,(x,y)


def gate(n):
    a=pi/(2*n)
    w=np.sin(3*a)/(np.sin(a)+np.sin(3*a))
    return a*np.array([-3.,-1.,1.,3.]),np.array([1-w,w,w,1-w])/2


def real_scan(n,t,p,size):
    # Raw squared real projection on two normalized, equal populations.
    k=(n-1)//2
    ph=2*pi*np.arange(size)/size
    u=np.cos(k*t[:,None]+ph)
    v=np.cos((k+1)*t[:,None]+ph)
    raw=np.einsum('i,ijk->jk',p,(u[:,:,None]+v[:,None,:])**2)/4
    f=np.fft.fft2(raw)/size**2
    near(f[0,0],.25)
    return np.array([8*f[-1,1],16*f[2,0],8*f[1,1],16*f[0,2]])


def constants(n):
    a=pi/(2*n)
    c=np.cos(a)
    A=np.cos(2*a)/c
    B=2/(n*np.sin(2*a))
    b=c*np.cos(2*a)
    D=np.tan(a)
    return A,np.array([(B+D)/2,-B*b,(B-D)/2])


def record(tag,n,t,p):
    freqs=np.array([1,n-1,n,n+1])
    m=np.exp(1j*np.outer(freqs,t))@p
    for size in [9,23]:
        near(real_scan(n,t,p,size),m)
    A,coef=constants(n)
    bound=A+abs(coef)@abs(m[1:])
    row=dict(case=tag,n=n,span_cycles=np.ptp(t)/(2*pi),beat=abs(m[0]),
             low=abs(m[1]),middle=abs(m[2]),high=abs(m[3]),upper=bound,
             grid="",error="")
    rows.append(row)
    if min(p)>=0:
        assert abs(m[0])<=bound+1e-8
    return row


def grid(n,step,shift,eps=0.):
    # Symmetrization permits cosine-only LP. No generator for the optimum used here.
    t=(np.arange(n*step+1-shift)+.5*shift)*pi/(n*step)
    g=np.cos(np.outer([n-1,n,n+1],t))
    aeq=np.ones((1,len(t)))
    r=linprog(-np.cos(t),np.vstack([g,-g]),np.full(6,eps),
              A_eq=aeq,b_eq=[1.],method='highs',
              options=dict(dual_feasibility_tolerance=1e-10,primal_feasibility_tolerance=1e-10))
    assert r.success,r.message
    m=g@r.x
    assert max(abs(m))<eps+1e-8
    A,c=constants(n)
    ub=A+abs(c)@abs(m)
    assert -r.fun<ub+1e-8
    if not shift and eps==0:
        near(-r.fun,A,1e-6)
    rows.append(dict(case="leak_lp" if eps else ("offset_lp" if shift else "grid_lp"),
                     n=n,span_cycles="",beat=-r.fun,low=abs(m[0]),middle=abs(m[1]),
                     high=abs(m[2]),upper=ub,grid=len(t),error=ub+r.fun))


def main():
    rng=np.random.default_rng(55602)
    for n in range(3,202,2):
        t,p=gate(n)
        A,h=constants(n)
        r=record("shortest",n,t,p)
        near([r["low"],r["middle"],r["high"],r["beat"]],[0.,0.,0.,A])
        # Independent pointwise search for a wrong sign in the dual.
        u=np.r_[np.linspace(0,pi,10201),pi*np.linspace(0,3,n+400)/n,t]
        f=A-np.cos(u)+h@np.cos(np.outer([n-1,n,n+1],u))
        assert min(f)>-1e-8
        near(f[-4:],0.)
    for n in [3,5,7,21,41]:
        for step in [12,48,192]:
            for shift in [0,1]:
                grid(n,step,shift)
        t,p=gate(n)
        record("causal",n,t-t.min(),p)
        # A box with the same span and another with a full cycle.
        for tag,w in [("same_box",np.ptp(t)),("full_box",2*pi)]:
            x,g=np.polynomial.legendre.leggauss(96)
            r=record(tag,n,w*x/2,g/2)
            r["span_cycles"]=w/(2*pi)  # interval endpoints, not the extreme quadrature nodes
            near([r[k] for k in ["beat","low","middle","high"]],
                 abs(np.sinc(np.array([1,n-1,n,n+1])*w/(2*pi))))
        for _ in range(5):
            record("generic",n,rng.uniform(0,2*pi,13),rng.dirichlet(np.ones(13)))
    for eps in [.001,.01,.02,.05,.1,.2]:
        grid(3,1024,0,eps)
    t=2*pi*np.arange(16)/16
    r=record("signed",3,t,(1+2*np.cos(t))/16)
    near([r["low"],r["middle"],r["high"],r["beat"]],[0.,0.,0.,1.])
    assert r["upper"]<r["beat"]
    save("beattime-data",rows)
    print(len(rows),rows[0],rows[-6])


if __name__=="__main__":
    main()
