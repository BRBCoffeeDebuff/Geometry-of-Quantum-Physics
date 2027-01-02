"""51E. A finite penalty for the wrong semicircle."""
from math import pi,sqrt,erf
import numpy as np
from scipy.linalg import eigh
from scipy.special import roots_legendre,zeta
from common import save

A=7*zeta(3)/(4*pi*pi)


def step(n):
    return .5*np.sinc(n/2)*(-1.)**n


def matrices(N):
    # Orthonormal real basis 1, sqrt(2) cos(j theta).
    j=np.arange(N+1)
    W=step(j[:,None]-j[None,:])+step(j[:,None]+j[None,:])
    W[0,:]/=sqrt(2)
    W[:,0]/=sqrt(2)
    Q=W-W@W
    u,w=roots_legendre(3*N+48)
    S=np.cos(np.outer(pi+pi*u/2,j))*sqrt(2)
    S[:,0]=1.
    return j,W,Q,S,w


def solve(M,t):
    j,W,Q,S,w=M
    N=j[-1]
    H=np.diag(j)+t*W
    val,V=eigh(H,subset_by_index=[0,0])
    c=V[:,0]
    B=j@(c*c)
    P=c@W@c
    direct=w@(S@c)**2/4
    assert abs(direct-P)<1.e-8 and abs(B+t*P-val[0])<1.e-9
    # Schur complement accounts for all omitted frequencies.
    low=eigh(H-t*t*Q/(N+1-val[0]),subset_by_index=[0,0],eigvals_only=True)[0]
    error=max(0.,(low-B)/t)
    assert error<=P+1.e-10
    return dict(N=N,t=t,B=B,upper=P,lower=error,gap=P-error,integral=direct,
                discrepancy=abs(direct-P),lambda_low=low,lambda_high=val[0],
                charged=.5-sqrt(2)*B/pi,heterodyne=(1-erf(sqrt(B)))/2,
                leading=.5-2*sqrt(A*B))


def main():
    penalties=[.02,.05,.1,.25,.5,1.,2.,4.,8.,16.,32.,64.]
    rows=[]
    for n in [32,96,256]:
        M=matrices(n)
        rows.extend(solve(M,t) for t in penalties)
    save("softprice-checks",rows)
    for i in range(len(penalties)):
        q=rows[i::len(penalties)]
        assert max(a["lambda_low"] for a in q)<min(.657942328262,min(a["lambda_high"] for a in q))+1.e-10
    data=[solve(M,t) for t in np.geomspace(.02,64,100)]
    save("softprice-data",data)
    trial=[]
    for n in [1,2,3,4,10,50,200,1000]:
        # Independent sampling of a three-sector one-photon canonical phase density.
        t=2*pi*(np.arange(4*n)+.5)/(4*n)
        p=abs(1/sqrt(2)+.5*np.exp(1j*t)+.5*np.exp(-1j*t))**2
        assert abs(p.mean()-1)<1.e-10
        trial.append(dict(points=len(t),error=p[np.cos(t)<0].sum()/len(t),limit=.5-sqrt(2)/pi))
    save("softprice-clock",trial)
    print(max(q["gap"] for q in rows if q["N"]==256),max(q["discrepancy"] for q in rows),rows[-1])


if __name__=="__main__":
    main()
