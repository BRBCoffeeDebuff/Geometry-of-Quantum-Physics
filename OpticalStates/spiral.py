"""37Z. A pair of real causal outputs using a rotating fractional memory."""
from math import ceil, log, pi, sqrt, tanh, atanh
import cmath
import numpy as np
from scipy.integrate import quad_vec
from common import read, save

A=4*log(2)/pi
JUMPS=(1,-2,1)


def tent(t):
    return max(0.,1.-abs(t-1))


def reference(delay):
    # Fourier integral of the two tents. The lower degree terms cancel.
    B=0.
    for i,a in enumerate(JUMPS):
        for j,b in enumerate(JUMPS):
            x=abs(delay+j-i)
            if x:
                B+=a*b*x*x*log(x)/(2*pi)
    # Direct signed integral of f g'. Break at all corners.
    t=sorted(set([0.,1.,2.,delay,delay+1,delay+2]))
    sig=sum((tent(a)+tent(b))*(tent(b-delay)-tent(a-delay))/2 for a,b in zip(t,t[1:]))
    return B,sig


def output(t,eta,lo=0.,hi=np.inf,tau=1.):
    """Integrate the kernel over the portions of each constant drive in the age interval."""
    if t<=lo or t>=2+hi:
        return 0j
    p=.5+1j*eta
    def primitive(x):
        return x**p if x>0 else 0j
    if t>16 and t<hi and t-2>=lo:
        # Central second difference about t-1. Avoid subtracting large near-equal numbers.
        h=1/(t-1)
        term=1.
        total=0j
        for i in range(1,17):
            term*=h*(p-i+1)/i
            if i%2==0:
                total+=term
        val=2*(t-1)**p*total
    else:
        val=sum(a*primitive(min(hi,max(lo,t-j))) for j,a in enumerate(JUMPS))
    return val*cmath.exp(-1j*eta*log(tau))/(sqrt(pi)*p)


def compare(eta,delay=.5,lo=0.,hi=np.inf):
    def measure(t):
        x=output(t,eta,lo,hi)
        y=output(t-delay,eta,lo,hi)
        z=x.conjugate()*y
        return np.array([abs(x)**2,z.real,z.imag])
    points=sorted({j+d+cut for j in range(3) for d in (0.,delay)
                   for cut in (lo,hi) if np.isfinite(cut)})
    if np.isinf(hi):
        points+=[16.,16.+delay,np.inf]
    return sum(quad_vec(measure,a,b,epsrel=3e-12,epsabs=4e-13)[0]
               for a,b in zip(points,points[1:]) if b>a)


def stage(n,score):
    # Independent of the spiral. First-step action from the 37W gamma-filter sum.
    from math import comb
    m=comb(2*n-2,n-1)/4**(n-1)
    amount=(2*log(2) if n==1 else (1-m)/(n-1))/(pi*m)
    eta=atanh(score)/pi
    early=2/(pi*(1+4*eta*eta))
    return dict(stages=n,score=score,eta=eta,spiral=early/A,
                cascade=amount/A,ratio=early/amount,gain=1/score)


def main():
    results=[]
    eta_values=(0.,.25,.5,1.,.75,-.75,1.4)
    for e in eta_values:
        for d in (0.,.5):
            ref,sig=reference(d)
            a,b,y=compare(e,d)
            c=tanh(pi*e)
            assert max(abs(a-A),abs(b-ref),abs(y+c*sig))<1e-9
            results.append(dict(eta=e,delay=d,action=a,B=b,real_target=ref,
                                imag=y,imag_target=-c*sig,sigma=sig,
                                recovered=-y/c if c else "",score=c))
        for t in (.01,.75,1.5,2.5,20.,46.):
            assert abs(output(t,e,tau=3.)-output(t,e)*cmath.exp(-1j*e*log(3)))<1e-11
    save("spiral-data",results)
    match=[stage(int(r["stages"]),float(r["phase"])) for r in read("deadline-data")]
    save("spiral-match",match)
    sel=next(r for r in match if r["stages"]==1024)
    e=sel["eta"]
    grid=[]
    for scale in (.5,1.,3.):
        for n in (32,128,512,2048):
            # Direct midpoint quadrature of the age kernel on the first lobe.
            # Change variable age = t * exp(-u), so the unresolved endpoint is at infinity.
            step=56/n
            u=(np.arange(n)+.5)*step
            z=step*np.sum(np.exp(-(.5+1j*e)*u))/sqrt(pi)
            # A stretched drive has amplitude 1/scale and lasts scale.
            peak=scale**(.5+1j*e)*z/scale
            frac=scale*abs(peak)**2/(2*A)
            grid.append(dict(scale=scale,panels=n,first_fraction=frac,
                             phase=np.angle(peak),difference=frac-sel["spiral"]))
        # Independent quadrature with a tighter logarithmic mesh.
        ds=64/65536
        u=(np.arange(65536)+.5)*ds
        x=ds*np.sum(np.exp(-(.5+1j*e)*u))/sqrt(pi)
        y=ds/2*np.sum(np.exp(-(.5+1j*e)*(np.arange(131072)+.5)*ds/2))/sqrt(pi)
        fine=scale**(.5+1j*e)*(4*y-x)/(3*scale)
        assert abs(fine-output(1.,e)*scale**(-.5+1j*e))<1e-9
        grid.append(dict(scale=scale,panels="extrapolated",first_fraction=scale*abs(fine)**2/(2*A),
                         phase=np.angle(fine),difference=scale*abs(fine)**2/(2*A)-sel["spiral"]))
    save("spiral-grid",grid)
    cutoff=[]
    for l,h in ((0.,1.),(0.,4.),(0.,16.),(0.,64.),
                (.1,np.inf),(.01,np.inf),(.001,np.inf),(.0001,np.inf),(0.,np.inf)):
        a,b,y=compare(e,.5,l,h)
        ref,sig=reference(.5)
        cutoff.append(dict(youngest=l,oldest=h,action=a,action_error=a-A,
                           real_error=b-ref,calibrated_area=-y/sel["score"],
                           signed_error=-y/sel["score"]-sig))
    save("spiral-age",cutoff)
    a,b=sel["spiral"],sel["cascade"]
    delta=abs(a-b)/2-.005
    save("spiral-test",[dict(eta=e,score=sel["score"],spiral=a,cascade=b,
                             midpoint=(a+b)/2,bias=.005,risk=.01,
                             launches=ceil(log(100)/(2*delta*delta)) if delta>0 else "unresolved")])


if __name__=="__main__":
    main()
