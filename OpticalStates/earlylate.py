"""47X. A single delay and a finite observation interval."""
from math import sqrt,pi,log
import numpy as np
from scipy.linalg import solve_banded
from scipy.special import log_ndtr
from scipy.stats import binom
from common import save
from lostdial import binary,propagation


def device(l,r,gap=()):
    # Explicit two balanced mixers, one arm delayed, two output ports.
    J=np.arange(-l,r+1)
    m=len(J)
    I=np.eye(m)
    shift=np.eye(m,k=-1)
    U=np.block([[I,I],[I,-I]])/sqrt(2)
    paths=np.block([[I,0*I],[0*I,shift]])
    arms=(U@paths@U)[1:m]
    keep=~np.isin(J[1:],gap)
    C,D=arms[keep,:m],arms[keep,m:]
    y=C[:,l]
    assert np.max(abs(C@C.T+D@D.T-np.eye(len(y))))<1.e-10
    assert not np.any(abs(y[J[1:][keep]<0])>1.e-12)
    return C,D,y


def windows():
    rows=[]
    tests=[]
    for l,r in [(3,3),(1,5),(2,7),(7,2),(16,16),(1,32),(1,128),(1,256)]:
        for gap in [(),(-1,2)]:
            C,D,y=device(l,r,gap)
            v=np.linalg.lstsq(D,y,rcond=None)[0]
            least=v@v
            inv=y@np.linalg.solve(np.eye(len(y))-C@C.T,y)
            exact=l+r-(r-l)**2/(l+r+1) if not gap else 2.
            assert max(abs(least-exact),abs(inv-exact))<1.e-7
            rows.append(dict(l=l,r=r,gap=int(bool(gap)),exact=exact,least=least,green=inv,
                             pre=np.linalg.norm(y[:max(0,l-1-len([j for j in gap if -l<j<0]))]),
                             collected=y@y))
            if not gap and l+r==6:
                n=16
                u=np.linalg.solve(np.eye(6)+n*(D@D.T),y)
                u/=np.linalg.norm(u)
                t=np.linalg.norm(C.T@u)**2
                raw=.6*sqrt(2/t)*(u@y)
                eff,cerr,_=propagation(raw,t,n)
                A=.36*(n+1)*(u@y)**2/(1+n*np.linalg.norm(D.T@u)**2)
                assert abs(A-eff**2/2)+cerr<1.e-7
                tests.append(dict(l=l,r=r,n=n,eff=A,ideal=.36*exact,error=binary(eff)))
    save("earlylate-data",rows)
    save("earlylate-case",tests)
    a,b=tests[0]["error"]+.002,tests[1]["error"]-.002
    assert a<b
    for N in range(1,100000):
        cut=int(binom.ppf(.99,N,a))+1
        err1=binom.sf(cut-1,N,a)
        err2=binom.cdf(cut-1,N,b)
        if max(err1,err2)<.01:
            break
    assert max(err1,err2)<.01
    save("earlylate-test",[dict(bias=.002,N=N,cut=cut,alpha=err1,beta=err2)])


def budgets():
    checks=[]
    for n in (64,256,1024,4096):
        b=(sqrt(n)+sqrt(n+1))**2
        for h in [2**j for j in range(14)]:
            # K for a squeezed probe by a tridiagonal inverse.
            off=-np.ones(2*h)*(b-1)/4
            diag=np.full(2*h,1+(b-1)/2)
            y=np.zeros(2*h)
            y[h-1:h+1]=.5
            K=b*(y@solve_banded((1,1),np.stack([off,diag,off]),y))
            assert K<=min(2*h,b/(1+sqrt(b)))+1.e-7
            m=min(h,int(n/(2*pi**2)))
            z=sqrt(8*m*(m+1)*(2*m+1)/6-2*m)
            margin=(2*m-z*pi/(2*sqrt(n)))/sqrt(2*m)
            assert margin>=sqrt(m/2)-1.e-10
            checks.append(dict(n=n,h=h,block=m,compactlog=log_ndtr(-margin),
                               gausslog=log_ndtr(-sqrt(K)),K=K,gauss_cap=b/(1+sqrt(b)),
                               duration_cap=2*h))
    save("earlylate-rate",checks)
    save("earlylate-span",[dict(l=l,r=M-l,bins=M,R=M-(M-2*l)**2/(M+1))
                           for M in (6,12,24) for l in range(1,M)])


if __name__=="__main__":
    windows()
    budgets()
