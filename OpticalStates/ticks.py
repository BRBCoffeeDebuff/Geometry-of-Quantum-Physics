"""38J. Causal filters for an orthogonal train on a positive-frequency field."""
from math import pi, exp, atan, sqrt, log, ceil
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import quad
from scipy.fft import fft, ifft, fftfreq
from common import save


def density(v,a=1.):
    # Uniform [0,1] plus a one-sided random shift in frequency.
    left=np.maximum(0.,v-1.)
    return (a/(a+left))**4*(-np.expm1(-4*np.log1p((v-left)/(a+left))))


def energy(a):
    return .5+a/3


def comparator(v,k):
    w=2*pi*v
    return 4*pi*k*k*w/(k*k+w*w)**2


def integrate(p,d):
    # Independent scalar integrals over two subintervals, with oscillatory tail.
    if d==0:
        return sum(quad(p,l,u,epsabs=2e-13,epsrel=2e-13)[0] for l,u in [(0,1),(1,np.inf)])
    def part(weight):
        return sum(quad(p,l,u,weight=weight,wvar=2*pi*d,epsabs=4e-13,
                        epsrel=4e-13,limlst=300)[0] for l,u in [(0,1),(1,np.inf)])
    return complex(part('cos'),part('sin'))


def fold(a,n):
    z=(np.arange(257)+.5)/257
    mass=np.zeros_like(z)
    for k in range(0,n,128):
        mass+=np.sum(density(z[:,None]+np.arange(k,min(n,k+128)),a),axis=1)
    return np.max(abs(mass-1)),np.max(abs(mass-1+(a/(a+n-1+z))**4))


def spectra():
    rows=[]
    for a in [1.,.1,2.]:
        k=4*energy(a)
        for design,p in [('past',lambda z:density(z,a)),('exponential',lambda z:comparator(z,k))]:
            total=integrate(p,0)
            mean=integrate(lambda z:z*p(z),0)
            assert abs(mean-energy(a))<1e-10 and abs(total-1)<1e-10
            for d in [1.,2.,3.,10.,.5,1.05]:
                z=integrate(p,d)
                if design=='past' and d==int(d):
                    assert abs(z)<1e-10
                if design=='exponential':
                    assert abs(z.imag-pi*k*d*exp(-k*d)/2)<1e-10
                rows.append(dict(a=a,design=design,d=d,weight=total,mean_cycles=mean,
                          overlap=z.real,skew=z.imag,drop=-np.expm1(-z.imag**2)/sqrt(2)))
    save('ticks-data',rows)
    rows=[]
    for a in [1.,.1,2.]:
        for n in [4,32,256,1024]:
            err,rem=fold(a,n)
            assert rem<1e-12
            rows.append(dict(a=a,cells=n,max_alias_error=err,telescoping_error=rem))
    save('ticks-fold',rows)


