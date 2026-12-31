"""47K. Two unequal oscillator frequencies, and two different calibration claims."""
from math import exp,sqrt,log,pi
import numpy as np
from scipy.linalg import expm,eigvalsh
from scipy.sparse.linalg import eigsh,LinearOperator
from scipy.special import gammaln
from scipy.stats import binom
from boxfringe import packet,translate
from common import save


def frequencies(f):
    # f is the fraction of the difference energy on the lower frequency.
    b=np.array([2*f,1-f])
    D=sum(b/np.tanh(np.array([.5,1.])))
    return b,D


def calc(f,L,whole,rng):
    b,D=frequencies(f)
    i,j=np.indices((L+1,L//2+1))
    cost=i+2*j
    mask=cost<=L if whole else np.maximum(i,2*j)<=L
    A=translate(L,b[0])
    B=translate(L//2,b[1])
    size=int(mask.sum())
    def apply(v):
        a=np.zeros(mask.shape)
        a[mask]=v
        return ((A@a@B.T+A.T@a@B)/2)[mask]
    H=LinearOperator((size,size),matvec=apply,dtype=float)
    e,y=eigsh(H,k=1,which="LA",v0=rng.normal(size=size),tol=1.e-11,maxiter=4000)
    residual=np.linalg.norm(apply(y[:,0])-e[0]*y[:,0])
    assert residual<1.e-8
    # Put a collective finite packet on the displacement axis, then impose local caps.
    scale=2. if whole else max(2*f,2*(1-f))
    t=b[0]/sum(b)
    T=2*int((1-.5*L**(-1/3))*L*sum(b)/scale/2)
    v=packet(T)[1]
    power=i+j
    terms=np.exp(.5*(gammaln(power+1)-gammaln(i+1)-gammaln(j+1)+i*log(t)+j*log(1-t)))
    wave=terms*np.pad(v,(0,max(0,power.max()-T)))[power]
    wave[~mask]=0.
    mass=np.sum(wave**2)
    wave/=sqrt(mass)
    z=np.sum(wave*(A@wave@B.T))
    assert 0<z<e[0]+1.e-9
    # Exact domination criterion for this rank-one packet at price c exp(-L).
    c=(1-exp(-1))*(1-exp(-2))
    glob=np.sum(wave**2*np.exp(cost-L))
    def load(matrix,gap):
        h=np.exp((np.arange(len(matrix))*gap-L)/2)
        return c/(1-exp(-gap))*eigvalsh(h[:,None]*matrix*h[None,:])[-1]
    one=max(load(wave@wave.T,1.),load(wave.T@wave,2.))
    assert one<1+1.e-10 and (not whole or glob<=1+1.e-10)
    return dict(f=f,L=L,mode='joint' if whole else 'separate',size=size,packet_T=T,
                kept=mass,eigen=e[0],residual=residual,packet=z,
                scaled=L*(1-e[0]),scaled_packet=L*(1-z),target=pi**2*scale/8,
                price_log=log(c)-L,whole_ratio=glob,tone_ratio=one)


def check():
    rows=[]
    for f in (.3,.5):
        b,_=frequencies(f)
        for L in (4,10,18):
            for phi in (0.,1.24):
                mats=[]
                for n,u,theta in zip([L,L//2],b,[phi,-2*phi]):
                    a=np.diag(np.sqrt(np.arange(1,n+1+50)),1)
                    alpha=sqrt(u)*np.exp(1j*theta)
                    mats.append(expm(alpha*a.T-np.conj(alpha)*a)[:n+1,:n+1])
                U=np.kron(*mats)
                i,j=np.indices((L+1,L//2+1))
                for mode,mask in [('joint',i+2*j<=L),('separate',np.maximum(i,2*j)<=L)]:
                    M=U[np.ix_(mask.ravel(),mask.ravel())]
                    val=eigvalsh((M+M.conj().T)/2)[-1]
                    ref=calc(f,L,mode=='joint',np.random.default_rng(47))['eigen']
                    assert abs(val-ref)<1.e-6
                    rows.append(dict(f=f,L=L,phi=phi,mode=mode,dense=val,fast=ref,error=abs(val-ref)))
    save('twotones-check',rows)


def main():
    rng=np.random.default_rng(4711)
    rows=[calc(f,L,whole,rng) for f in [.5,.3] for whole in (True,False)
          for L in (4,8,16,32,64,128)]
    save("twotones-data",rows)
    check()
    rows=[]
    for f in np.linspace(0.,1.,201):
        b,D=frequencies(f)
        rows.append(dict(f=f,D=D,V=exp(-D/2),dark=(1-exp(-D/2))/2,
                         complete=pi,individual=pi*sqrt(max(f,1-f))))
    save('twotones-split',rows)
    low,high=[rows[j]['dark'] for j in (0,-1)]
    for n in range(10,5000):
        k=int(binom.ppf(.99,n,low+.002))+1
        a=binom.sf(k-1,n,low+.002)
        c=binom.cdf(k-1,n,high-.002)
        if max(a,c)<=.01:
            break
    assert max(a,c)<=.01
    save('twotones-test',[dict(upper_tone=low,lower_tone=high,n=n,k=k,alpha=a,beta=c)])


if __name__=="__main__":
    main()
