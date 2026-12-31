"""44L. Angular kernels for a classical record. All logarithms internal to the proof are natural."""
from math import cos,log,pi,sin,sqrt
from itertools import product
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize
from scipy.special import betainc,logsumexp,roots_legendre
from common import save

LN2=log(2.)


def radial(d,n):
    t,w=roots_legendre(n)
    v=(1+t)/2
    return (np.sin(pi*v/2) if d==2 else v),w/2


def kernel(d,k):
    j=np.arange(k)
    central=np.cumprod(np.r_[1.,(2*j+1)/(2*j+2)])
    return (pi*central[:-1] if d==2 else 2*central[:-1]/central[1:])


def moment(d,k):
    j=np.arange(k)
    return np.cumprod((2*j+1)/(2*j+d))


def cap(z,k):
    # Raw convolution, zero at the equator, by incomplete beta integrals.
    z=np.asarray(z)
    n=np.arange(k)
    return np.sign(z)*(betainc(.5,n+1,z[...,None]**2)@(1./(2*n+1)))


def bound(d,k,n):
    z,w=radial(d,n)
    v=cap(z,k)
    lz=log(w@np.cosh(v))
    av=kernel(d,k)@moment(d,k)/2
    c=pi if d==2 else 4.
    alt=(w*z)@v*c/2
    full=(av-lz)/LN2
    diag=(av-log(.5*w@np.exp(v)))/LN2
    ideal=(log(2*pi)-1 if d==2 else log(4)-.5)/LN2
    return dict(d=d,k=k,n=n,stat=av,log_z=lz,bits=full,matched=diag,limit=ideal,
                gap=ideal-full,cross=abs(av-alt))


def direct(d,k,z):
    # Integrate in the original coordinates y. No call to the cap formula.
    coef=kernel(d,k)
    def h(u):
        return u*np.polynomial.polynomial.polyval(u*u,coef)
    if d==2:
        return quad(lambda v:h(z*cos(v)+sqrt(1-z*z)*sin(v)),-pi/2,pi/2,
                    epsabs=2e-13,epsrel=2e-13)[0]/(2*pi)
    t,w=roots_legendre(32)
    t=(1+t)/2
    a=2*pi*np.arange(128)/128
    u=z*t[:,None]+np.sqrt((1-z*z)*(1-t*t))[:,None]*np.cos(a)
    return w@h(u).mean(axis=1)/4


def table(m):
    # Uniform 2m input directions, m matched axes. Enumerate all deterministic answers.
    # The log-partition upper envelope gives a convex dual with no cap assumption.
    angles=np.arange(2*m)*pi/m
    b=np.array(list(product((-1.,1.),repeat=m)))
    b=np.column_stack([b,-b])
    t=np.cos(angles)
    # Complementary response at opposite directions, optimize all independent lags.
    shifted=np.stack([np.roll(b,-j,axis=1) for j in range(m)],axis=2)
    # Fix one direction as zero, use cyclic symmetry. Max over all patterns via epigraph.
    target=t[:m]
    def fun(v):return v[-1]-v[:-1]@target
    def con(v):return v[-1]+log(2*m)-logsumexp(shifted@v[:-1],axis=1)
    ans=minimize(fun,np.zeros(m+1),method="SLSQP",constraints=dict(type="ineq",fun=con),
                 bounds=[(-20,20)]*m+[(0,200)],options=dict(ftol=1e-11,maxiter=500))
    v=ans.x[:-1].copy()
    # The zero-lag answer is certain. Increase this multiplier to suppress
    # incompatible patterns after the numerical optimizer becomes nearly flat.
    raw=(v@target-np.max(logsumexp(shifted@v,axis=1))+log(2*m))/LN2
    v[0]+=12
    lower=(v@target-np.max(logsumexp(shifted@v,axis=1))+log(2*m))/LN2
    # MPW Eq. 15 gives the comparison value for the planar configuration.
    x=np.arange(m)-(m-1)/2
    w=sin(pi/(2*m))*np.cos(pi*x/m)
    known=w@np.log2(2*m*w)
    return dict(m=m,patterns=2**m,success=int(ans.success),raw=raw,lower=lower,reference=known,gap=known-lower)


