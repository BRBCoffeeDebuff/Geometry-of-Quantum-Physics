"""30G. Spectral roll-off, at fixed clock and fixed pair of time shifts."""
from math import pi,cos,sin,sqrt,exp
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from bands import readout
from common import save
import roll_cert

SEED=3000701
TOL=1.e-9


def density(x,r=1.,shape="cos"):
    x=np.abs(x)
    if r==0:
        return (x<=.5)*1.
    t=np.clip((x-(1-r)/2)/r,0,1)
    if shape=="cos":
        return np.where(t>=1,0.,np.cos(pi*t/2)**2)
    if shape=="box":
        return 1-t
    raise ValueError(shape)


def cuts(a,r):
    return np.unique(np.r_[0.,(a[:,None]+np.array([-1.,1.])[:,None].T*(1+r)/2).ravel(),
                           (a[:,None]+np.array([-1.,1.])[:,None].T*(1-r)/2).ravel()])


def nodes(a,r,n):
    t,w=np.polynomial.legendre.leggauss(n)
    b=cuts(a,r)
    h=np.diff(b)/2
    return ((b[:-1]+h)[:,None]+h[:,None]*t).ravel(),(h[:,None]*w).ravel()


def integral(a,p,r,shape="cos"):
    # Direct integration of conditional characteristic functions.
    u=p*np.exp(2j*pi*a)
    b=cuts(a,r)
    def loss(x):
        return abs(density(x-a,r,shape)@u)
    val,err=quad(loss,b[0],b[-1],points=b[1:-1],epsabs=1.e-11,epsrel=1.e-11,limit=500)
    return 1-val


def direct(a,p,r,n,shape="cos",erase=False):
    # Form the actual energy columns, complete to a unitary, and count both report ports.
    xx,w=nodes(a,r,n)
    result=np.zeros(3)
    for x,weight in zip(xx,w):
        e=6+x-a
        clock=a-a[0]
        total=6+x+clock[0]-a[0]
        assert total>=5-TOL and np.max(abs(e+clock-total))<TOL
        f=density(x-a,r,shape)*p
        active=f>0
        X=np.sqrt(f[active,None])*np.exp(-2j*pi*np.outer(e[active],[0.,1.]))
        d=len(X)
        if d<2:
            result[2]+=weight*sum(f)
            continue
        U=readout(X,True)
        for i in range(2):
            v=X[:,i]
            rho=np.diag(abs(v)**2) if erase else np.outer(v,v.conj())
            Y=U[:,:d]
            q=np.real(np.diag(Y@rho@Y.conj().T))
            result+=weight/2*np.array([q[d+i],q[d+1-i],sum(q[:d])])
    assert abs(sum(result)-1)<TOL
    if erase:
        assert abs(result[0]-result[1])<TOL
    else:
        assert abs(result[1])<TOL
    return result


def law(W,p=None):
    if p is None:
        return np.array([-W/2,W/2]),np.array([.5,.5])
    return np.array([-W/2,0.,W/2]),np.array([p,1-2*p,p])


def root():
    a=np.array([-.375,0.,.375])
    x,w=nodes(a,1,96)
    z=density(x[:,None]-a)*np.exp(2j*pi*a)
    def deriv(p):
        U=z@np.array([p,1-2*p,p])
        return np.dot(w,((z[:,0]-2*z[:,1]+z[:,2])*U.conj()/abs(U)).real)
    return brentq(deriv,.30516,.30520,xtol=2.e-15)


def experiments(pstar):
    for W in (.25,.50,.75,.57,.90):
        for r in (0.,.25,.50,1.,.12,.80):
            for tag,p in (("pair",None),("three",pstar)):
                for shape in (("cos","box") if r>0 else ("cos",)):
                    a,m=law(W,p)
                    s=integral(a,m,r,shape)
                    old=integral(a,m,0.)
                    assert old-TOL<=s<=old+r*(1-2/pi if shape=="cos" else .5)+TOL
                    c,b,blank=direct(a,m,r,32,shape)
                    if abs(c-s)>1.e-6:
                        # Retain the initial error. Resolve near-zero singular values separately.
                        refined=direct(a,m,r,160,shape)[0]
                    else:
                        refined=c
                    assert abs(refined-s)<1.e-6,(W,r,tag,c,s,refined)
                    yield dict(W=W,r=r,shape=shape,clock=tag,p_endpoint=m[0],occupied=1+r,
                               success=s,flat=old,gain=s-old,direct32=c,wrong32=b,blank32=blank,
                               abs32=abs(s-c),refined=refined,abs_final=abs(refined-s))


