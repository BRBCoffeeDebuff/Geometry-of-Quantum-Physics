"""44G. Closed interferometer and positive alternatives with the same wave distances."""
from math import pi,asin,sqrt
import numpy as np
from scipy.linalg import expm
from scipy.stats import binom
from common import save


def amplitudes(n,p):
    j = np.arange(n)
    s = np.sqrt((j+1)*(n-j))
    g = np.diag(s,-1)-np.diag(s,1)
    return expm(asin(sqrt(p))*g)


def echo(n,p,phi):
    u = amplitudes(n,p)
    # Forward transfer, phase delay, then actual inverse transfer.
    v = u[:,0]*np.exp(1j*phi*np.arange(n+1))
    return abs((u.T@v)[0])**2


def law(name,p):
    if name=="whole":
        return np.array([0.,2.]),np.array([1-p,p])
    if name=="cusp":
        a = p*(1-p)/.64
        if .2 <= p <= .8:
            return np.arange(3),np.array([a,1-2*a,a])
        r = .5*(1+np.sign(p-.5)*sqrt(max(0,1-4*a)))
    else:
        r = p
    x = np.arange(3)+(.5*p if name=="shift" else 0.)
    return x,np.array([(1-r)**2,2*r*(1-r),r*r])


def predict(name,p,phi):
    x,w = law(name,p)
    return abs(w@np.exp(1j*x*phi))**2


def main():
    wave,matched,speed,phase,curve = [],[],[],[],[]
    for n in (1,2,3,5,8):
        for p in [0.,.05,.2,.5,.7,.8,.91,1.]:
            for phi in [0.,.4,pi/2,pi,4.2,2*pi]:
                t = 4*p*(1-p)*np.sin(phi/2)**2
                out = echo(n,p,phi)
                w = binom.pmf(np.arange(n+1),n,p)
                est = abs(w@np.exp(1j*phi*np.arange(n+1)))**2
                wave.append(dict(n=n,p=p,phi=phi,t=t,back=out,hist=est,
                                 reference=(1-t)**n,error=max(abs(out-est),abs(out-(1-t)**n))))
    assert max(r["error"] for r in wave)<1e-8
    save("equalreturn-data",wave)
    for name in ("regular","whole","shift","cusp"):
        for t in [0.,.1,.36,.64,.84,.99,1.]:
            lo = .5*(1-sqrt(1-t))
            for p in [lo,.5,(lo+.5)/2,1-lo]:
                phi = 2*asin(sqrt(min(1.,t/(4*p*(1-p))))) if t else 0.
                out = predict(name,p,phi)
                ref = predict(name,.5,2*asin(sqrt(t)))
                matched.append(dict(law=name,t=t,p=p,phi=phi,back=out,balanced=ref,error=abs(out-ref)))
        for p in np.linspace(0,1,501):
            x,w = law(name,p)
            curve.append(dict(law=name,p=p,mean=x@w,back=predict(name,p,pi),minimum=x[0]))
        if name!="shift":
            for j in range(5,19):
                # One-sided approach to the first possible cusp. Avoid endpoints.
                p = .2-np.arange(2**j+1)*(.1/2**j)
                f = np.sqrt(np.stack([law(name,z)[1] for z in p]))
                df = np.diff(f,axis=0)
                h = p[0]-p[1]
                speed.append(dict(law=name,n=2**j,h=h,slope=np.linalg.norm(df[0])/h,
                                  normalized=np.linalg.norm(df[0])/sqrt(h),
                                  cost=(df**2).sum()/h))
    assert max(r["error"] for r in matched if r["law"]!="whole")<1e-8
    assert max(r["error"] for r in matched if r["law"]=="whole")>.9
    save("equalreturn-matched",matched)
    save("equalreturn-speed",speed)
    save("equalreturn-curve",curve)
    for n in (1,2,3,5,8):
        for k in (2,3,4,5,8,9,16,17,32):
            p = .5
            raw = np.array([echo(n,p,2*pi*j/k) for j in range(k)])
            # Fourier coefficient of the largest separation at the balanced splitter.
            coef = np.fft.fft(raw)[n%k].real/k
            ref = 4.**(-n)
            phase.append(dict(n=n,k=k,high=coef,expected=ref,error=abs(coef-ref)))
            if k>2*n: assert abs(coef-ref)<1e-8
    save("equalreturn-phase",phase)
    test = []
    for n in range(1,10000):
        k = int(binom.ppf(.01,n,.1296-.02))-1
        size = binom.cdf(k,n,.1096)
        miss = binom.sf(k,n,.02)
        if size<=.01 and miss<=.01:
            test.append(dict(n=n,k=k,size=size,miss=miss))
            break
    assert test
    save("equalreturn-test",test)
    print(max(r["error"] for r in wave),test)


if __name__=="__main__":
    main()