def simulate():
    rng=np.random.default_rng(4412)
    rows=[]
    # Source direction e0, random message in its facing hemisphere. Perturb the density.
    for d in (2,3):
        for n in (2000,20000,200000):
            u=rng.random(n)
            v=rng.random(n)
            for model in ["cosine","uniform","leak"]:
                if d==2:
                    angle=np.arcsin(2*u-1) if model!="uniform" else pi*(u-.5)
                    z,r=np.cos(angle),np.sin(angle)
                else:
                    z=np.sqrt(u) if model!="uniform" else u
                    r=np.sqrt(1-z*z)*np.cos(2*pi*v)
                if model=="leak":
                    sign=np.where(rng.random(n)<.02,-1.,1.)
                    z,r=z*sign,r*sign
                for a in (0.,.4,-.6,1.):
                    hit=(z*a+sqrt(1-a*a)*r>0)
                    rows.append(dict(d=d,n=n,model=model,cosine=a,rate=hit.mean(),
                                target=(1+a)/2,se=hit.std(ddof=1)/sqrt(n)))
    save("bias-sampling",rows)


def shapes():
    rows=[]
    for n in [256,1024,4096]:
        a=2*pi*np.arange(n)/n
        u=np.cos(a)
        h=u*np.polynomial.polynomial.polyval(u*u,kernel(2,8))
        for j in (1,3,5,9):
            mask=(np.cos(j*a+.123)>0)
            assert mask.sum()==n//2
            pot=np.fft.ifft(np.fft.fft(h)*np.fft.fft(mask)).real/n
            rows.append(dict(n=n,frequency=j,log_z=logsumexp(pot)-log(n)))
    save("bias-shapes",rows)


def diagnostic():
    # Rational upper bound on integral of cosh(V) via the first 9 even terms.
    from fractions import Fraction as F
    from math import comb,factorial
    from numpy.polynomial.polynomial import polymul
    v=np.full(16,F(0),dtype=object)
    for j in range(8):
        for i in range(j+1):
            v[2*i+1]+=F((-1)**i*comb(j,i)*comb(2*j,j),4**j*(2*i+1))
    assert sum(v)<F(21,10)
    even=polymul(v,v)
    poly=np.array([F(1)],dtype=object)
    z=F(1)
    for j in range(1,9):
        poly=polymul(poly,even)
        z+=sum(a/(i+1) for i,a in enumerate(poly))/factorial(2*j)
    z+=2*F(21,10)**18/factorial(18)
    assert 2*z<sum(F(1458,1000)**i/factorial(i) for i in range(14))
    s=sum(F(2*j+2,(2*j+1)*(2*j+3)) for j in range(8))
    # K_j / [2(2j+3)] for the uniform sphere.
    assert s>F(1551,1000)
    trials=1200000
    save("bias-test",[dict(upper_z=float(z),null=1.458,target=float(s),n=trials,
         threshold=1.5045,error=np.exp(-2*trials*.0365**2/21**2))])


def main():
    diagnostic()
    data,checks,conv=[],[],[]
    for d in (2,3):
        for k in (1,2,4,8,16,32,64,128,256,512,1024):
            row=bound(d,k,160)
            data.append(row)
            assert row["gap"]>0 and row["cross"]<1e-8
            if k in (2,16,256,1024):
                for n in (8,16,32,64,128):
                    x=bound(d,k,n)
                    x["change"]=abs(x["bits"]-row["bits"])
                    conv.append(x)
            if k<=16:
                for z in (-1.,-.8,-.31,0.,.4,.9,1.):
                    a,b=direct(d,k,z),float(cap(z,k))
                    checks.append(dict(d=d,k=k,z=z,direct=a,formula=b,error=abs(a-b)))
    assert max(r["error"] for r in checks)<1e-8
    save("bias-data",data)
    save("bias-direct",checks)
    save("bias-grid",conv)
    finite=[table(m) for m in range(2,9)]
    assert all(abs(r["gap"])<1e-8 for r in finite)
    save("bias-finite",finite)
    print(finite[-1])
    simulate()
    shapes()
    print(data[-1])


if __name__=="__main__":
    main()
