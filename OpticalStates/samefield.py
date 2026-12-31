"""42X. Commutator pulse, finite bands and actual energy of the mean signal."""
from math import pi,sqrt,log,exp,sin,ceil
import numpy as np
from scipy.special import gamma,roots_legendre
from scipy.integrate import quad
from common import save

L=log(2.)
Q=2*pi/L
A=4*L/pi


def response(d,a):
    # Mellin transform of (1-cos(w))^2 sin(wd) with the real part taken last.
    s=-2+1j*Q
    z=1.5*d**(-s)-sum((d+i)**(-s) for i in (-1,1))+.25*sum((d+i)**(-s) for i in (-2,2))
    return 2*a/L*(gamma(s)*np.sin(pi*s/2)*z).real


def real_time(d,a,n):
    # Damped Fourier transform of each complex power evaluated off the diagonal.
    x,w=roots_legendre(n)
    t=np.r_[(x-1)/2,(x+1)/2]
    v=np.tile(w/2,2)*(1-abs(t))
    y=d+t[:,None]-t[None,:]
    p=2+1j*Q
    K=(gamma(p)*np.sin(pi*p/2)*y**(-p)).real
    return 2*a/(pi*A)*(v@K@v)


def frequency():
    cut=(4.,8.,16.,32.,64.,128.,256.,512.,1024.,2048.,4096.)
    # Integrate in lambda on subintervals at most pi/2, avoiding zero.
    sections=np.unique(np.r_[0.,2.**np.arange(-35,2),np.arange(2,4096.,pi/2),cut])
    nodes,w=roots_legendre(24)
    l,r=sections[:-1,None],sections[1:,None]
    x=((l+r+(r-l)*nodes)*.5).ravel()
    wt=((r-l)*w*.5).ravel()
    base=wt*(2*np.sin(.5*x)**2)**2/(L*x**3)
    rows=[]
    for d in (2.2,2.5,3.,4.,5.,6.,8.,12.):
        for a in (0.,.8):
            target=response(d,a)
            check=real_time(d,a,72)
            assert abs(target-check)<1.e-10
            mass=base*(1+a*np.cos(Q*np.log(x)))
            vals=np.cumsum(mass)
            mu=np.cumsum(2*np.sin(d*x)*mass)
            for B in cut:
                k=np.searchsorted(x,B)-1
                obs=exp(-.5*vals[k])*sin(mu[k])
                rows.append(dict(delay=d,ripple=a,cutoff=B,variance=vals[k],shift=mu[k],kernel=check,
                    mellin=target,difference=mu[k]-target,score=obs,limit_score=exp(-.5)*sin(target)))
            assert abs(mu[-1]-target)<1.e-6 and abs(vals[-1]-1)<1.e-6
    save("samefield-data",rows)


def controls():
    rows=[]
    for d in (2.2,2.5,3.,4.,5.,6.,8.,12.):
        for drive in (1.,0.,-1.):
            v=drive*response(d,.8)
            gap=exp(-.5)*sin(v)
            margin=abs(gap)/2-.005
            n=ceil(2*log(100)/margin**2) if margin>0 else "unresolved"
            rows.append(dict(delay=d,drive=drive,shift=v,score=gap,flat=0.,threshold=gap/2,margin=margin,
                             trials=n,auxiliary_amplitude=.8/np.cosh(pi**2/L)))
    save("samefield-score",rows)
    rows=[]
    for width in (.25,.56,1.,sqrt(2.),1.75,2.):
        for anchor in (1.,1.17,sqrt(2.)):
            for J in (4,8,12,24,40):
                x=width*anchor*2.**np.arange(-J,J+1)
                variance=np.sum((2*np.sin(.5*x)**2/x)**2)
                rows.append(dict(width=width,anchor=anchor,orbit_half=J,variance=variance,error=variance-1))
                if J==40: assert abs(variance-1)<1.e-12
    save("samefield-tent",rows)


def energy():
    rows=[]
    for name in ("flat","periodic","gap","wrong_gain"):
        def weight(t):
            if name=="periodic":return 1+.8*np.cos(2*pi*t)
            if name=="gap":return np.asarray(t<.5,dtype=float)
            return 2. if name=="wrong_gain" else 1.
        H=quad(lambda t:weight(t),0,1,points=[.5])[0]
        expected=quad(lambda t:weight(t)**2,0,1,points=[.5])[0]
        for N in (16,64,256,1024,4096):
            # Real pulse on a ring, harmonics N...2N-1, frequency spacing 1/N.
            # v(t)=sum vhat(k/N) exp(i*k*t/N)/(2*pi*N).
            k=np.arange(N,2*N)
            w=k/N
            g=np.sqrt(pi/(4*w**3*L))
            v=-2j*w*weight(np.log(w)/L)*g
            coeff=np.zeros(8*N,complex)
            coeff[k]=v/(2*pi*N)
            coeff[-k]=np.conj(coeff[k])
            wave=(np.fft.ifft(coeff)*len(coeff)).real
            e=2*pi*N*np.mean(wave**2)
            rows.append(dict(profile=name,N=N,generator_energy=H,integral=expected,ring_power_integral=e,
                         error=e-expected,ring_excitation=4*np.sum(g**2*w**2*weight(np.log(w)/L))/(pi*N)))
            if N==4096:assert abs(e-expected)<.001
    save("samefield-energy",rows)


if __name__=="__main__":
    frequency()
    controls()
    energy()
