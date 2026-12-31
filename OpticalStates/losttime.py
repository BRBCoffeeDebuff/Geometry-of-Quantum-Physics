"""47Y. Joint timing and sign in one delayed port, fixed preparation."""
from math import exp,sqrt,pi
import numpy as np
from scipy.linalg import eigh,toeplitz
from scipy.stats import binom
from common import save
from lostdial import propagation,binary


def amplitude(M,l,r,n):
    # Signals at 0,...,M-1. Include both copies and l-1, r-1 padding.
    N=l+r+M-1
    C=(np.eye(N,N+1)+np.eye(N,N+1,k=1))/2
    Y=C[:,l:l+M]
    L,t,V=np.linalg.svd(C,full_matrices=False)
    d=np.full(len(t),sqrt(2))
    gain=np.array([propagation(x,y*y,n)[0]/sqrt(2) for x,y in zip(d,t)])
    amp=gain[:,None]*V[:,l:l+M]
    P=Y.T@np.linalg.solve(np.eye(N)-n/(1+n)*(C@C.T),Y)
    assert max(abs((amp.T@amp-P).flat[:]))<1.e-7
    return amp


def gram(M,a):
    first=np.r_[1,np.exp(-a*a*(2*np.arange(1,M)-1))]
    return toeplitz(first)


def measure(G):
    e,v=eigh(G)
    assert min(e)>-1.e-8
    return ((v*np.sqrt(np.maximum(0,e)))@v.T)**2


def joint():
    rows=[]
    conf=[]
    for M in (2,6):
        for l,r,n in ((1,1,0),(4,4,16),(8,8,128),(1,24,4096),(24,24,4096),(64,64,65536)):
            A=.5*amplitude(M,l,r,n)
            J=np.hstack([A,-A])
            D=((J[:,:,None]-J[:,None,:])**2).sum(axis=0)
            G=np.exp(-D/2)
            P=measure(G)
            i=np.arange(2*M)
            signmiss=(i[:,None]//M!=i[None,:]//M)
            timemiss=(i[:,None]%M!=i[None,:]%M)
            assert np.max(abs(P.sum(axis=1)-1))<1.e-9
            rows.append(dict(M=M,l=l,r=r,n=n,total=n*len(A),signal=(P*signmiss).sum()/(2*M),
                             timing=(P*timemiss).sum()/(2*M),joint=1-np.diag(P).mean(),
                             bothwrong=(P*signmiss*timemiss).sum()/(2*M),
                             time_comparison=np.max(abs(G[:M,:M]-gram(M,.5))),
                             crossmax=np.max(G[:M,M:])))
            if M==2 and l==r==8:
                for j,row in enumerate(P):
                    conf.append(dict(input=j,**{"out"+str(k):p for k,p in enumerate(row)}))
    save("losttime-data",rows)
    save("losttime-matrix",conf)


def integral(a,N):
    t=2*pi*np.arange(N)/N
    q=exp(-2*a*a)
    w=1+2*exp(-a*a)*(np.cos(t)-q)/(1-2*q*np.cos(t)+q*q)
    assert min(w)>0
    return np.sqrt(w).mean()**2


def asymptotic():
    rows=[]
    pairs=[]
    for a in (.3,.5,.8):
        ref=integral(a,4096)
        assert abs(ref-integral(a,1024))<1.e-7
        for m in (8,32,128,512):
            P=measure(gram(m,a))
            avg=np.diag(P).mean()
            rows.append(dict(a=a,M=m,success=avg,center=P[m//2,m//2],limit=ref,
                             error=abs(avg-ref)))
        assert abs(avg-ref)<.002
        for d in (1,2,5):
            for pad in (2,8,32):
                M=2*pad+d
                # Real staircase. Same-sign pulse at the right versus at the left.
                step=np.r_[np.zeros(pad),1.,2*np.ones(d-1),1.,np.zeros(pad)]
                D2=a*a*np.linalg.norm(step-step.mean())**2
                expected=a*a*(4*d-2-4*d*d/(M+1))
                assert abs(D2-expected)<1.e-8
                pairs.append(dict(a=a,d=d,pad=pad,finite=D2,limit=a*a*(4*d-2),
                                  error=binary(sqrt(2*D2)),floor=binary(sqrt(2*a*a*(4*d-2)))))
    save("losttime-block",rows)
    save("losttime-pair",pairs)
    a=.002
    b=binary(1.)-.002
    for n in range(1,1000):
        cut=int(binom.ppf(.99,n,a))+1
        e1=binom.sf(cut-1,n,a)
        e2=binom.cdf(cut-1,n,b)
        if max(e1,e2)<.01:
            break
    assert max(e1,e2)<.01
    save("losttime-test",[dict(n=n,cut=cut,tag=a,timing=b,alpha=e1,beta=e2)])


if __name__=="__main__":
    joint()
    asymptotic()
