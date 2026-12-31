"""47M. Approximate thermal calibration and a one-window fringe bound."""
from math import sqrt,log,exp,pi,ceil
import numpy as np
from scipy.special import erfc
from scipy.stats import binom
from scipy.optimize import minimize_scalar
from scipy.linalg import eigh_tridiagonal
from common import save


def window(G,R,q):
    # d=2 throughout. Replace the hidden inside probability by a threshold.
    M=ceil(R)
    def upper(t):
        a=min(1.,q/(1-t))
        return a+(1-a)*(1-(t/M)**2)**(G/2)
    sol=minimize_scalar(upper,bounds=(0,1-1.e-10),method='bounded',
                        options=dict(xatol=1.e-11))
    return sol.fun,sol.x


def shape():
    rows=[]
    for m in (1,2,3,5):
        for u in (.05,.3,1.,3.):
            for length in (24,80,256):
                # Extremize translation plus a reward for occupying the central window.
                reward=np.zeros(2*length+m)
                reward[length:length+m]=1
                w,v=eigh_tridiagonal(u*reward,np.full(len(reward)-1,.5),
                                     select='i',select_range=(len(reward)-1,len(reward)-1))
                y=v[:,0]
                p=reward@(y**2)
                z=y[:-1]@y[1:]
                bound=sqrt(max(0.,1-(p/m)**2))
                assert z<=bound+1.e-10 and abs(w[0]-z-u*p)<1.e-10
                rows.append(dict(width=m,reward=u,pad=length,inside=p,overlap=z,
                                 bound=bound,slack=bound-z))
                if m==1 and length==256:
                    assert bound-z<1.e-6
    save("thermaltolerance-shift",rows)


def finite():
    # R=3 is preassigned before using any outcomes. Others are numerical diagnostics.
    eps=.001
    rows=[]
    for R in range(1,8):
        q=erfc(R/sqrt(2))+eps
        v,t=window(256,R,q)
        rows.append(dict(R=R,tail=q,t=t,Vmax=v,dark_min=(1-v)/2))
    save("thermaltolerance-window",rows)
    p=rows[2]['tail']
    v=rows[2]['Vmax']
    def decision(name,lo,hi,bias,level,step):
        for n in range(step,2000000,step):
            cut=int(binom.ppf(1-level,n,lo+bias))+1
            alpha=binom.sf(cut-1,n,lo+bias)
            beta=binom.cdf(cut-1,n,hi-bias)
            if max(alpha,beta)<level:
                break
        assert max(alpha,beta)<level
        return dict(name=name,lo=lo,hi=hi,bias=bias,n=n,cut=cut,alpha=alpha,beta=beta)
    save('thermaltolerance-test',
         [decision("calibrate",p-eps,p,.00005,.005,1000),
          decision("interference",(1-exp(-2))/2,(1-v)/2,.002,.005,10)])


def rates():
    rows=[]
    C=pi*sqrt(log(3))
    for j in range(3,23):
        N=2**j
        eps=.001
        # A mixture of the whole independent thermal array with the whole squeezed array.
        logv=-1/N  # variance 1/N^2 along P relative to vacuum, b0=2
        shared=(1-eps)*exp(-2*N)+eps*exp(logv)
        independent=N*log((1-eps)*exp(-2)+eps*exp(logv/N))
        R=ceil(sqrt(2*log(N)))
        limit,t=window(N,R,erfc(R/sqrt(2))+eps)
        assert shared<=limit+1.e-10
        rows.append(dict(N=N,R=R,threshold=t,Vmax=limit,shared=shared,
                         log_independent=independent,asymptotic_log=-C*sqrt(N),
                         log_fixed=log(eps),log_power=-2*log(N)))
    save('thermaltolerance-data',rows)


if __name__=="__main__":
    shape()
    finite()
    rates()
