"""48B. The cost of keeping interference between histories with the same sum."""
from math import sqrt,log,exp,pi
import numpy as np
from scipy.integrate import quad
from scipy.stats import binom
from common import save
from sumwave import costs


def design(A,e):
    V=max(.5,A*A/(-2*log(1-e)))
    return V,(V+1/(4*V)-1)/2


def bounds():
    rows=[]
    for M in (64,1024,65536):
        for A in (.5,1.,2.):
            for e in (.2,.05,.01,.001,1.e-4,1.e-6,1.e-8):
                V,per=design(A,e)
                # For each k every contiguous block has the same lower bound, using average distance.
                k=np.arange(2,M+1)
                H=A*A*(1-e)**2/(e*(2-e))
                block=(M//k)*(k-1)*np.maximum(0.,H-(k+1)/3-.5)/2
                total=per*(M-1)
                j=np.argmax(block)
                assert block[j]<=total+1.e-8
                rows.append(dict(M=M,A=A,epsilon=e,var=V,bestk=k[j],lower=block[j],prep=total,
                                 scaled_low=e*block[j]/M,scaled_high=e*total/M,limit=A*A/4))
    save("quietsum-data",rows)


def channel():
    M=64
    # Embed the packet in a ring of empty padding. No occupied input wraps around.
    N=M+32
    I=np.eye(N)
    C=(I+np.roll(I,1,axis=0))/2
    D=I-C
    U=np.block([[C,D],[D,C]])
    assert np.max(abs(U@U.T-np.eye(2*N)))<1.e-10
    E=I[:,16:16+M]
    P=E@(np.eye(M)-np.ones((M,M))/M)@E.T
    w=np.pad(np.r_[np.arange(1,8)/8,np.ones(M+1),np.arange(7,0,-1)/8],(9,8))
    w/=np.linalg.norm(w)
    assert np.linalg.norm(P@C.T@w)<1.e-12
    rows=[]
    for A in (.5,1.,2.):
        for e in (None,.05,.001):
            V=.5 if e is None else design(A,e)[0]
            for d in (1,3,31,63):
                h=16
                z=(I[:,h]-I[:,h+d])/sqrt(2)
                u=np.zeros(N)
                u[h+1:h+d+1]=-sqrt(2)
                assert np.linalg.norm(D.T@u-z)<1.e-10
                before=np.r_[2*A*z,np.zeros(N)]
                after=U@before
                # Pull one measured lost position back to its two input ports.
                f=U.T@np.r_[np.zeros(N),u]
                var=.5*(f@f)+(V-.5)*np.linalg.norm(P@f[:N])**2
                shift=u@after[N:]
                # Momentum integral for unconditioned source interference.
                pvar=1/(4*V)
                raw=quad(lambda x:np.cos(2*A*sqrt(pvar)*x)*np.exp(-x*x/2)/sqrt(2*pi),
                         -12,12,epsabs=1.e-12)[0]
                target=exp(-A*A/(2*V))
                assert max(abs(var-(V+d-.5)),abs(shift-2*A),abs(raw-target))<1.e-7
                # Erasure by measuring all difference momenta and correcting the corresponding phase.
                def fringe(x,gain):
                    return np.cos((1-gain)*2*A*sqrt(pvar)*x)*np.exp(-x*x/2)/sqrt(2*pi)
                fixed=quad(fringe,-12,12,args=(1.,),epsabs=1.e-12)[0]
                wrong=quad(fringe,-12,12,args=(-1.,),epsabs=1.e-12)[0]
                rows.append(dict(A=A,d=d,goal=0. if e is None else 1-e,V=V,shift=shift,var=var,
                                 measured=raw,dark=(1-raw)/2,ceiling=sqrt(var/(var+A*A)),
                                 inverted=np.linalg.norm(U.T@after-before),correct=fixed,wrong=wrong))
    save("quietsum-check",rows)
    save("quietsum-large",[dict(A=j,raw=exp(-j*j),upper=1/sqrt(1+j*j))
                           for j in range(1,17)])


def trial():
    a=.025+.002
    b=(1-exp(-1))/2-.002
    for n in range(1,20000):
        cut=int(binom.ppf(.99,n,a))+1
        alpha=binom.sf(cut-1,n,a)
        beta=binom.cdf(cut-1,n,b)
        if max(alpha,beta)<.01:
            break
    assert max(alpha,beta)<.01
    c=costs(64,1.,8)
    save("quietsum-test",[dict(n=n,cut=cut,squeezed=a,blank=b,alpha=alpha,beta=beta,
                               total_mode=c["n"],difference_modes=63*design(1,.05)[1],
                               readerrbound=c["guarantee"])])


if __name__=="__main__":
    bounds()
    channel()
    trial()