def refinement(pstar):
    for W,r in ((.75,1.),(.75,.12),(.90,.50),(.57,.25)):
        a,p=law(W,pstar)
        ans=integral(a,p,r)
        for n in (8,16,32,64,128,256):
            c,b,t=direct(a,p,r,n)
            yield dict(W=W,r=r,n=n,correct=c,wrong=b,blank=t,abs_error=abs(c-ans))


def control(pstar):
    a,p=law(.75,pstar)
    c,b,t=direct(a,p,1.,64,erase=True)
    for desc in ("clock_dephased","signal_bin_dephased"):
        yield dict(control=desc,value=c,wrong=b,blank=t)
    # Fourier overlap of the original and a compressed spectrum at the same time difference.
    for r in (0.,.12,.25,.50,.80,1.):
        for scale in (1.,.9):
            h=(1+r)/2
            b=(1-r)/2
            overlap=2*quad(lambda x:density(x,r)*cos(2*pi*x*scale),0,h,points=[b])[0]
            if scale==1:
                assert abs(overlap)<TOL
            yield dict(control=f"overlap_r{r:g}_scale{scale:g}",value=overlap,wrong="",blank="")
    # Test the flat-band first variation, and its failure with a continuous edge.
    for r in (0.,.25,.50,1.):
        g=integral(a,p,r)
        for d in (.03,.01,.003,.001,.0003,.0001):
            aa=np.array([-.375,-d,d,.375])
            pp=np.array([pstar,.5-pstar,.5-pstar,pstar])
            score=integral(aa,pp,r)
            yield dict(control=f"split_r{r:g}_step{d:g}",value=(score-g)/d,wrong="",blank="")


def clock_mesh(pstar):
    # Keep quadrature order fixed while adding one small new population at finer offsets.
    a,p=law(.75,pstar)
    for r in (.25,1.):
        old=integral(a,p,r)
        for n in (4,8,16,32,64,128,256,512):
            sites=np.linspace(0,.375,n+1)[1:-1]
            x,w=nodes(a,r,192)
            Z=density(x[:,None]-a,r)@(p*np.exp(2j*pi*a))
            g=((np.exp(2j*pi*sites))*(density(sites[:,None]-x,r)@(w*Z.conj()/abs(Z)))).real
            j=np.argmin(g)
            s=sites[j]
            new=integral(np.r_[a,s],np.r_[p*.999,.001],r)
            if r==1:
                assert new<old+TOL
            yield dict(r=r,subdivisions=n,added_energy=s,projection=g[j],loss=1-old,
                       fraction=.001,change=new-old)


def test():
    n,k=16000,7360
    p=4*(1-cos(pi/4))/3+.005
    q=1-(.25+sin(pi/4)/pi)-.005
    assert abs(integral(*law(.5),1.)-(q+.005))<TOL
    size=exp(-2*(k-n*p)**2/(25*n))
    miss=exp(-2*(n*q-k+1)**2/(25*n))
    assert size<=.01 and miss<=.05
    rng=np.random.default_rng(SEED)
    for W in (.25,.5):
        c=integral(*law(W),1.)
        # Example: relabel .001 of all launches from correct to wrong. Mean drops by .005.
        sims=rng.multinomial(n,[c-.001,.001,1-c],size=50000)
        yield dict(W=W,n=n,threshold=k,adverse_bound=p,adverse_design=q,size_upper=size,
                   power_lower=1-miss,example_correct=c-.001,example_wrong=.001,replications=len(sims),
                   example_reject=np.mean(sims[:,0]-4*sims[:,1]>=k))


if __name__=="__main__":
    z=root()
    save("roll-proof",[dict(p=z,**roll_cert.verify())])
    save("roll-data",list(experiments(z)))
    save("roll-check",list(refinement(z)))
    save("roll-control",list(control(z)))
    save("roll-sites",list(clock_mesh(z)))
    save("roll-cost",list(test()))
