"""47D. Two thermal distances from the same real pulse."""
from math import pi,sqrt,exp,log
import numpy as np
from scipy.linalg import expm,svdvals
from scipy.special import roots_legendre,spherical_jn,ndtr
from scipy.integrate import quad
from scipy.stats import binom
from common import save
from softrecord import block


def spectrum(m,a,N,nodes=576,limit=16):
    # Exact vacuum operator plus an exponentially localized correction.
    odd_even=np.arange(m,m+2*N,2)
    u,w=roots_legendre(nodes)
    y=limit*(u+1)/2
    x=y/a
    modes=(np.sqrt(2*odd_even+1)*(-1.)**np.arange(N))[:,None]*spherical_jn(
        odd_even[:,None],x[None,:])
    base=block(m,N)/pi
    def shift(f):
        return base+(modes*((w*limit/2)*f/(pi*y)))@modes.T
    return shift(2/np.expm1(4*y)),shift(-2/(np.exp(4*y)+1))


def timeform(m,a,D):
    # Integrate the full logarithmic kernel against the polynomial autocorrelation.
    x,w=roots_legendre(m+2)
    def corr(r):
        t=(x+1)*(1-r)/2
        coeff=np.eye(m+1)[-1]*sqrt(2*m+1)
        f=lambda z:np.polynomial.legendre.legval(2*z-1,coeff)
        return (1-r)*(w@(f(t)*f(t+r)))
    def kernel(r):
        return -log(np.sinh(pi*r/(2*a)) if D else np.tanh(pi*r/(4*a)))/pi
    return quad(lambda r:kernel(r)*corr(r),0,1,epsabs=1.e-11,
                epsrel=1.e-11,limit=300)[0]


def modes():
    rows=[]
    checks=[]
    for m in (1,2):
        for a in (.025,.1,.5,2.):
            for N in (4,10,20,36):
                D,A=spectrum(m,a,N)
                d,u=np.linalg.eigh(D)
                r,v=np.linalg.eigh(A)
                uu=u[:,-1]
                vv=v[:,-1]
                rows.append(dict(m=m,a=a,N=N,dephase=d[-1],record=r[-1],
                                 alignment=abs(uu@vv),dephase_at_record=vv@D@vv,
                                 record_at_dephase=uu@A@uu,trialD=D[0,0],trialR=A[0,0],
                                 d_limit=d[-1]*a,r_limit=(a-r[-1])*3/a**3))
            for nodes,L in [(144,16),(288,16),(576,16),(576,12)]:
                D1,R1=spectrum(m,a,N,nodes,L)
                err=max(np.linalg.norm(D1-D,2),np.linalg.norm(R1-A,2))
                checks.append(dict(m=m,a=a,nodes=nodes,cut=L,max_change=err,
                                   logD=abs(timeform(m,a,True)-D1[0,0]),
                                   logR=abs(timeform(m,a,False)-R1[0,0])))
            assert max(checks[-2]['logD'],checks[-2]['logR'])<1.e-6
            assert r[-1]<a and d[-1]>=r[-1]
    save("warmstrip-data",rows)
    save("warmstrip-checks",checks)


def oscillator():
    rows=[]
    for x in (.1,.5,2.):
        for n in (12,32,80,192):
            A=np.diag(np.sqrt(np.arange(1,n,dtype=float)),1)
            # Difference between conditional complex displacements equals .8.
            U=expm(.8*(A.T-A))
            p=np.exp(-2*x*np.arange(n))
            p/=p.sum()
            vis=abs(p@np.diag(U))
            root=svdvals(np.sqrt(p[:,None]*p[None,:])*U).sum()
            v=exp(-.32/np.tanh(x))
            f=exp(-.32*np.tanh(x))
            rows.append(dict(x=x,n=n,vis=vis,root=root,exactV=v,exactF=f,
                             error=max(abs(v-vis),abs(f-root)),missing=exp(-2*x*n)))
        assert rows[-1]["error"]<1.e-6
    save('warmstrip-oscillator',rows)


def decisions(p0,p1,h=.002):
    p0,p1=sorted([p0,p1])
    for n in range(1,1000000):
        k=int(binom.ppf(.995,n,p0+h))+1
        a=binom.sf(k-1,n,p0+h)
        b=binom.cdf(k-1,n,p1-h)
        if max(a,b)<=.005:
            return dict(n=n,cut=k,alpha=a,beta=b)
    raise ArithmeticError


def test():
    D,R=spectrum(1,.1,1)
    D=8*D.item()
    R=8*R.item()
    V=exp(-D/2)
    F=exp(-R/2)
    success=ndtr(sqrt(R))
    best=(1+sqrt(1-F**2))/2
    pure=ndtr(sqrt(D))
    # Each consistency test uses the other observable as the proposed equality.
    tests=[]
    for readout,actual,other in [('dark',(1-V)/2,(1-F)/2),
                                 ('score',success,pure)]:
        tests.append(dict(readout=readout,actual=actual,substitution=other,
                          D=D,R=R,visibility=V,root=F,success_upper=best,
                          **decisions(actual,other)))
    save('warmstrip-test',tests)
    rows=[]
    for a in np.geomspace(.01,10,90):
        D,R=spectrum(1,a,1,864)
        D=8*D.item()
        R=8*R.item()
        rows.append(dict(depth=a,visibility=exp(-D/2),root=exp(-R/2),SNR=sqrt(R),
                         homodyne=ndtr(sqrt(R)),upper=(1+sqrt(1-exp(-R)))/2))
    save('warmstrip-scan',rows)


if __name__=="__main__":
    modes()
    oscillator()
    test()
