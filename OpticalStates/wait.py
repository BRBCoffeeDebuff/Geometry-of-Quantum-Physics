"""40J. Independent delays after a general operation. All frequencies are angular."""
from math import cosh,pi,sqrt
import numpy as np
from scipy.linalg import expm
from scipy.special import i1,roots_legendre
from scipy.stats import binom
from common import save
from tower import pulse,score,shift

T=50.
w=.1
a=T*w
eta=1/cosh(a)
seed=4020261229


def response(d):
    return (np.cosh(np.sqrt(a*a-(T*np.asarray(d))**2+0j))/cosh(a)).real


def delays(m):
    x,y=roots_legendre(m)
    v=np.sqrt(1-x*x)
    return T*(1+np.r_[-1,x,1]),eta*np.r_[1,y*a*i1(a*v)/v,1]/2


def coherent():
    # Conserving isometry from 40I, tracing an initially coherent supply.
    V=np.zeros((3,3,2,2))
    V[1,0,0,0]=V[0,1,0,1]=V[0,2,1,0]=1
    V[1,1,1,1]=V[2,0,1,1]=1/sqrt(2)
    Y=V.sum(axis=-1)/sqrt(2)
    return Y[:,:,1]@Y[:,:,0].T


def evolve(A,H,m,ref=1.,tick=None):
    t,p=delays(m)
    B=np.zeros_like(A,dtype=complex)
    if tick:
        t=tick*np.rint(t/tick)
    for s,r in zip(t,p):
        U=expm(-1j*s*H)
        B+=r*np.exp(1j*ref*s)*U@A@U.conj().T
    return B


def grid():
    table=[]
    rng=np.random.default_rng(seed)
    fake=coherent()
    for d in [0,.96,1,1.19,2,2.37,1+2*pi]:
        H=np.diag([0.,1.,1+d])
        V=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
        x=V@fake@V.conj().T
        h=V@H@V.conj().T
        ref=response(d-1)**2/64
        for m in [8,24,48,96,192,384]:
            B=evolve(x,h,m)
            u=score(B,2)
            table.append(dict(case="coherent",gap=d,labels=3,angles=0,nodes=m,
                              exact=ref,direct=u,error=abs(u-ref)))
            if m==384:
                assert abs(u-ref)<1.e-9
    ref=score(shift(.5,42),2)
    for M,J in [(5,32),(9,32),(18,32),(18,4)]:
        x=pulse(.5,M,J)
        for m in [8,24,96,384,800]:
            B=evolve(x,np.diag(np.arange(M)),m)
            u=score(B,2)
            table.append(dict(case="push",gap=1.,labels=M,angles=J,nodes=m,
                              exact=ref,direct=u,error=abs(u-ref)))
            if m==800 and M==18 and J==32:
                assert abs(u-ref)<1.e-9
    save("wait-grid",table)
    out=[]
    for label,d,ref,tick in [("ideal",1,1,None),("coherent",2,1,None),
                             ("shared",2,1,None),("alias",1+2*pi,1,1),
                             ("reversed",1,-1,None)]:
        x=shift(.5,18) if label in ["ideal","reversed"] else fake
        H=np.diag(np.arange(len(x))) if len(x)>3 else np.diag([0.,1.,1+d])
        if label=="shared":
            t,p=delays(96)
            z=0.
            for s,r in zip(t,p):
                U=expm(-1j*s*H)
                z+=r*score(U@x@U.conj().T,2)
        else:
            z=score(evolve(x,H,384,ref,tick),2)
        out.append(dict(case=label,gap=d,W=z,plus=(1+z)/2))
    save("wait-controls",out)


def sample(n):
    # Poisson number of turns conditioned even, uniform order statistics.
    rng=np.random.default_rng(seed)
    k=rng.poisson(a,n)
    while (k%2).any():
        sel=k%2==1
        k[sel]=rng.poisson(a,sel.sum())
    x=rng.integers(0,2,n).astype(float)
    sel=k>0
    j=k[sel]//2
    x[sel]=rng.beta(j,j)
    return 2*T*x


def sampling():
    t=sample(262144)
    rows=[]
    for d in [0.,.96,1.,1.19,2.,2.37,1+2*pi]:
        z=np.exp(-1j*(d-1)*(t-T))
        for m in (4096,32768,len(t)):
            v=z[:m]
            err=sqrt(max(0.,1-abs(v.mean())**2)/(m-1))
            rows.append(dict(gap=d,samples=m,expected=response(d-1),real=v.mean().real,
                             imag=v.mean().imag,error=abs(v.mean()-response(d-1)),rms=err))
    save("wait-sample",rows)


def continuous():
    ref=score(shift(.5,42),2)
    rows=[]
    for width in [.0001,.001,.005,.02,.05,.1,.2]:
        for m in [8,24,64,96]:
            x,p=roots_legendre(m)
            v=np.sqrt(p/2)
            K=np.outer(v,v)*response(width*np.subtract.outer(x,x))
            factor=score(K,2)
            r=8*sqrt(ref/factor)
            rows.append(dict(width=width,nodes=m,factor=factor,W=ref*factor,
                             plus=(1+ref*factor)/2,match_r=r,feasible=int(r<=1)))
    save("wait-continuous",rows)


def design():
    rows=[]
    for d in np.linspace(0,.60,601):
        rows.append(dict(detuning=d,optimal=response(d),
                         uniform=np.sinc(T*d/pi),triangular=np.sinc(T*d/(2*pi))**2))
    save("wait-data",rows)
    n=600000
    bias=.0005
    q=.5+.0107606543308/2-bias
    rows=[]
    for tag,u in [("continuous",eta),("rounded",eta+.005),("shorter",1/cosh(3.))]:
        null=.5+u*u/2
        p=null+bias
        cut=int(binom.isf(.01,n,p))+1
        rows.append(dict(case=tag,eta=u,ceiling=null,bias=bias,blocks=n,cut=cut,
                         size=binom.sf(cut-1,n,p),miss=binom.cdf(cut-1,n,q)))
    save("wait-test",rows)


if __name__=="__main__":
    grid()
    sampling()
    continuous()
    design()
