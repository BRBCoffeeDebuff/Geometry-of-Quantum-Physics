"""40V. Inclusive spectrum and a conservative two-counter bound."""
from fractions import Fraction as F
from math import exp,ceil,log,pi,sqrt
import numpy as np
from scipy.signal import fftconvolve
from common import save
from octaves import mask,partitions,quadrature
from visible_modes import compare

THETA=pi/12


def bound(t,a=F(3,10),loss=F(90431,100000),eff=F(4,5)):
    # -log(1-a) >= sum a^k/k. Subtracting this gives an upper bound.
    past=sum(a**k/k for k in range(1,29))
    leading=(4/a)*(a-a*a/2-(1-a)*past)
    invisible=F(5,2)*t-t*t
    hard=max(F(0),loss-invisible/a-leading)
    return dict(cut=float(t),a=float(a),soft=float(invisible),top=float(leading),
                hard=float(hard),lower=float(hard*eff**2/2))


def design():
    rows=[bound(F(20,999)),bound(F(20,999),loss=F(95551,100000))]
    for t in [1,2,5,10,20,50,100,150,200]:
        rows.append(bound(F(t,1000)))
    rows[0]["band"]="reference"
    rows[1]["band"]="held conservative"
    for row in rows[2:]:
        row["band"]="scan"
    save("visible-bound",rows)
    det=[]
    for k in [0,1,2,3,4,8]:
        for eta in [1.,.8,.6,.2]:
            blank=(1-eta)**k
            single=2*((1-eta/2)**k-blank)
            det.append(dict(hard=k,efficiency=eta,blank=blank,single=single,
                            both=1-single-blank))
    save("visible-clicks",det)
    p=int(1.e6*rows[0]["lower"])/1.e6
    bias=.005
    h=p/2
    slack=h-bias
    n=ceil(log(100)/(2*slack**2))
    save("visible-test",[dict(target=p,threshold=h,bias=bias,n=n,cut=int(n*h)+1,
         each=exp(-2*n*slack**2),previous=exp(-2*(n-1)*slack**2))])


def phase(r,E,K,case="ladder"):
    if case=="identity":
        return np.ones_like(r,dtype=complex)
    if case=="delay":
        return np.full_like(r,np.exp(1.2j*E),dtype=complex)
    if case=="step":
        return np.where(r<.5,-1.,1.).astype(complex)
    if case=="winding":
        return np.exp(40j*pi*r)
    return mask(E*r,E*(1-r),THETA,K)


def finite():
    rows=[]
    counts=[]
    for name in ["ladder","step","identity","delay","winding"]:
        for N in [5,9,14,18]:
            H=phase((np.arange(N)+.5)/N,1.,50,name)
            row,events=compare(H)
            rows.append(dict(case=name,**row))
            if name=="ladder" and N==14:
                for p,w in events:
                    counts.append(dict(modes="+".join(map(str,p)),number=len(p),prob=w))
    save("visible-finite",rows)
    save("visible-events",counts)


def spectrum(E,N,K,case="ladder"):
    h=phase((np.arange(N)+.5)/N,E,K,case)
    autocorr=fftconvolve(h,np.conj(h[::-1]),mode="full")[N:].real
    z=np.arange(1,N)/N
    G=2*(1-z)-2*autocorr/N
    wrong=2*(1-z)+2*autocorr/N
    one=abs(np.mean(h))**2
    assert abs(one+G.sum()/N-1)<1.e-10
    return one,z,G,wrong


def integral(z,v,t):
    # Integral from 0 to t of a linear interpolant with zero end values.
    x=np.r_[0.,z,1.]
    y=np.r_[0.,v,0.]
    i=np.searchsorted(x,t)
    return np.trapezoid(np.r_[y[:i],np.interp(t,x,y)],np.r_[x[:i],t])


def soft_direct(E,t,n=10,J=22,K=52):
    # Directly sample two shares, independent of the lattice autocorrelation.
    r,w=partitions(n,J)
    v,b=quadrature(n)
    z=(t*v)[:,None]
    a=r[None,:]*(1-z)
    g=abs(phase(a+z,E,K)-phase(a,E,K))**2
    return float(t*(b*(1-z[:,0]))@(g@w))


def results():
    rows=[]
    scan=[]
    spectral=[]
    for name,E in [("ladder",1.),("ladder",sqrt(2)),("step",1.),("winding",1.),
                   ("identity",1.),("delay",1.)]:
        t=.02/E
        if name=="ladder":
            direct=soft_direct(E,t,14,25,60)
        elif name=="step":
            direct=2*t*t
        elif name=="winding":
            z,w=quadrature(80)
            direct=t*(w@((1-t*z)*(2-2*np.cos(40*pi*t*z))))
        else:
            direct=0.
        configs=[(1024,48),(4096,48),(16384,48),(65536,48),(131072,48)]
        if name=="ladder":
            configs.extend([(65536,k) for k in [3,8,16,24]])
        for N,K in configs:
            one,z,g,bad=spectrum(E,N,K,name)
            soft=integral(z,g,t)
            rows.append(dict(case=name,E=E,N=N,K=K,one=one,soft=soft,reference=direct,
                       soft_error=abs(soft-direct),mean=one+(g/z).sum()/N,
                       balance=one+g.sum()/N,wrong=one+bad.sum()/N))
            if N!=131072:
                continue
            assert abs(soft-direct)<1.e-5
            if name=="ladder":
                for j in range(0,N-1,128):
                    spectral.append(dict(E=E,z=z[j],energy=g[j],density=g[j]/z[j]))
                # Diagnostic model-specific estimate at the band center only.
                for t in np.linspace(.002,.22,110):
                    a=.30
                    top=np.maximum(z-(1-a),0)*g/(a*z)
                    s=integral(z,g,t)
                    scan.append(dict(E=E,cut=t,soft=s,envelope=2.5*t-t*t,
                        estimate=max(0.,1-one-s/a-top.sum()/N),
                        worst=bound(F(str(t)))["hard"]))
    save("visible-grid",rows)
    save("visible-curve",scan)
    save("visible-spectrum",spectral)


if __name__=="__main__":
    design()
    finite()
    results()
