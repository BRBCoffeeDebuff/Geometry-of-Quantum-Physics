"""One balanced splitter on a family with a hidden positive winding."""
from functools import lru_cache
from math import pi,atan,sqrt,log,ceil
import numpy as np
import mpmath as mp
from scipy.linalg import expm
from scipy.special import gammaln
from scipy.stats import poisson
from regions import save

THETA=atan(.5)
TESTS=[("ratio",2*THETA),("quarter",pi/2),("third",pi/3),("seventh",pi/7)]
CASES=[(1,0.),(3,.25),(5,.25),(5,1.),(9,.25)]
INTENSITY=[.25,1.,2.]


def harmonic(z,k):
    return abs(z)*np.exp(1j*k*np.angle(z))


def activation(mu,t,k,f):
    z=np.sqrt(mu)
    w=z*np.exp(1j*t)
    actual=np.array([z,harmonic(w,k)])
    expected=np.array([harmonic((z+w)/np.sqrt(2),k),harmonic((z-w)/np.sqrt(2),k)])
    return np.sqrt(f)*actual,np.sqrt(f)*expected


def invariant(mu,t,k,f):
    # For odd k and 0 <= t <= pi, the mismatch reduces to one relative angle.
    j=k-(1 if k%4==1 else -1)
    return 8*mu*f*np.sin(j*t/4)**2


def direct(mu,t,k,f):
    a,b=activation(mu,t,k,f)
    H=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2.)
    return np.linalg.norm(H@a-b)**2


@lru_cache(None)
def mixer(n):
    # Ordered basis |n-j,j>. U = rotation(pi/4) after sign change on input 2.
    j=np.arange(1,n+1)
    G=np.diag(np.sqrt(j*(n+1-j)),-1)
    return expm(pi/4*(G-G.T))*((-1.)**np.arange(n+1))


def vector(y,n):
    j=np.arange(n+1)
    return np.exp(-.5*(np.linalg.norm(y)**2+gammaln(j+1)+gammaln(n-j+1)))*y[0]**(n-j)*y[1]**j


def cutoff(mu,t,k,f,N):
    # The fundamental component exactly matches. Propagate the other one in each sector.
    a,b=activation(mu,t,k,f)
    amp=sum(np.vdot(vector(b,n),mixer(n)@vector(a,n)) for n in range(N+1))
    return (1-abs(amp)**2)/2,poisson.sf(N,2*mu*f)


def aliases():
    mp.mp.dps=55
    theta=mp.atan(mp.mpf(1)/2)
    records=[]
    low=1.
    factor=168  # also closes at all three commensurate held-out phases
    # Search only for finite-resolution counterexamples, not optimality.
    for q in range(1,20001):
        y=abs(np.sin(factor*q*THETA/2))
        if y>=low:
            continue
        low=y
        k=1+factor*q
        mismatch=8*mp.sin(factor*q*theta/2)**2
        swap=-mp.expm1(-mismatch)/2
        records.append(dict(q=q,winding=k,angle_error=float(2*mp.asin(mp.sqrt(mismatch/8))),
                            swap_at_one=float(swap),first_weight=0))
    return records


def clock(mu,t,k,f):
    return np.exp(mu*((1-f)*np.expm1(1j*t)+f*np.expm1(1j*k*t)))


def spectrum(mu,k,f,N):
    # Independent convolution of counts of the fundamental and the k mode.
    j=np.arange(N+1)
    a=poisson.pmf(j,mu*(1-f))
    b=np.zeros_like(a)
    b[::k]=poisson.pmf(j[::k]//k,mu*f)
    return np.convolve(a,b)[:N+1]


def main():
    rows=[]
    for mu in INTENSITY:
        for k,f in CASES:
            for name,t in TESTS:
                D=invariant(mu,t,k,f)
                obs=-.5*np.expm1(-D)
                assert abs(direct(mu,t,k,f)-D)<1e-12
                for N in (4,10,16,32):
                    val,tail=cutoff(mu,t,k,f,N)
                    assert abs(val-obs)<tail+1.e-12
                    if N==32:
                        assert abs(val-obs)<1e-8
                    rows.append(dict(mu=mu,winding=k,share=f,phase=name,cut=N,swap=obs,
                                     propagated=val,error=abs(val-obs),tail=tail))
    save("ladder-split",rows)
    aliases_found=aliases()
    save("ladder-alias",aliases_found)
    data,angular=[],[]
    for mu in INTENSITY:
        for k,f in CASES:
            a=spectrum(mu,k,f,144)
            b=poisson.pmf(np.arange(len(a)),mu)
            delta=mu*f if k>1 else 0.
            tv=.5*sum(abs(a-b))
            assert abs(sum(a)-1)<1e-11
            assert tv<=-np.expm1(-delta)+1e-10
            data.append(dict(mu=mu,winding=k,share=f,p0=a[0],p1=a[1],p2=a[2],p3=a[3],p5=a[5],
                             inferred=-log(a[0])-a[1]/a[0],tv=tv,upper=-np.expm1(-delta)))
            for n in [4,8,16,32,64,128,256]:
                t=np.arange(n)*2*pi/n
                F=np.fft.fft(clock(mu,t,k,f)).real/n
                assert abs(F[1]-sum(a[1::n]))<1e-10
                angular.append(dict(mu=mu,winding=k,share=f,grid=n,measured_first=F[1],
                                    true_first=a[1],error=abs(F[1]-a[1])))
    save("ladder-weights",data)
    save("ladder-grid",angular)
    w=.015
    print("Hoeffding planned launches, vacuum and signed outcome",
          ceil(log(4/.05)/(2*w*w)),ceil(2*log(4/.05)/w**2))


if __name__=="__main__":
    main()
