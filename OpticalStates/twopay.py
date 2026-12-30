"""48I. Fixed targets for two passive transfers with the same initial state."""
from math import sqrt,asin,pi
import numpy as np
from scipy.linalg import eig_banded,expm
from scipy.sparse import eye,diags
from scipy.stats import binom
from finitering import spin,prepare
from common import save


def settings(N,case):
    h=sqrt(2)
    mean=sqrt(2*N)*asin(1/sqrt(N))
    return dict(unit=(h,h,1.,1.),matched=(mean,mean,1.,1.),other=(1.,2.5,.125,2.),
                signed=(1.,-2.5,-1.,.25),idle=(h,0.,1.,0.),half=(sqrt(pi),sqrt(pi),1.,1.))[case]


def changes(N,case):
    a,b,x,y=settings(N,case)
    t,p=a/sqrt(N/2),b/sqrt(N/2)
    X,Y,z=spin(N)
    return ((1-np.cos(t))*diags(z)+np.sin(t)*X-x*eye(N+1),
            (1-np.cos(p))*diags(z)+np.sin(p)*Y-y*eye(N+1))


def minimum(N,case):
    D,E=changes(N,case)
    G=D@D+E@E
    rows=np.zeros((3,N+1),complex)
    for k in range(3):rows[k,:N+1-k]=G.diagonal(-k)
    val=eig_banded(rows,lower=True,eigvals_only=True,select='i',select_range=(0,0))[0]
    diag=G.diagonal().real
    a,b,x,y=settings(N,case)
    if N<=64:
        assert abs(np.linalg.eigvalsh(G.toarray())[0]-val)<1.e-8
    assert val<=min(diag)+1.e-7 and val> -1.e-7
    return dict(N=N,case=case,optimal=val,projective=min(diag),filled=diag[0],
                mixture=(diag[0]+diag[-1])/2,limit=abs(a*b) if case!='matched' else 2.)


def probe(N,kind):
    X,Y,z=spin(N)
    a,b,x,y=settings(N,"matched")
    f=prepare(N,kind)
    v=np.arange(N+1,dtype=float)
    result=[]
    for M,G,t,axis in zip(changes(N,"matched"),[-1j*a*Y,1j*b*X],(x,y),("U","V")):
        W=expm(G.toarray()/sqrt(N/2))
        g=M@f
        exact=np.vdot(g,g).real
        mean=np.vdot(f,g).real+t
        prob=abs(W)**2*abs(f[None,:])**2
        delta=v[:,None]-v[None,:]
        tpm=np.sum(prob*(delta-t)**2)
        assert abs(tpm-np.sum(abs(f)**2*(M@M).diagonal()))<1.e-8
        for step in (.02,.002,.0002,.00002):
            # Interfere a phase after the gate with the same phase before plus the target.
            diff=(np.exp(1j*step*v)*(W@f)-W@(np.exp(1j*step*(v+t))*f))
            reverse=np.exp(-1j*step*v)*(W@f)-W@(np.exp(-1j*step*(v+t))*f)
            single=np.linalg.norm(diff)**2/step**2
            curvature=(single+np.linalg.norm(reverse)**2/step**2)/2
            if step<.0001:assert abs(curvature-exact)<1.e-6
            result.append(dict(N=N,state=kind,gate=axis,step=step,phase=curvature,one_sided=single,
                               squared=exact,mean=mean,projective=tpm,measured_mean=np.sum(prob*delta),
                               diff=abs(curvature-exact)))
    return result


def records(N):
    p=binom.pmf(np.arange(N+1),N,1/N)
    assert abs(p@np.arange(N+1)-1)<1.e-10
    save("twopay-counts",[dict(count=k,prob=s) for k,s in enumerate(p)])
    a=.005
    b=1-p[1]-.005
    for n in range(1,200):
        cut=int(binom.ppf(.99,n,a))+1
        x=binom.sf(cut-1,n,a)
        y=binom.cdf(cut-1,n,b)
        if max(x,y)<.01:break
    assert max(x,y)<.01
    save("twopay-test",[dict(n=n,misses=cut,alpha=x,beta=y,ideal=a,split=b)])


if __name__=="__main__":
    save("twopay-data",[minimum(2**k,case) for case in ("unit","matched","other","signed","idle","half")
                         for k in range(2,12)])
    save("twopay-phase",[r for n in (8,32,64) for name in ("filled","equal","planar")
                          for r in probe(n,name)])
    records(32)
