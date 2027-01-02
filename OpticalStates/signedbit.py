"""52P. Exact finite certificate and independent rotation experiment."""
from fractions import Fraction as F
from math import comb, cos, isqrt, pi, sqrt
import numpy as np
from scipy.linalg import expm
from scipy.special import eval_jacobi
from scipy.stats import binom
from common import save


def legendre():
    # Exact intervals via the polynomial in (1+x)/2 on [.749,.751].
    a,b=F(749,1000),F(751,1000)
    out=[]
    extra=0
    base=F(267,1000)
    for l in range(10):
        u=[F((-1)**(l-i)*comb(l,i)) for i in range(l+1)]
        def split(row,z):
            left,right=[],[]
            while row:
                left.append(row[0])
                right.append(row[-1])
                row=[x+(y-x)*z for x,y in zip(row,row[1:])]
            return left,right[::-1]
        r=split(split(u,b)[0],a/b)[1]
        upper={0:F(1),1:F(502,1000),6:F(33,100)}.get(l,base)
        assert max(r)<=upper
        extra+=(2*l+1)*(upper-base)
        out.append(dict(degree=l,low=float(min(r)),high=float(max(r)),cap=float(upper)))
    assert 4/(F(314,100)*21*F(86,100)) < base**2
    assert base+extra/51 < F(9,16)**2
    print("large N squared",float(base+extra/51))
    return out


def exact(N,n):
    k=(N-abs(n))//2
    # d = sqrt(3)^N / 2^N times a rational sum
    s=sum(F((-1)**l*comb(k,l)*comb(N-k,l),3**l) for l in range(k+1))
    scale=10**16
    a=isqrt(3**N*scale**2)
    lo,hi=sorted(s*F(x,scale*2**N) for x in (a,a+1))
    c=F([2,1,-1,-2,-1,1][(n-2)%6],2)
    score=max(lo*c,hi*c)
    upper=score+F(116*N,100000)+F(2*(abs(n)+1),1000)*max(abs(lo),abs(hi))
    if (N,n) in [(2,2),(4,-4)]:
        upper=F(751,1000)**(N//2)
    else:
        assert upper<F(9,16),(N,n,upper)
    return dict(N=N,n=n,d=float(lo),score=float(score),upper=float(upper))


def propagate(N,t,theta,phi):
    k=np.arange(1,N+1)
    A=np.diag(np.sqrt(k*(N+1-k)),1)
    U=expm((A-A.T)*np.arccos(sqrt(t)))
    n=N-2*np.arange(N+1)
    # Sector-specific determinant factor for each candidate empty-path input
    U=U*np.exp(1j*(theta*n+phi))[None,:]
    P=np.sum(abs(np.eye(N+1)+U)**2,axis=0)/4
    d=t**(np.abs(n)/2)*eval_jacobi((N-np.abs(n))//2,0,np.abs(n),2*t-1)
    pred=(1+d*np.cos(theta*n+phi))/2
    err=np.max(abs(P-pred))
    assert err<1.e-9
    if N<50:
        for m,q in zip(n,P):
            assert 2*q-1<=exact(N,int(m))["upper"]+1.e-10
    return dict(N=N,t=t,theta=theta,phi=phi,largest=float(max(P)),error=float(err))


def main():
    save("signedbit-legendre",legendre())
    data=[exact(N,n) for N in range(50) for n in range(-N,N+1,2)]
    save("signedbit-data",data)
    checks=[propagate(N,t,pi/3+u,-2*pi/3+v) for N in [*range(61),101,180]
            for t,u,v in [(.75,0,0),(.749,.002,-.002),(.751,-.002,-.002),(.75034,.0012,-.0007)]]
    save("signedbit-tests",checks)
    stress=[]
    for n,b in [(2,0),(-2,0),(-4,0),(8,0),(0,-2),(0,2),(8,6)]:
        N=abs(n-b)
        d=.75**(N/2)
        stress.append(dict(first=n,second=b,ideal=(1+d*cos((n-2)*pi/3))/2,
                           flipped=(1+d*cos((-n-2)*pi/3))/2,
                           idle_all=1.,idle_mixer=(1+cos((n-2)*pi/3))/2))
    save("signedbit-controls",stress)
    null=(1+.9*.751+.1*.751**2)/2+.0005
    alt=(1+.998*.749*cos(.006))/2-.0005
    M=150000
    c=int(binom.isf(.025,M,null))+1
    design=dict(launches=M,threshold=c,null=null,size=binom.sf(c-1,M,null),
                alternative=alt,power=binom.sf(c-1,M,alt))
    save("signedbit-power",[design])
    print(design,max(a["error"] for a in checks))
    print(max(a["upper"] for a in data if (a["N"],a["n"]) not in [(2,2),(4,-4)]))


if __name__=="__main__":
    main()
