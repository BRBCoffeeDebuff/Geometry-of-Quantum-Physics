"""48A. Summing calibrated shifts at unknown times on a single delayed mode."""
from math import sqrt,pi,exp,log,cos
import numpy as np
from scipy.integrate import quad
from scipy.stats import binom
from common import save
from onepacket import parameters


def costs(M,h,r):
    S,t,_=parameters(M,r,.5)
    d=sqrt(2/S)*h
    L=2*pi/d
    delta=L**(-1/3)
    assert delta<L/2
    p=L*L/12+(1-8/pi**2)*delta**2
    q=pi**2/(8*L*delta)
    n=(p+q-1)/2
    # Probability of a correct projection is bounded from below by its no-loss term.
    err=1-exp(n*log(t))
    return dict(M=M,h=h,r=r,S=S,t=t,d=d,L=L,delta=delta,P2=p,Q2=q,n=n,per=n/M,
                floor=pi*pi/(12*h*h),guarantee=err,vacuum=.5*exp(-h*h/S))


def audit(c):
    L,d,z=c["L"],c["d"],c["delta"]
    a=L/2-z
    b=L/2+z
    w=pi/(4*z)
    def psi(p):
        return (1 if p<a else cos((p-a)*w))/sqrt(L)
    def integrate(fun):
        return 2*quad(fun,0,b,points=[a],epsabs=1.e-12)[0]
    norm=integrate(lambda p:psi(p)**2)
    p2=integrate(lambda p:(p*psi(p))**2)
    q2=integrate(lambda p:0 if p<a else (np.sin((p-a)*w)*w)**2/L)
    assert max(abs(norm-1),abs(p2-c["P2"]),abs(q2-c["Q2"]))<1.e-6
    for N in (256,1024,4096,16384):
        step=b/N
        p=(np.arange(-N,N)+.5)*step
        u=np.array([psi(abs(t)) for t in p])
        # Fourier differentiation on a larger zero-padded interval.
        pad=np.pad(u,(N,N))
        x=2*pi*np.fft.fftfreq(len(pad),step)
        naive=(x*x@abs(np.fft.fft(pad))**2)*step/len(pad)
        # Odd reflection through each zero gives a smooth derivative at both walls.
        anti=np.r_[u,-u]
        qmesh=(x*x@abs(np.fft.fft(anti))**2)*step/(2*len(anti))
        pmesh=(p*u)@(p*u)*step
        overlap=max(abs(step*(u*u)@np.cos(p*d*j)) for j in (1,2,5,9))
        yield dict(M=c["M"],h=c["h"],N=N,norm=norm,p2=p2,q2=q2,
                   dp=abs(pmesh-p2),dq=abs(qmesh-q2),zero_pad=abs(naive-q2),overlap=overlap,
                   direct=max(abs(integrate(lambda p:psi(p)**2*cos(p*d*j))) for j in (1,2,5,9)))
    assert max(overlap,abs(pmesh-p2),abs(qmesh-q2))<1.e-6


def pattern():
    rows=[]
    M=64
    r=8
    w=np.r_[np.arange(0,r)/r,np.ones(M+1),np.arange(r-1,-1,-1)/r]
    w/=np.linalg.norm(w)
    for mult in (1,10,100,1000):
        for name,src in [("early",[(0,5)]),("late",[(63,5)]),("split",[(14,2),(63,3)])]:
            v=np.zeros(M)
            for j,b in src:
                v[j]=b*mult
            for fault in (0.,.002):
                broken=v.copy()
                broken[-1]*=1+fault
                path=(np.r_[0,broken]+np.r_[broken,0])/2
                score=w[r:r+M+1]@path*sqrt(costs(M,1.,r)["S"])
                rows.append(dict(mult=mult,pattern=name,gainfault=fault,total=v.sum(),
                                 inferred=score,offset=score-v.sum()))
                if not fault:
                    assert abs(score-v.sum())<1.e-8
    save("sumwave-input",rows)


def main():
    data=[costs(4**k,h,r) for k in range(2,11) for h in (1.,2.) for r in (1,2**k)]
    save("sumwave-data",data)
    rows=[t for c in data if c["M"] in (16,64,256) and c["r"]>1 for t in audit(c)]
    save("sumwave-check",rows)
    pattern()
    c=costs(64,1.,8)
    a=c["guarantee"]+.002
    b=c["vacuum"]-.002
    for N in range(1,10000):
        cut=int(binom.ppf(.99,N,a))+1
        e1=binom.sf(cut-1,N,a)
        e2=binom.cdf(cut-1,N,b)
        if max(e1,e2)<.01:
            break
    assert max(e1,e2)<.01
    save("sumwave-test",[dict(M=64,h=1,r=8,N=N,cut=cut,upper=a,lower=b,alpha=e1,beta=e2)])


if __name__=="__main__":
    main()
