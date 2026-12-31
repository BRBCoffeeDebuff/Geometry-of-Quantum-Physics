"""47Z. A single incident cat for an unknown arrival, and the block converse."""
from math import sqrt,pi,cos,exp,tanh,log
import numpy as np
from scipy.linalg import expm
from scipy.special import ndtr
from scipy.stats import binom
from common import save


def parameters(M,r,a):
    S=M+2*r/3+1/(3*r)
    t=1-1/(2*r*S)
    m=pi*pi*S/(64*a*a*t)
    return S,t,m


def design(M,r,a,power=1.):
    S,t,m=parameters(M,r,a)
    x=a*sqrt(power/S)
    T=t*power
    def parity(sign,dephase):
        q=(sign-1)*x
        v=exp(-2*T*m)
        if not dephase:
            v=(v+exp(-2*(1-T)*m)*cos(4*sqrt(T*m)*q))/(1+exp(-2*m))
        return v*exp(-2*q*q)
    def error(b):
        return (2-parity(1,b)+parity(-1,b))/4
    n=m*tanh(m)
    var=T/(sqrt(n)+sqrt(n+1))**2+1-T
    return dict(M=M,r=r,a=a,power=power,S=S,t=t,A2=m,n=n,per=n/M,limit=pi*pi/(64*a*a),
                plus=(1-parity(1,False))/2,minus=(1+parity(-1,False))/2,
                error=error(False),dephased=error(True),squeezed=ndtr(-2*x/sqrt(var)))


def fock(M,r,a,power,N):
    # Finite packet, padded by zero. Check *every* candidate arrival.
    w=np.r_[np.arange(1,r)/r,np.ones(M+1),np.arange(r-1,0,-1)/r]
    w=w/np.linalg.norm(w)
    inc=(np.r_[0,w]+np.r_[w,0])/2
    noise=np.diff(np.r_[0,w,0])/2
    t=inc@inc
    assert abs(t+noise@noise-1)<1.e-12
    assert np.ptp(inc[r:r+M])<1.e-12
    m=parameters(M,r,a)[2]
    T=power*t
    x=a*sqrt(power)*inc[r]
    # Construct a pure even wave in the number basis. Split photon counts to model attenuation.
    i=np.arange(N)
    psi=np.real(np.cumprod(np.r_[1.,1j*sqrt(m)/np.sqrt(i[1:])]))
    psi/=np.linalg.norm(psi)
    prep=psi**2@i
    lost=i[:,None]
    total=i[None,:]+lost
    joint=psi[np.minimum(N-1,total)]*np.sqrt(binom.pmf(lost,total,1-T))
    joint[total>=N]=0
    destroy=np.diag(np.sqrt(i[1:]),1)
    E=expm(-2*x*(destroy.T-destroy))
    parity=(-1)**i
    p=parity@(joint**2).sum(axis=0)
    q=parity@((joint@E.T)**2).sum(axis=0)
    return (2-p+q)/4,prep,t


def challenge():
    checks=[]
    for M,r,a in [(64,8,.5),(4,2,.5),(16,4,.3),(25,5,.8),(64,1,.5)]:
        for power in (1.,.99):
            u=design(M,r,a,power)
            for N in [32,64,128,192]:
                v,n,t=fock(M,r,a,power,N)
                checks.append(dict(M=M,r=r,a=a,power=power,N=N,exact=u["error"],calc=v,
                                   diff=abs(u["error"]-v),energy_error=abs(n-u["n"]),
                                   gain_error=abs(u["t"]-t)))
            assert max(checks[-1][s] for s in ("diff","energy_error","gain_error"))<1.e-6
    save("onepacket-check",checks)
    primary=design(64,8,.5)
    a,b=primary["error"]+.002,primary["dephased"]-.002
    for n in range(1,50000):
        cut=int(binom.ppf(.99,n,a))+1
        e1=binom.sf(cut-1,n,a)
        e2=binom.cdf(cut-1,n,b)
        if max(e1,e2)<.01:
            break
    assert max(e1,e2)<.01
    save("onepacket-test",[dict(n=n,cut=cut,cat=a,mixed=b,alpha=e1,beta=e2)])


def converse():
    rows=[]
    for a in (.3,.5,.8):
        for k in (1,2,8,32,128,512):
            for j in (0,k//2,k-1):
                h=np.full(k,-2*a/k)
                h[j]+=2*a
                # Input discrepancy h with zero sum. The output average of h is a difference.
                v=np.cumsum(np.r_[0,h]+np.r_[h,0])
                assert abs(v[-1])<1.e-10
                cost=v@v
                lower=pi*pi/(64*a*a)-.5/k
                rows.append(dict(a=a,k=k,j=j,cost=cost,bound=16*a*a*(k+1),
                                 density_lower=lower,limit=pi*pi/(64*a*a)))
                assert cost<=rows[-1]["bound"]
    save("onepacket-block",rows)


if __name__=="__main__":
    save("onepacket-data",[design(M,r,a,power) for a in (.3,.5,.8) for j in range(1,11)
                           for M in [4**j] for r in (1,2**j) for power in (1.,.99)])
    challenge()
    converse()