def outer(band,period,a=1.,zero=False):
    n=2*band*period
    dt=.5/band
    f=fftfreq(n,dt)
    v=abs(f)
    # The time trace is real. Use an analytic reference factor to remove
    # the large-frequency log trend before the periodic Hilbert transform.
    amp=np.full_like(v,1/sqrt(pi*a))
    amp[1:]=np.sqrt(density(v[1:],a)/(4*pi*v[1:]))
    if zero:
        F=amp.astype(complex)
    else:
        ref=(a*a/sqrt(pi))/(1-1j*f)**3
        logratio=np.log(amp/abs(ref))
        phase=ifft(-1j*np.sign(fftfreq(n))*fft(logratio)).real
        F=ref*np.exp(logratio+1j*phase)
    F[n//2]=0.
    t=fftfreq(n,1/period)
    signal=ifft(F).real/dt
    return t,signal,f,F


def measure(f,W,ref):
    # Return normalized lag-one moment of candidate and its cross-moment
    # against the fixed reference input, using positive frequencies.
    h=f[1]
    sl=slice(1,len(f)//2)
    u=f[sl]
    weight=4*pi*h*u
    p=weight*abs(W[sl])**2
    z=np.exp(2j*pi*u)
    norm=p.sum()
    unit=W[sl]/sqrt(norm)
    cross=weight*ref[sl]*np.conj(unit)
    autoc=(p@z)/norm
    label_error=sqrt(weight@(abs(unit-ref[sl])**2))
    return dict(norm=norm,mean=(p@u)/norm,real=autoc.real,skew=autoc.imag,
                probe_skew=(cross@z).imag,label_error=label_error)


def taper(t,L):
    return (t<=0)*np.sin((pi/2)*np.clip(4*(1+t/L),0.,1.))**2


def waveform():
    rows=[]
    cuts=[]
    for band,period in [(32,128),(64,128),(128,128),(256,128),(128,32),
                        (128,64),(128,256),(128,512),(256,1024),(512,1024)]:
        for zero in [False,True]:
            t,w,f,F=outer(band,period,zero=zero)
            dt=.5/band
            stats=measure(f,F,F)
            future=(w[t>0]@w[t>0])/(w@w)
            rows.append(dict(phase="zero" if zero else "past",band=band,period=period,
                          future=future,**stats))
            if zero:
                assert .44<future<.5
                continue
            if band>=128 and period>=128:
                for L in [.5,1.,2.,4.,8.,16.,32.]:
                    for mode in ['smooth','hard']:
                        C=w*(taper(t,L) if mode=='smooth' else ((t<=0)&(t>=-L)))
                        res=measure(f,fft(C)*dt,F)
                        cuts.append(dict(band=band,period=period,L=L,cut=mode,**res))
            if band==512:
                assert future<1e-7 and abs(stats['mean']-energy(1.))<1e-5
                saved=t.copy(),w.copy()
    save('ticks-grid',rows)
    save('ticks-cut',cuts)
    t,w=saved
    x,y,_,_=outer(512,128,zero=True)
    take=(x>=-4)&(x<=1)
    ix=np.flatnonzero(take)
    ix=ix[np.argsort(x[ix])][::4]
    ids=np.rint(x[ix]*1024).astype(int)
    k=4*energy(1.)
    # Fourier amplitude squared of the exponential filter with unit form norm.
    vals=np.where(x[ix]<=0,-x[ix]*sqrt(2*pi)*k*np.exp(k*x[ix]),0.)
    save('ticks-wave',[dict(t=xx,causal=p,zero=z,exponential=g)
                for xx,p,z,g in zip(x[ix],w[ids],y[ix],vals)])


def raw_check():
    rows=[]
    for b,n in [(32,128),(64,128),(128,128),(256,128),(256,512),(512,1024),(1024,16),(2048,16),(4096,16)]:
        if b<=512:
            t,w,_,_=outer(b,n)
        else:
            t,w=fftfreq(2*b*n,1/n),None
        k=4*energy(1.)
        e=np.zeros_like(t)
        neg=t<=0
        e[neg]=-t[neg]*sqrt(2*pi)*k*np.exp(k*t[neg])
        for name,g in [('past',w),('exponential',e)]:
            if g is None:
                continue
            dt=1/(2*b)
            # Drive equals minus the time derivative. Test via shifted time weights.
            shift=np.roll(g,2*b)
            slope=(np.roll(g,2)-8*np.roll(g,1)+8*np.roll(g,-1)-np.roll(g,-2))/(12*dt)
            score=-dt*(shift@slope)
            expected=0. if name=='past' else pi*k*exp(-k)/2
            rows.append(dict(band=b,period=n,design=name,skew=score,
                             exact=expected,error=abs(score-expected),
                             mean_cycles=dt*(slope@slope)/(2*pi)))
    assert max(rows[-1]['error'],rows[-5]['error'])<1e-8
    save('ticks-drive',rows)


def primary():
    k=4*energy(1.)
    skew=pi*k*exp(-k)/2
    diff=-np.expm1(-skew**2)/sqrt(2)
    err=.002
    assert diff>2*err
    n=ceil(log(100)/(diff/2-err)**2)
    save('ticks-test',[dict(k=k,first_mean=0.,next_mean=2*skew,vacuum=1/sqrt(2),
        blank=exp(-skew*skew)/sqrt(2),drop=diff,midpoint=diff/2,bias=err,
        launches_each=n,risk=exp(-n*(diff/2-err)**2))])


if __name__=='__main__':
    spectra()
    waveform()
    raw_check()
    primary()
