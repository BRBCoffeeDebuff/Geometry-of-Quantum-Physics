"""39U. Vacuum versus a photon in the cubic mode with a fixed Gaussian meter."""
from math import pi,sqrt,log,exp
import numpy as np
from scipy.special import ndtri,roots_hermitenorm,ndtr
from scipy.stats import binom
from scipy.integrate import quad
from scipy.linalg import eigh
from common import save,read
from recognize_cert import certify,U,L

V=35/(2*pi)
w=sqrt(1+V)
q=(w-1)/(w+1)
b=96*pi*pi/1225
eta=b*V/(1+V)


def matrices(m):
    k=np.arange(m)
    p=(1-q)*q**k
    r=np.diag(p)
    s=np.diag(p*(1-b+b*(2*k+1)/w))
    a=np.diag(p[:-2]*q*b/w*np.sqrt((k[:-2]+1)*(k[:-2]+2)),2)
    return r,s+a+a.T


def tail(d,e):
    if d>=1:
        return 1.
    h=-ndtri(.5*d)
    return d+2*e*h*exp(-h*h/2)/sqrt(2*pi)


def spectral(m,d):
    r,s=matrices(m)
    lo,hi=0.,100.
    for _ in range(55):
        z=(lo+hi)/2
        val,vec=eigh(s-z*r,driver="evd")
        pick=vec[:,val>0]
        dark=np.trace(pick.T@r@pick)
        if dark>d:
            lo=z
        else:
            hi=z
    return z,dark,np.trace(pick.T@s@pick),vec,val


def run():
    grid=[]
    design=[]
    for j in [2,4,6]:
        d=10.**-j
        for m in [16,24,32,42,56]:
            c,dark,hit,vec,val=spectral(m,d)
            grid.append(dict(power=j,levels=m,slope=c,dark=dark,hit=hit))
            if m==42:
                for t,y in zip(val,vec.T):
                    if y[np.argmax(abs(y))]<0:
                        y=-y
                    design.append(dict(power=j,slope=round(c*L),take=int(t>0),
                               **{f"c{i}":round(U*x) for i,x in enumerate(y)}))
    save("recognize-grid",grid)
    save("recognize-basis",design)
    certify()
    out=[]
    for row in read("recognize-bounds"):
        j=int(row["power"])
        d=10.**-j
        n=int(log(d)/log(q))
        # Take all levels above n and enough of level n to exhaust the cap.
        diag=d*(1-b+(2*n+1)*b/w)+2*b/w*q**(n+1)/(1-q)
        h=-ndtri(d/2)
        pos=tail(d,eta)
        # Conditional position tails integrated over the latent quadrature.
        def fn(z):
            u=sqrt(V)*z
            return (1-b+b*z*z)*exp(-z*z/2)/sqrt(2*pi)*(ndtr(-w*h-u)+ndtr(-w*h+u))
        check=2*quad(fn,0,15,epsabs=1.e-16,epsrel=1.e-12)[0]
        assert abs(check-pos)<1.e-13
        assert diag<pos<float(row["lower"])<float(row["upper"])<tail(d,b)
        out.append(dict(dark=d,threshold=h,diagonal=diag,position=pos,
                    quantum_lower=float(row["lower"]),quantum_upper=float(row["upper"]),
                    sharp=tail(d,b),direct=check,loss20=.8*pos+.2*d,orthogonal=tail(d,0)))
    save("recognize-data",out)
    print(out)


def integration():
    # Integrate the overlap of two wave functions on the physical pointer line.
    # Use the product's Gaussian envelope for the inner integral.
    m=14
    a0,a1=matrices(m)
    out=[]
    for k in [12,24,48,96,192]:
        z,t=roots_hermitenorm(k)
        t/=sqrt(2*pi)
        y=sqrt(V)*z[:,None]*w/(w+1)+sqrt(2*w/(w+1))*z[None,:]
        c=np.zeros((k,m))
        r=np.ones_like(y)
        s=np.zeros_like(y)
        for i in range(m):
            c[:,i]=r@t
            s,r=r,(y*r/sqrt(w)-sqrt(i)*s)/sqrt(i+1)
        c*=np.exp(-V*z[:,None]**2/(4*(w+1)))*sqrt(2*sqrt(w)/(w+1))
        g=c.T@(t[:,None]*c)
        h=c.T@((t*(1-b+b*z*z))[:,None]*c)
        out.append(dict(nodes=k,levels=m,vacuum=max(abs(g-a0).ravel()),
                        photon=max(abs(h-a1).ravel()),coherence=h[0,2]))
    assert max(out[-1]["vacuum"],out[-1]["photon"])<1.e-10
    save("recognize-check",out)
    print(out[-1])


def rare():
    out=[]
    for j in [2,4,6,10,20,40,80,120,180,250]:
        d=10.**-j
        l=log(1/d)
        n=int((l+log(1-q))/-log(q))
        k=max(1,int(sqrt(n)))
        levels=n-2*np.arange(k)
        assert min(levels)>=0
        x=np.mean(2*levels+1)+2*np.sum(np.sqrt(levels[:-1]*(levels[:-1]-1)))/k
        upper=min(tail(d,b)/d,1-b+b/w*(4*(np.ceil(l/-log(q))+q/(1-q))+2))
        # Randomized preparation, inactive setting has 1/(2*l) times the budget.
        # Active probability 1/l, unconditional added energy exactly 10.5.
        ratio=1-1/(2*l)*(1-1/l)
        e=V/(V+1/(ratio*l))
        rare=tail(l*d,b*e)/l
        # Same distribution over preparation settings for every cutoff.
        level=int(sqrt(l))
        freq=2.**-level
        fixed=freq*tail(d/freq,b*V/(V+2/level))
        out.append(dict(power=j,position=tail(d,eta)/(l*d),sharp=tail(d,b)/(l*d),
                        randomized=rare/(l*d),fixed_flags=fixed/(l*d),setting_ratio=ratio*l,levels=k,
                        block=(1-b+b*x/w)/l,bound=upper/l,
                        limit=4*b/(w*log(1/q)),position_limit=2*eta,sharp_limit=2*b))
    save("recognize-rare",out)


def experiment():
    d=.0001
    bias=.00001
    prob=tail(d,eta)
    alt=tail(d,b)
    n=2000000
    cut=int(n*(prob+alt)/2)
    a=binom.sf(cut,n,prob+bias)
    c=binom.cdf(cut,n,alt-bias)
    save("recognize-test",[dict(shots=n,cap=d,systematic=bias,last_low=cut,
                        high_under_position=a,low_under_ideal=c,threshold=-ndtri(d/2))])
    print(n,cut,a,c)


if __name__=="__main__":
    run()
    integration()
    rare()
    experiment()
