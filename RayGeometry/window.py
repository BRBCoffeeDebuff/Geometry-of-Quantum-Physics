"""Finite anchor guarantees and their failure if one takes the weak limit first."""
from math import sqrt,ceil,log1p,log,exp
import numpy as np
from scipy.stats import poisson
from common import save


def bounds(m,eps):
    q=sqrt(eps)
    b=sqrt(q)
    r=b/sqrt(m)
    eta=.95
    false=1e-6
    delta=1-(1-q)*max(0.,1-q-2*eps/q)
    dev=m*delta
    s=sqrt(max(0.,1-dev))
    radius=sqrt(dev*(m-1))
    p=r*r*max(0.,s-radius)**2
    F=max(0.,1-(radius+1-s)**2)
    signal=eta*p
    flagged=signal+false*(1-p)
    return dict(m=m,eps=eps,b=b,r=r,delta=delta,defect=dev,
         distance=radius+1-s,flag=p,ideal=F,valid_signal=signal,
         given_flag=F*signal/flagged,ordinary=exp(-r*r)*r*r,
         attempts=ceil(log(.01)/log1p(-signal)) if signal else "unbounded")


def comparison():
    rows=[]
    grid=[]
    for m in (2,4,8,16):
        for eps in (1.e-4,1.e-6,1.e-8):
            rows.append(bounds(m,eps))
        for eps in np.logspace(-14,-2,241):
            grid.append(bounds(m,eps))
    save("window-data",rows)
    save("window-scan",grid)
    fail=[]
    for eps in (1.e-4,1.e-6,1.e-8):
        d=eps/(1+sqrt(1-eps))
        for r in (d/2,d,2*d,eps**.25/sqrt(2),1.):
            y=max(0.,r-d)
            loss=r*r-y*y
            assert loss<=eps+1e-15
            fail.append(dict(eps=eps,d=d,r=r,ordinary=r*r,mean=y*y,
                    shortfall=loss,one=y*y*exp(-y*y),fraction=y/r))
    save("window-dead",fail)
    eps=1.e-4
    tol=eps/2-1.e-5
    n=ceil(99/tol**2)
    save("window-test",[dict(eps=eps,cut=1-eps/2,tol=tol,bias=1.e-5,n=n,
                              risk=1/(1+n*tol**2),days_at_1MHz=n/1.e6/86400)])


def check():
    # A complex-linear attenuation B with a lossy collective mode. The columns
    # need not be orthogonal. Use direct number sums on bright and weak probes.
    rng=np.random.default_rng(3404001)
    rows=[]
    for m in (2,4,8,16):
        unit=np.exp(1j*np.arange(m)*.71)/sqrt(m)
        for eps in (1.e-4,1.e-6,1.e-8):
            B=np.eye(m)-(1-sqrt(1-m*eps))*np.outer(unit,unit.conj())
            out=bounds(m,eps)
            b=out["b"]
            r=out["r"]
            G=B.conj().T@B
            assert np.max(abs(G.diagonal()-(1-eps)))<1.e-12
            anchor=B*np.exp(-b*b*G.diagonal())[None,:]
            U,_,V=np.linalg.svd(anchor)
            frame=U@V
            z=rng.normal(size=(m,512))+1j*rng.normal(size=(m,512))
            z[:,:128]=z[:,:128].real
            z[:,0]=unit
            z/=np.linalg.norm(z,axis=0)
            y=B@z
            norm2=(abs(y)**2).sum(axis=0)
            fid=abs(np.sum(np.conj(frame@z)*y,axis=0))**2/norm2
            prob=poisson.pmf(1,r*r*norm2)
            flag=.95*prob+1.e-6*(1-prob)
            actual=fid*.95*prob/flag
            assert fid.min()>=out["ideal"]-1.e-10 and prob.min()>=out["flag"]-1.e-10
            assert actual.min()>=out["given_flag"]-1.e-10
            pmf=poisson.pmf(np.arange(32),1-eps)
            mean=np.dot(np.arange(32),pmf)
            assert abs(mean-(1-eps))<1.e-12
            rows.append(dict(m=m,eps=eps,off=abs(G[0,1]),mean=mean,
                      gram=np.linalg.norm(anchor.conj().T@anchor-np.eye(m),2),
                      limit=out["defect"],lowest=prob.min(),fid=fid.min(),reported=actual.min()))
    save("window-check",rows)


if __name__=="__main__":
    comparison()
    check()
