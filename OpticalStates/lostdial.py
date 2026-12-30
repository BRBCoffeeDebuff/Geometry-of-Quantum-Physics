"""47U. Loss in translated pointers, with a retained reference."""
from math import pi,exp,sqrt
import numpy as np
from scipy.stats import binom
from scipy.linalg import eigh,toeplitz
from common import save


def binary(D):
    t=exp(-D*D/2)
    return t/(2*(1+sqrt(1-t)))


def lattice(D,N):
    # Fourier coefficients of the Gram symbol and its positive heat-kernel sum.
    j=np.arange(1,1+int(16/D))
    t=np.arange(N)*2*pi/N-pi
    w=1+2*np.cos(np.outer(t,j))@np.exp(-j*j*D*D/4)
    k=np.arange(-1-int(2*D),2+int(2*D))
    g=2*sqrt(pi)/D*np.exp(-((t[:,None]+2*pi*k)/D)**2).sum(axis=1)
    assert abs(g.mean()-1)<1.e-8 and max(abs(w-g))<1.e-10
    return 1-np.sqrt(g).mean()**2,1-np.sqrt(np.maximum(0,w)).mean()**2


def gram(D,M):
    G=toeplitz(np.exp(-(np.arange(M)*D)**2/4))
    e,V=eigh(G)
    assert e.min()>-1.e-10
    diag=(V*V)@np.sqrt(np.maximum(0,e))
    return 1-(diag*diag).mean(),1-diag[M//2]**2


def propagation(d,eta,n):
    # q,p for the signal, idler and vacuum. Two-mode squeezing, signal loss, undo at new gain.
    I=np.eye(2)
    Z=np.diag([1.,-1.])
    def squeeze(t):
        S=np.eye(6)
        S[:4,:4]=np.block([[sqrt(1+t*t)*I,t*Z],[t*Z,sqrt(1+t*t)*I]])
        return S
    B=np.eye(6)
    B[:2,:2]=B[4:,4:]=sqrt(eta)*I
    B[:2,4:]=sqrt(1-eta)*I
    B[4:,:2]=-sqrt(1-eta)*I
    R=squeeze(-sqrt(eta*n/(1+(1-eta)*n)))
    F=R@B@squeeze(sqrt(n))
    C=F@F.T/2
    signal=(R@B@np.array([d,0.,0.,0.,0.,0.]))[0]
    # Returning the other port permits the inverse mixer, even on a non-Gaussian input.
    probe=np.array([d,0.,0.,0.,0.,0.])
    residual=np.linalg.norm(B.T@(B@probe)-probe)
    return signal,max(abs(C[:2,:2]-.5*I).max(),abs(C[:2,2:]).max()),residual


def main():
    trials=[]
    rates=[]
    checks=[]
    finite=[]
    for j,(d,eta) in enumerate([(2.,.5),(2.,.2),(2.,.8),(1.,.5),(3.,.5)]):
        D=d*sqrt(eta/(1-eta))
        for N in (32,128,512,2048):
            risk,other=lattice(D,N)
            checks.append(dict(case=j,N=N,positive=risk,series=other,delta=abs(risk-other)))
        assert abs(risk-other)<1.e-7
        for M in (8,32,128,512):
            avg,central=gram(D,M)
            finite.append(dict(case=j,M=M,square=avg,middle=central,limit=risk,diff=abs(avg-risk)))
        if j==0:
            assert abs(avg-risk)<1.e-3
        _,_,residual=propagation(d,eta,0.)
        assert residual<1.e-12
        trials.append(dict(case=j,d=d,eta=eta,D=D,binary=binary(D),ladder=risk,
                           vacuum=binary(d*sqrt(eta)),inverse_residual=residual))
        for n in [0.,.1,.25,.5,1.,2.,4.,8.,16.,32.,64.,128.,256.,1024.]:
            eff,cerr,_=propagation(d,eta,n)
            assert cerr<1.e-9 and abs(eff-d*sqrt(eta*(n+1)/(1+(1-eta)*n)))<1.e-9
            r,_=lattice(eff,2048)
            assert r>=risk-1.e-9 and binary(eff)>=binary(D)-1.e-9
            rates.append(dict(case=j,n=n,eff=eff,cov_error=cerr,binary=binary(eff),ladder=r,
                              binary_floor=binary(D),ladder_floor=risk))
    save("lostdial-data",trials)
    save("lostdial-cost",rates)
    save("lostdial-grid",checks)
    save("lostdial-block",finite)
    # Most favorable allowed channel for the attempted perfect reader.
    a=.002
    D=2.01*sqrt(.502/.498)
    b=binary(D)-.002
    for n in range(1,10000):
        cut=int(binom.ppf(.99,n,a))+1
        err1=binom.sf(cut-1,n,a)
        err2=binom.cdf(cut-1,n,b)
        if max(err1,err2)<.01:
            break
    assert max(err1,err2)<.01
    save("lostdial-test",[dict(dmax=2.01,etamax=.502,perfect=a,ordinary=b,
                               n=n,cut=cut,alpha=err1,beta=err2)])


if __name__=="__main__":
    main()
