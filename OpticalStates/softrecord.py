"""47B. A time supported coherent record with one or more canceled moments."""
from math import pi,exp,ceil,log
from fractions import Fraction as F
import numpy as np
from scipy.linalg import eigh,matmul_toeplitz
from scipy.sparse.linalg import LinearOperator,eigsh
from scipy.special import spherical_jn
from scipy.stats import binom
from common import save


def block(m,n):
    # pi times the interval operator restricted to parity m.
    i=np.arange(m,m+2*n,2)[:,None]
    j=i.T
    return 2*np.sqrt((2*i+1.)*(2*j+1.))/((i+j)*(i+j+2)*(1-(i-j)**2))


def cells(m,n):
    # Orthonormal cell indicators, integrate -log|x-y| twice.
    x=np.arange(n+1)/n
    F0=x*x*(.75-.5*np.log(np.where(x>0,x,1.)))
    col=n*np.r_[2*F0[1],np.diff(F0,2)]/pi
    Q=np.linalg.qr(np.diff(x[:,None]**np.arange(1,m+1),axis=0))[0]
    def proj(v):
        return v-Q@(Q.T@v)
    def action(v):
        return proj(matmul_toeplitz(col,proj(v)))
    v=np.random.default_rng(4702).normal(size=n)
    return eigsh(LinearOperator((n,n),matvec=action,dtype=float),
                 k=1,which='LA',tol=1.e-12,v0=v,return_eigenvectors=False)[0]


def certificate(m):
    # Rational trial coordinates r_i with v_i = sqrt(2i+1) r_i in
    # orthonormal shifted Legendre basis. No computed eigenvalue is trusted.
    ns=list(range(m,m+40,2))
    _,U=eigh(block(m,len(ns)))
    r={i:F(round(x/np.sqrt(2*i+1)*10**14),10**14) for i,x in zip(ns,U[:,-1])}
    norm=sum((2*i+1)*x*x for i,x in r.items())
    def y(i):
        return sum(F(2*(2*j+1),(i+j)*(i+j+2)*(1-(i-j)**2))*x for j,x in r.items())
    mu=sum((2*i+1)*x*y(i) for i,x in r.items())/norm
    stop=512
    var=sum((2*i+1)*(y(i)-mu*r.get(i,0))**2 for i in range(m,stop,2))/norm
    var+=F(400,(stop-1)**5)
    l=m+2
    beta=max(F(1,l)+F(1,2*(l+1)),F(1,l+1)+F(1,l+2))
    assert mu>beta
    upper=mu+var/(mu-beta)
    atan=lambda x,n:sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(n+1))
    plo=16*atan(F(1,5),11)-4*atan(F(1,239),4)
    phi=16*atan(F(1,5),12)-4*atan(F(1,239),5)
    scale=10**9
    low=(scale*mu/phi).__floor__()
    high=ceil(scale*upper/plo)
    assert high-low<=10
    return dict(m=m,scaled_lower=low,scaled_upper=high,scale=scale,
                rayleigh=float(mu),variance_cap=float(var),other_cap=float(beta))


def spectral():
    rows=[]
    controls=[]
    cert=[]
    modes=[]
    expected=[2.0061,3.4533,5.1253,6.6286,8.2600]
    for m in (1,2,3):
        ref=certificate(m)
        cert.append(ref)
        for n in (4,8,16,32,64,128):
            w,V=eigh(block(m,n))
            v=V[:,-1]
            d=np.arange(m,m+2*n,2)
            end=abs(np.sqrt(2*d+1)@v)
            val=w[-1]/pi
            z=cells(m,16*n)
            rows.append(dict(m=m,terms=n,cells=16*n,legendre=val,
                             grid=z,error=abs(z-val),end=end))
        assert abs(val-z)<1.e-5 and ref["scaled_lower"]<=val*ref['scale']<=ref["scaled_upper"]
        for j in range(5):
            modes.append(dict(m=m,index=j+1,parity=m%2,value=w[-j-1]/pi,
                              end=abs(np.sqrt(2*d+1)@V[:,-1-j])))
        for cutoff in (32,128,512,2048):
            x=np.linspace(0,cutoff,16*cutoff+1)
            y=x[1:]
            integrand=np.r_[0.,(2*m+1)*spherical_jn(m,y)**2/y/pi]
            from scipy.integrate import simpson
            approx=simpson(integrand,x=x)
            trial=(2*m+1)/(2*m*(m+1)*pi)
            controls.append(dict(m=m,limit=cutoff,estimated=approx,trial=trial,
                                 discrepancy=trial-approx))
        assert abs(trial-approx)<1.e-5
    both=sorted([v['value'] for v in modes if v['m'] in (1,2)],reverse=True)
    for i,e in enumerate(expected):
        assert abs(.5/both[i]-e)<5.1e-5
    save('softrecord-data',rows)
    save('softrecord-proof',cert)
    save('softrecord-modes',modes)
    save('softrecord-fourier',controls)


def trial():
    p=lambda c:(1-exp(-4*c))/2
    A=.75/pi
    B=5/(12*pi)
    diff=p(A)-p(B)
    h=.002
    for n in range(1,100000):
        k=ceil(n*(p(A)+p(B))/2)
        if binom.sf(k-1,n,p(B)+h)<=.01 and binom.cdf(k-1,n,p(A)-h)<=.01:
            break
    else:
        raise ArithmeticError
    # Two independent samples, bounded difference statistic, Hoeffding.
    N=ceil(log(100)/(diff/2-2*h)**2)
    save('softrecord-test',[dict(linear=p(A),quadratic=p(B),difference=diff,
         midpoint=diff/2,bias=h,per_shape=N,known_n=n,known_cut=k)])
    from scipy.integrate import quad
    rows=[]
    for x in (1.,.1,.01,.001,.0001,.00001):
        for m in (0,1,2):
            f=lambda t:(2*m+1)*spherical_jn(m,t)**2/(t*pi)
            val=quad(f,x,1.,epsabs=1.e-12)[0]
            rows.append(dict(lower=x,order=m,band=val,logterm=-log(x)/pi if m==0 else 0))
    save('softrecord-band',rows)
    # Signed step, computed by a separate cell action. Divergent constant
    # history has no such finite mean-zero quadratic form.
    x=np.arange(513)/512
    prim=x*x*(.75-.5*np.log(np.where(x>0,x,1.)))
    col=512*np.r_[2*prim[1],np.diff(prim,2)]/pi
    v=np.r_[np.ones(256),-np.ones(256)]/np.sqrt(512)
    val=v@matmul_toeplitz(col,v)
    assert abs(val-log(2)/pi)<1.e-10
    off=-v@matmul_toeplitz(col,v)
    assert abs(off+val)<1.e-12
    save('softrecord-step',[dict(step=val,analytic=log(2)/pi,
                                 same=val+2*off+val,opposite=2*val-2*off)])


if __name__=="__main__":
    spectral()
    trial()
