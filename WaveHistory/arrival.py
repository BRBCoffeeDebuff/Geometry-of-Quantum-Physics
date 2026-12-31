"""Free-arrival experiment. Direct envelopes, independent FFT and time sampling."""
import numpy as np
from numpy import pi
from scipy.special import ndtr
from math import log,ceil,sqrt
from join import save

CASES={"base":(1.,2.,1.,.5,0.),"no_chirp":(1.,2.,0.,.5,0.),
       "no_first":(0.,2.,1.,.5,0.),"no_second":(1.,0.,1.,.5,0.),
       "swap":(-1.,2.,1.,.5,0.),"holdout":(1.3,1.4,.8,.65,0.),
       "wrong_phase":(1.,2.,1.,.5,pi/2)}
TOL=1e-9
JITTER=.2
GATE=6.


def envelope(x,h,c,u):
    return (2*pi)**(-.25)/sqrt(2)*np.exp(-x*x/4+1j*(h*c*x*x/2+u*x))


def pair(x,h,case):
    a,b,c,u,phi=case
    return np.array([envelope(x,h,c,u),envelope(x,h,c,-u)])


def branches(x,h,case):
    a,b,c,u,phi=case
    rows=[]
    for s in (1,-1):
        t=x-s*b/2
        rows.append((envelope(t-a/2,h,c,u)+s*np.exp(1j*phi)*envelope(t+a/2,h,c,-u))/sqrt(2))
    return np.array(rows)


def spectral(x,h,case):
    a,b,c,u,phi=case
    # Library FFT uses the opposite forward sign to the analytic time operator.
    w=2*pi*np.fft.fftfreq(len(x),x[1]-x[0])
    f=np.fft.fft(pair(x,h,case),axis=1)
    def shift(fields,d):
        return np.exp(-.5j*np.outer([d,-d],w))*fields
    mixer=np.array([[1.,np.exp(1j*phi)],[1.,-np.exp(1j*phi)]])/sqrt(2)
    return np.fft.ifft(shift(mixer@shift(f,a),b),axis=1)


def model(h,case):
    a,b,c,u,phi=case
    return b/2*np.exp(-a*a/8-.5*(2*u-h*c*a)**2)*np.cos(phi)


def normal_pdf(t):
    return np.exp(-.5*t*t)/sqrt(2*pi)


def clipped(x):
    # Conditional expectation of a saturated measurement with additive normal jitter.
    lo=(-GATE-x)/JITTER
    hi=(GATE-x)/JITTER
    return (x*(ndtr(hi)-ndtr(lo))+JITTER*(normal_pdf(lo)-normal_pdf(hi))
            +GATE*(ndtr(-hi)-ndtr(lo)))


def moments(x,h,case):
    dx=x[1]-x[0]
    first=branches(x,h,case)
    second=spectral(x,h,case)
    intensity=abs(first)**2
    d=intensity.sum(0)
    r=(abs(second)**2).sum(0)
    return dict(norm=dx*d.sum(),positive=dx*intensity[0].sum(),
                direct=dx*(x@d),fft=dx*(x@r),analytic=model(h,case),
                clipped=dx*(clipped(x)@d),field_l2=sqrt(dx*(abs(first-second)**2).sum()))


def grid(L,per):
    return np.arange(-L*per,L*per,dtype=float)/per


def inputs(x,case):
    values=[]
    for h in (1,-1):
        v=pair(x,h,case)
        Y=np.fft.fft(v,axis=1)*(x[1]-x[0])/sqrt(2*pi)
        values.append((abs(v[0])**2,abs(v[1])**2,v[0].conj()*v[1],
                       abs(Y[0])**2,abs(Y[1])**2,Y[0].conj()*Y[1]))
    diffs=[np.abs(v-w) for v,w in zip(*values)]
    return dict(local=max(max(r) for r in diffs[:3]),
                fixed_spectra=max(max(r) for r in diffs[3:5]),
                carrier=diffs[5][0],cross_spectrum=max(diffs[5]))


