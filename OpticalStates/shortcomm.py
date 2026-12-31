"""42Z. One chiral edge, a second spurious edge and a fluctuating strength."""
from math import cos,pi,sqrt,exp,log,ceil
from itertools import combinations
import numpy as np
from scipy.linalg import expm
from common import save

TESTS={"single":[(1,1.,0.)],"three":[(1,1.,0.),(2,.7,.31),(5,.4,1.02)]}


def pulse(t,terms):
    return sum(a*np.cos(k*t+p) for k,a,p in terms)


def matrix(m,terms):
    # Negative levels filled. f_{column-row} uses the chiral orientation
    # in which cosine followed by sine has positive commutator.
    X=np.zeros((2*m,2*m),complex)
    for k,a,p in terms:
        if k>=2*m:continue
        u=np.diag(np.ones(2*m-k)*(.5*a*np.exp(1j*p)),k)
        X+=u+u.conj().T
    return X


def kron_check(m,terms,t):
    # Rebuild the smearing by Fourier integration and apply c^+_i c_j
    # in the ordered occupation basis. No determinant or Wick recursion.
    N=512
    v=2*pi*np.arange(N)/N
    x=np.exp(1j*np.outer(np.arange(-m,m),v))
    H=(x*pulse(v,terms))@x.conj().T/N
    b=[sum(1<<i for i in a) for a in combinations(range(2*m),m)]
    ix={val:k for k,val in enumerate(b)}
    full=np.zeros((len(b),len(b)),complex)
    for k,mask in enumerate(b):
        for j in range(2*m):
            if not mask>>j&1:continue
            sub=mask^(1<<j)
            p=(sub% (1<<j)).bit_count()
            for i in range(2*m):
                if sub>>i&1:continue
                q=(sub% (1<<i)).bit_count()
                full[ix[sub|(1<<i)],k]+=H[i,j]*(-1)**(p+q)
    return expm(1j*t*full)[0,0]


def fermion():
    rows=[]
    checks=[]
    alias=[]
    t=1.5
    for name,terms in TESTS.items():
        target=sum(k*a*a/4 for k,a,_ in terms)
        for m in (2,3,4,6,8,12,16,24,32,64):
            X=matrix(m,terms)
            U=expm(1j*t*X)
            phi=np.linalg.det(U[:m,:m])
            exact=exp(-.5*t*t*target)
            for n in (64,256,1024):
                # Wrong order for one edge. This block includes empty levels
                # on both sides of the occupied interval.
                u=np.arange(n)*2*pi/n
                coeff=np.fft.fft(np.exp(1j*t*pulse(u,terms)))/n
                d=np.arange(m)
                wrong=np.linalg.det(coeff[(d[None,:]-d[:,None])%n])
                alias.append(dict(test=name,m=m,n=n,two_edge_real=wrong.real,two_edge_imag=wrong.imag,
                                predicted_limit=exact**2,deviation=abs(wrong-exact**2)))
            rows.append(dict(test=name,m=m,argument=t,variance=np.linalg.norm(X[:m,m:])**2,
                          variance_limit=target,real=phi.real,imag=phi.imag,gaussian=exact,
                          error=abs(phi-exact),wrong_projection=wrong.real,wrong_limit=exact**2))
            if m<=4:
                ind=kron_check(m,terms,t)
                checks.append(dict(test=name,m=m,real=ind.real,imag=ind.imag,error=abs(ind-phi)))
                assert abs(ind-phi)<1.e-10
            if m>=32:assert abs(phi-exact)<1.e-8
    save("shortcomm-data",rows)
    save("shortcomm-direct",checks)
    save("shortcomm-control",alias)


def central():
    rows=[]
    for k in (1,2,5):
        for m in (2,3,4,6,8,12,16,32,64):
            f=matrix(m,[(k,1.,0.)])
            g=matrix(m,[(k,1.,-pi/2)])
            C=(f@g-g@f)/1j
            diag=np.diag(C).real
            mean=sum(diag[:m])
            rows.append(dict(mode=k,m=m,sea=mean,limit=k/2,offdiag=np.linalg.norm(C[:m,m:]),
                        near_fermi=mean-diag[m-1]+diag[m],
                        from_bottom=mean-diag[0]+diag[m],full_ladder=sum(diag)))
            if m>k:assert abs(mean-k/2)<1.e-12
    save("shortcomm-central",rows)


def strength():
    rows=[]
    rng=np.random.default_rng(42126)
    for eta in (.0,.25,.5,.9,1.):
        for b in (1.,2.,3.):
            flat=exp(-.5*b*b)
            scales=1+eta*np.array([-.9,.9])
            mixed=np.mean(np.exp(-.5*b*b*scales))
            margin=(mixed-flat)/2-.005
            n=ceil(2*log(100)/margin**2) if margin>0 else "unresolved"
            rows.append(dict(eta=eta,b=b,flat=flat,mixture=mixed,threshold=.5*(flat+mixed),
                        margin=margin,trials=n,fourth=3*np.mean(scales**2)))
    save("shortcomm-score",rows)
    samples=[]
    for law in ("flat","mixture"):
        for n in (4096,65536,262144):
            spread=np.ones(n) if law=="flat" else np.where(rng.integers(2,size=n),.1,1.9)
            x=np.sqrt(.9*spread)*rng.normal(size=n)+sqrt(.1)*rng.normal(size=n)
            z=np.cos(2*x)
            theory=exp(-2) if law=="flat" else .5*(exp(-2*.19)+exp(-2*1.81))
            se=np.std(z,ddof=1)/sqrt(n)
            samples.append(dict(law=law,n=n,seed=42126,estimate=np.mean(z),theory=theory,
                        se=se,residual_in_se=(np.mean(z)-theory)/se))
    save("shortcomm-sampling",samples)


if __name__=="__main__":
    fermion()
    central()
    strength()
