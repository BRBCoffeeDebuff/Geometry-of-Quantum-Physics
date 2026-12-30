"""42T. Directed energy and joint two-frequency tests, deterministic."""
from math import pi,cos,log,exp,ceil,sqrt
import numpy as np
from scipy.integrate import quad
from common import save

PLANCK=6.62607015e-34
JUMP=5.


def power():
    rows=[]
    for low,high in ((1.,5.),(0.,10.),(3.,9.)):
        for kind,T in (("open",lambda f:1.),("half",lambda f:.5),
                       ("rolloff",lambda f:1/(1+(f/5.)**2))):
            # GHz and fW
            factor=.5*PLANCK*1.e33
            exact=factor*quad(lambda f:f*T(f),low,high,epsabs=1e-12)[0]
            for ns in (1,4,16,64,256,1024,4096):
                f=np.arange(int(low*ns)+1,int(high*ns)+1,dtype=float)/ns
                ring=factor*np.sum(T(f)*f)/ns
                rows.append(dict(low_GHz=low,high_GHz=high,profile=kind,period_ns=ns,
                    modes=len(f),power_fW=ring,integral_fW=exact,relative=ring/exact-1))
    save("bandpairs-data",rows)


def direct(modes,N,a=JUMP):
    # Unordered endpoint intensity on the 2 pi circle, with diagonal avoided.
    t=np.arange(N)*2*pi/N
    s=t+pi/N
    val=0.
    for n,b,phase in modes:
        val+=b*(np.cos(n*t[:,None]+phase)-np.cos(n*s[None,:]+phase))/sqrt(pi*n)
    K=np.sin((t[:,None]-s[None,:])/2)
    return exp(-pi*np.mean((np.sin(.5*a*val)/K)**2)/a**2)


def spectral(modes,N,a=JUMP):
    # Energy of the harmonic phase, computed with Fourier modes.
    t=np.arange(N)*2*pi/N
    h=sum(b*np.cos(n*t+phase)/sqrt(pi*n) for n,b,phase in modes)
    c=np.fft.fft(np.exp(1j*a*h))/N
    energy=2*pi*np.abs(np.fft.fftfreq(N,d=1./N))@np.abs(c)**2
    return exp(-energy/(2*a*a))


def covariances():
    rows=[]
    for n,m in ((1,1),(1,2),(1,3),(2,5),(4,7),(8,16),(32,64)):
        for eta,phase in ((1.,0.),(1.,.61),(.5,pi/2)):
            c=JUMP**2*eta**2/(pi*max(n,m))
            target=c*(1+.5*cos(2*phase) if n==m else 1)
            for N in (24,96,384):
                t=np.arange(N)*2*pi/N
                s=t+pi/N
                def inc(k,p):
                    f=lambda x:np.cos(k*x+p)/sqrt(pi*k)
                    return f(t[:,None])-f(s[None,:])
                K=np.sin((t[:,None]-s[None,:])/2)
                val=JUMP**2*eta**2*pi/2*np.mean((inc(n,0)*inc(m,phase)/K)**2)
                # Integrate over the gap only, after phase averaging.
                const=1+.5*cos(2*phase) if m==n else 1.
                def integrand(x):
                    return (np.sin(n*x/2)*np.sin(m*x/2)/np.sin(x/2))**2
                gap=quad(integrand,0,2*pi,epsabs=1.e-10,limit=300)[0]
                avg=JUMP**2*eta**2*gap*const/(pi*pi*n*m)
                occ=.5*eta
                rows.append(dict(n=n,m=m,phase=phase,eta=eta,N=N,direct=val,by_gap=avg,
                           prediction=target,error=val-target,excess_number_covariance=c/4,
                           number_covariance=c/4+(occ*(1+occ) if m==n else 0),
                           independent_number_covariance=c/4+occ*(1+occ) if m==n else 0.))
            assert max(abs(val-target),abs(avg-target))<1.e-7
    save("bandpairs-cov",rows)


def score(n,m,eta,phase,N,method,a=JUMP):
    def joint(x,y):
        labels=[(n,x*sqrt(eta),0.),(m,y*sqrt(eta),phase)]
        return exp(-.5*(x*x+y*y))*method(labels,N,a)
    together=(joint(1,1)+joint(1,-1))/2
    apart=joint(1,0)*joint(0,1)
    margin=abs(together-apart)/2-.0005
    trials=ceil(2*log(100)/margin**2) if margin>0 else "unresolved"
    return dict(n=n,m=m,jump=a,eta=eta,phase=phase,N=N,method=method.__name__,common=together,
                independent=apart,gaussian=exp(-(1+eta)),difference=together-apart,
                threshold=(together+apart)/2,margin=margin,trials=trials)


def decisions():
    rows=[]
    for n,m in ((1,2),(1,3),(2,5),(4,7)):
        for eta,phase in ((.9,0.),(.5,.61),(0.,0.)):
            for N in (24,96,384):
                for method in (direct,spectral):
                    rows.append(score(n,m,eta,phase,N,method))
            assert max(abs(rows[-1][k]-rows[-2][k]) for k in ("common","independent"))<1.e-7
    save("bandpairs-score",rows)
    rows=[]
    for a in (.01,1.,2.,3.,5.,8.,12.,20.):
        for n in (1,2,4,8,16,32,64):
            rows.append(score(n,2*n,.9,0.,4096,spectral,a))
    save("bandpairs-length",rows)


if __name__=="__main__":
    power()
    covariances()
    decisions()