def checks():
    rows=[]
    tests=[]
    x=grid(16,64)
    for name,case in CASES.items():
        diffs=inputs(x,case)
        assert max(diffs[k] for k in ("local","fixed_spectra","carrier"))<TOL
        tests.append(dict(case=name,**diffs))
        for h in (1,-1):
            row=moments(x,h,case)
            assert max(abs(row[t]-row["analytic"]) for t in ("direct","fft"))<TOL
            assert max(abs(row["norm"]-1),row["field_l2"])<TOL
            rows.append(dict(case=name,h=h,**row))
    save("arrival-cases",rows)
    save("arrival-input",tests)
    resources=[]
    for L,per in [(4,64),(6,64),(8,64),(10,64),(16,64),
                  (16,1),(16,2),(16,4),(16,8),(16,16),(16,32)]:
        for name in ("base","holdout"):
            for h in (1,-1):
                resources.append(dict(case=name,half_window=L,per_sigma=per,h=h,
                                      **moments(grid(L,per),h,CASES[name])))
    save("arrival-refine",resources)
    x=grid(7,64)
    data=[]
    for h in (1,-1):
        case=CASES["base"]
        E=pair(x,h,case)
        F=branches(x,h,case)
        shifted=branches(x,h,(1.,0.,1.,.5,0.))
        for t,v,w,a,b,c in zip(x,abs(E[0])**2+abs(E[1])**2,
                              2*np.real(E[0].conj()*E[1]),abs(shifted[0])**2,
                              abs(F[0])**2,abs(F[1])**2):
            data.append(dict(h=h,x=t,input_total=v,input_x=w,after_first_plus=a,
                        plus=b,minus=c,total=b+c))
    save("arrival-profiles",data)
    print(rows[:2],tests[0])


def sample(rng,h,n):
    # Independent joint time and channel rejection sampler. No propagated mean as input.
    a,b,c,u,phi=CASES["base"]
    times,ports=[],[]
    count=0
    while count<n:
        size=2*(n-count)+256
        s=rng.choice([-1,1],size)
        t=rng.normal(size=size)+rng.choice([-1,1],size)*a/2
        f=envelope(t-a/2,h,c,u)
        g=np.exp(1j*phi)*envelope(t+a/2,h,c,-u)
        accept=abs(f+s*g)**2/(2*(abs(f)**2+abs(g)**2))
        assert min(accept)>=0 and max(accept)<1+TOL
        mask=rng.random(size)<accept
        times.append((t+s*b/2)[mask])
        ports.append(s[mask])
        count+=mask.sum()
    return np.concatenate(times)[:n]+rng.normal(scale=JITTER,size=n),np.concatenate(ports)[:n]


def experiment():
    seed=270300
    n=20000
    bias=.01
    radius=bias+2*GATE*sqrt(log(400)/(2*n))
    case=CASES["base"]
    contrast=abs(model(1,case)-model(-1,case))
    safe=ceil((2*GATE)**2*log(400)/(2*(contrast/4-bias)**2))
    rng=np.random.default_rng(seed)
    records,bins=[],[]
    for h in (1,-1):
        t,s=sample(rng,h,n)
        y=np.clip(t,-GATE,GATE)
        avg=y.mean()
        records.append(dict(seed=seed,h=h,n=n,positive=sum(s>0),negative=sum(s<0),
             low_clip=sum(t<=-GATE),high_clip=sum(t>=GATE),mean=avg,sd=np.std(y,ddof=1),
             lo=avg-radius,hi=avg+radius,radius=radius,sufficient_n=safe))
        tags=np.searchsorted(np.linspace(-GATE,GATE,97),t)
        for j in range(98):
            mask=tags==j
            bins.append(dict(h=h,bin=j,lower=-np.inf if j==0 else -GATE+(j-1)/8,
                       upper=np.inf if j==97 else -GATE+j/8,positive=sum(s[mask]>0),
                       negative=sum(s[mask]<0),clipped_sum=y[mask].sum(),
                       clipped_square_sum=y[mask]@y[mask]))
        assert sum(r["positive"]+r["negative"] for r in bins if r["h"]==h)==n
    save("arrival-counts",bins)
    save("arrival-test",records)
    print(records)


if __name__=="__main__":
    checks()
    experiment()
