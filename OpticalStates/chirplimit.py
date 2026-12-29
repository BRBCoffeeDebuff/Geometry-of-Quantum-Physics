"""40R. Two input phases, one energy-conserving pair conversion."""
from math import ceil,cos,exp,log,pi,sqrt
import numpy as np
from scipy.integrate import quad
from scipy.signal import fftconvolve
from scipy.special import exp1
from common import save

T=16*pi
L=log(2)


def continuous(t,second=False):
    def integrand(d):
        value=1.
        if second:
            opposite=exp(-2*max(0,L-d))-.25
            value+=opposite*(1-2*cos(t*d*L))
        return exp(-d)*value/(1+(t*d)**2)
    return sum(quad(integrand,a,b,epsabs=2.e-12,epsrel=2.e-12,limit=600)[0]
               for a,b in [(0,L),(L,np.inf)])


def analytic(t):
    if not t:
        return 1.
    z=1j/abs(t)
    return -(np.exp(z)*exp1(z)).imag/abs(t)


def direct(n,dx,t,second=False,delay=0.):
    # Full output, including all local phases of the quadratic input mask.
    x=(np.arange(n)+.5)*dx
    E=x[:,None]+x[None,:]
    A=np.exp(-.5*E+1j*(t*.5*E**2+delay*E))
    if second:
        A[np.ix_(x>L,x>L)]*=-1
    A/=np.linalg.norm(A)
    rho=A@A.conj().T
    return np.vdot(rho,rho).real


def exchange(n,dx,t,second=False):
    # Direct difference distribution of the discrete spectrum and exact
    # geometric sums for the unobserved frequency of the exchange amplitude.
    x=(np.arange(n)+.5)*dx
    w=np.exp(-x)
    w/=w.sum()
    def positive(v):
        a=fftconvolve(v,v[::-1],mode="full")[n-1:]
        a[1:]*=2
        return a
    diff=positive(w)
    z=-dx+1j*t*dx**2*np.arange(n)
    def partial(m):
        return w[0]*np.expm1(z*m)/np.expm1(z)
    full=partial(n)
    base=abs(full)**2
    value=diff@base
    if second:
        lower=(x<=L)
        crossed=diff-positive(w*lower)-positive(w*(~lower))
        value+=crossed@(abs(2*partial(int(lower.sum()))-full)**2-base)
    return float(value)


def reference():
    rows=[]
    controls=[]
    for name,t,pre,second,delay in [
        ("flat",0,0,False,0),("chirp",T,0,False,0),("linear",0,0,False,T),
        ("held",3.5,0,False,0),("preadapted",0,-T,False,0),
        ("compensated",T,-T,False,0),("halfwarp",T,-T/2,False,0),
        ("two",0,0,True,0),("two_shifted",T,0,True,0),("two_held",3.5,0,True,0)]:
        s=t+pre
        p=continuous(s,second)
        if not second:
            assert abs(analytic(s)-p)<1.e-10
        n=32*4096
        fine=exchange(n,L/4096,s,second)
        assert abs(fine-p)<1.e-6
        rows.append(dict(case=name,t=t,pre=pre,delay=delay,purity=p,
                    effective=1/p,split=(1-p)/2,sampled=fine,error=abs(fine-p),
                    formula="" if second else float(analytic(s))))
        for k in (8,16,32):
            r=direct(32*k,L/k,s,second,delay)
            f=exchange(32*k,L/k,s,second)
            assert abs(r-f)<1.e-9
            controls.append(dict(case=name,n=32*k,step=L/k,matrix=r,exchange=f,
                                 method_error=abs(r-f),continuum_error=abs(f-p)))
    save("chirplimit-data",rows)
    save("chirplimit-matrix",controls)


def resolution():
    rows=[]
    for name,t,second in [("chirp",T,False),("two_shifted",T,True),("held",3.5,False)]:
        p=continuous(t,second)
        for boxes,k in [(32,k) for k in [4,16,64,256,1024,2048,4096]]+[
                (4,4096),(8,4096),(16,4096),(24,4096)]:
            q=exchange(boxes*k,L/k,t,second)
            rows.append(dict(case=name,n=boxes*k,upper=boxes*L,step=L/k,
                         sampled=q,limit=p,error=abs(q-p)))
    save("chirplimit-grid",rows)
    rows=[]
    for k in [1,2,4,8,16,32,64,128,256,512]:
        dx=1/(sqrt(8)*k)
        val=exchange(64*k,dx,T)
        mat=direct(64*k,dx,T) if k<=8 else ""
        rows.append(dict(subdivision=k,step=dx,exchange=val,direct=mat,limit=analytic(T)))
    assert abs(rows[0]["exchange"]-1)<1.e-10
    save("chirplimit-lattice",rows)


def decision():
    s=1/4
    pmax=2*pi/T*2
    alt=(1-pmax)/2
    bias=.01
    threshold=(s+alt)/2
    slack=(alt-s)/2-bias
    n=ceil(log(100)/(2*slack**2))
    save("chirplimit-test",[dict(rank=2,max_density=1,purity_upper=pmax,null=s,
         alternative=alt,threshold=threshold,n=n,cut=int(n*threshold)+1,
         bias=bias,each=exp(-2*n*slack**2),previous=exp(-2*(n-1)*slack**2))])
    rows=[]
    for p in [analytic(T),pmax]:
        for eta in [1.,.995,.99,.95,.90,.8]:
            rows.append(dict(purity=p,efficiency=eta,coincidence=(1-p)*eta**4/2,
                         conditional=(1-p)/2,independent_misses=1-eta**4))
    save("chirplimit-loss",rows)


if __name__=="__main__":
    reference()
    resolution()
    decision()
    rows=[]
    for t in np.linspace(0,T,181):
        p=analytic(t)
        rows.append(dict(t=t,product=p,two=continuous(t,True),
              upper_one=min(1.,2*pi/t) if t else 1.,upper_two=min(1.,4*pi/t) if t else 1.))
    save("chirplimit-curve",rows)
