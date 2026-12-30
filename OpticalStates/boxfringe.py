"""47J. Translation near a hard wall in oscillator space."""
from math import log,pi,sqrt
import numpy as np
from scipy.linalg import eigh_tridiagonal,eigh,expm
from scipy.special import gammaln,eval_genlaguerre
from common import save


def packet(L):
    j=2*np.arange(1+L//2)
    diag=j+.5
    off=-.5*np.sqrt(j[1:]*(j[1:]-1))
    e,z=eigh_tridiagonal(diag,off,select="i",select_range=(0,0))
    v=np.zeros(L+1)
    v[j]=z[:,0]
    return e[0],v


def translate(L,b):
    # Project exact infinite displacement matrix, not its generator.
    j=np.arange(L+1)
    r,t=np.tril_indices(L+1)
    low=np.exp(-b/2+.5*((r-t)*log(b)+gammaln(t+1)-gammaln(r+1)))
    low*=eval_genlaguerre(t,r-t,b)
    D=np.empty((L+1,L+1))
    D[r,t]=low
    D[t,r]=low*(-1.)**(r-t)
    return D


def pair(T,L):
    _,v=packet(T)
    i,j=np.indices((L+1,L+1))
    pref=np.exp(.5*(gammaln(i+j+1)-gammaln(i+1)-gammaln(j+1)-(i+j)*log(2)))
    y=pref*np.pad(v,(0,2*L-T))[i+j]
    norm=np.linalg.norm(y)
    return y/norm,1-norm**2


def main():
    b=2.
    a=pi*pi*b/8
    g=log(3.)
    single=[]
    double=[]
    test=[]
    for L in [8,16,32,64,128,256,512]:
        D=translate(L,b)
        p,v=packet(L)
        H=(D+D.T)/2
        h=eigh(H,eigvals_only=True,subset_by_index=(L,L))[0]
        z=v@D@v
        # Incorrect control: project generator first. An odd matrix has a zero mode.
        ev=eigh_tridiagonal(np.zeros(L+1),np.sqrt(2*b)*np.sqrt(np.arange(1,L+1)/2),
                            eigvals_only=True)
        wrong=max(np.cos(ev))
        assert z<=h+1.e-10 and 1-z<=p*b+1.e-10 and abs(wrong-1)<1.e-10
        groups=round(g*L**2/a)
        single.append(dict(L=L,groups=groups,kinetic=p,Lkin=L*p*b,
                           cost=L*(1-z),optimal=L*(1-h),wrong=L*(1-wrong),
                           target=a,ratio=(-log(2/3)+L*g-groups*log(z))/sqrt(groups),
                           limit=2*sqrt(a*g)))
        if L<=128:
            for ext in [0,12,48,100]:
                K=L+ext
                A=np.diag(np.sqrt(np.arange(1,K+1)),1)
                U=expm(sqrt(b)*(A.T-A))[:L+1,:L+1]
                err=np.max(np.abs(D-U))
                test.append(dict(L=L,pad=ext,error=err))
            assert err<1.e-6
        for name,T in [('same',L),('buffer',2*int(L-L**(2/3))),('full',2*L)]:
            C,lost=pair(T,L)
            z2=np.sum(C*(D@C@D.T))
            assert z2>0 and abs(np.sum(C*C)-1)<1.e-10
            double.append(dict(L=L,design=name,total=T,lost=lost,overlap=z2,cost=L*(1-z2),
                               ratio=(-log(2/3)+L*g-groups*log(z2))/sqrt(groups)))
    save('boxfringe-data',single)
    save('boxfringe-pair',double)
    save('boxfringe-check',test)


if __name__=="__main__":
    main()
