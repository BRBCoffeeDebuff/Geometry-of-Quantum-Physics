"""47S. Additive meter, finite blocks, and resolution versus exact names."""
from math import sqrt
import numpy as np
from scipy.special import ndtr
from scipy.linalg import eigh_tridiagonal
from scipy.stats import binom
from common import read,save


def position(d,s,k,R,N):
    x=np.arange(1-N,N)*R/N
    w=(ndtr((x-d/2)/s)+ndtr((-x-d/2)/s))/2
    diag=2*(N/R)**2+x*x+k*w
    off=-np.full(len(x)-1,(N/R)**2)
    _,u=eigh_tridiagonal(diag,off,select='i',select_range=(0,0))
    return x,u[:,0]**2


def matrix(d,s,x,mass,M):
    # Directly integrate the discrimination probabilities, including both open ends.
    y=(np.arange(M-1)+.5)*d
    out=[]
    for j in range(M):
        cdf=ndtr((y[:,None]-j*d-x)/s)@mass
        out.append(np.diff(np.r_[0.,cdf,1.]))
    Q=np.array(out)
    assert np.allclose(Q.sum(axis=1),1.,rtol=0,atol=1.e-12) and Q.min()>-1.e-12
    return Q


def blocks():
    rows=[]
    conf=[]
    for r in read("softmeter-data"):
        j=int(r["case"])
        if j not in (0,3,4):
            continue
        d,s,k,e,g=[float(r[a]) for a in ["d","sd","k","opt","squeezed"]]
        for R,N in [(3,3072),(5,5120),(7,448),(7,1792),(7,7168)]:
            x,m=position(d,s,k,R,N)
            for M in (2,3,8,17):
                Q=matrix(d,s,x,m,M)
                analytic=2*(1-1/M)*e
                direct=1-np.trace(Q)/M
                rows.append(dict(case=j,R=R,N=N,M=M,reference=analytic,calculated=direct,
                                 diff=abs(direct-analytic),worst=1-np.diag(Q).min(),
                                 unlimited=2*e,squeezed=2*(1-1/M)*g,meanwork=d*d*(M-1)*(2*M-1)/12))
                if N==7168:
                    assert abs(direct-analytic)<1.e-6
                    if j==0 and M==8:
                        for i,row in enumerate(Q):
                            conf.append(dict(sent=i,**{"out"+str(t):max(0.,q) for t,q in enumerate(row)}))
    save("alltotals-data",rows)
    save("alltotals-matrix",conf)


def sums():
    pairs=[]
    a,b=1,1
    for t in range(10):
        # Pell convergents. Compute the small difference without subtracting large floats.
        assert abs(a*a-2*b*b)==1
        step=1/(a+b*sqrt(2.))
        M=10
        for j in range(M):
            total=(M-1-j)*a+j*b*sqrt(2.)
            pairs.append(dict(index=t,j=j,a=a,b=b,total=total,step=step,work=total*total/2,
                              ceiling=1-2*(1-1/M)*ndtr(-step/.4)))
        a,b=a+2*b,a+b
    save("alltotals-pairs",pairs)
    # Known preparation offset given as a free oracle. Bound gap above and noise below.
    a=1-1.8*ndtr(-.030/(2*.199))+.002
    b=.99-.002
    for n in range(1,1000):
        cut=int(binom.ppf(.99,n,a))+1
        alpha=binom.sf(cut-1,n,a)
        beta=binom.cdf(cut-1,n,b)
        if max(alpha,beta)<.01:
            break
    assert max(alpha,beta)<.01
    save("alltotals-test",[dict(gapmax=.03,sdmin=.199,bias=.002,null=a,alt=b,
                                 n=n,cut=cut,alpha=alpha,beta=beta)])
    v=.5/(sqrt(1+.7984598320321)+sqrt(.7984598320321))**2
    save("alltotals-tolerance",[dict(tolerance=w,success=1-2*ndtr(-w/sqrt(v+.04)))
                                 for w in np.linspace(0.,2.,101)])


if __name__=="__main__":
    blocks()
    sums()
