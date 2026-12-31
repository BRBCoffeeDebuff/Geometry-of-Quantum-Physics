"""42U. Testing a phase-only filter on linearly smeared time pairs."""
import numpy as np
from math import pi,exp,log,sqrt,ceil
from scipy.special import roots_legendre
from common import save

NORM=sqrt(2*pi)


def gate(t,c):
    e=np.exp(-t)
    h=t*e
    if c==0:
        return NORM*h,NORM*(1-t)*e
    d=c-1
    mem=(h/d+(np.exp(-c*t)-e)/(d*d)) if d else .5*t*h
    return NORM*(2*c*mem-h),NORM*(2*c*(h-c*mem)-(1-t)*e)


def endpoint(grid,c,a):
    z,w=grid
    x=np.tan(z)
    f,df=gate(x,c)
    K=np.sin(z[:,None]-z[None,:])
    np.fill_diagonal(K,1.)
    # Half of the ordered positive square and the opposite ray.
    if a:
        deficit=lambda r:2*(np.sin(a*r*.5)/a)**2
    else:
        deficit=lambda r:.5*r*r
    M=deficit(f[:,None]-f[None,:])/K**2
    np.fill_diagonal(M,.5*((1+x*x)*df)**2)
    logcost=(.5*(w@M@w)+w@(deficit(f)*(1+x*x)/x))/pi
    return logcost


def spectrum(c,n,a,lag=0):
    theta=2*pi*(np.arange(n)+.5)/n-pi
    x=np.tan(theta/2)-lag
    t=np.maximum(x,0.)
    h=gate(t,c)[0]
    z=np.expm1(1j*a*h)/a if a else h
    v=np.fft.fft(z)/n
    return pi*(np.abs(np.fft.fftfreq(n,d=1/n))@np.abs(v)**2)


def check():
    out=[]
    for n in (32,64,128,256,512):
        z,w=roots_legendre(n)
        grid=(pi*(z+1)/4,pi*w/4)
        for c in (0.,.25,.5,1.,2.,4.):
            for a in (0.,1.,3.,5.):
                d=endpoint(grid,c,a)
                f=spectrum(c,n*16,a)
                out.append(dict(nodes=n,fft_n=n*16,rate=c,jump=a,gate="filtered" if c else "bypass",
                       logcost=d,fft_logcost=f,score=exp(-d),fft_score=exp(-f),difference=exp(-d)-exp(-f)))
    assert max(abs(r["difference"]) for r in out if r["nodes"]==512)<1.e-5
    save("onefilter-data",out)
    ref=[r for r in out if r["nodes"]==512 and r["rate"]==0.]
    rows=[]
    for lag in (0.,.5,2.,8.):
        for n in (512,2048,8192,32768,131072):
            for b in ref:
                d=spectrum(0,n,b["jump"],lag)
                rows.append(dict(lag=lag,n=n,jump=b["jump"],bypass=b["score"],
                                      fft_score=exp(-d),error=exp(-d)-b["score"]))
    save("onefilter-delay",rows)
    cases=[]
    for r in out:
        if r["nodes"]!=512 or not r["rate"]:continue
        same=next(b["score"] for b in ref if b["jump"]==r["jump"])
        s0,s1=same*exp(-.5),r["score"]*exp(-.5)
        diff=s1-s0
        # Mean of n i.i.d. differences on [-2,2] for two independent preparations.
        margin=abs(diff)/2-.001
        trials=ceil(8*log(100)/margin**2) if margin>0 else "unresolved"
        cases.append(dict(rate=r["rate"],jump=r["jump"],bypass=s0,after=s1,contrast=diff,
                          matched_gaussian=exp(-1),threshold=diff/2,margin=margin,per_setting=trials))
    save("onefilter-score",cases)


def finite():
    rows=[]
    for r in (1.e-9,1.e-7,1.e-5):
        for B in (10.,100.,1000.,5000.,10000.,50000.):
            b=1/B
            # Tail fraction of the smearing norm. Keep the vacuum component intact.
            v=b*b/(1+b*b)+1/(1+B*B)
            f1,f2=b/(2*pi*r),B/(2*pi*r)
            power=6.62607015e-34*(f2*f2-f1*f1)/4
            rows.append(dict(time_s=r,ratio=B,low_Hz=f1,high_Hz=f2,excess_W=power,
                       omitted_variance=v,source_bias=exp(-.5)*sqrt(v)))
    save("onefilter-band",rows)


if __name__=="__main__":
    check()
    finite()
