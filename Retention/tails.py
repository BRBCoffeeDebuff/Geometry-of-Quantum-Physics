"""Delay interferometry when the incident field is not of compact duration."""
from math import ceil, exp, sqrt, log, pi, sin
import numpy as np
from scipy.optimize import brentq, minimize
from scipy.linalg import eigh
from common import save

SEED = 3103001


def ground(n,L,gamma):
    # Eliminate exterior sites. The nearest site comes last in this recursion.
    if np.isinf(gamma):
        factors=[0.]*L
        t=.25
    else:
        t=0.
        factors=[]
        for _ in range(L):
            a=gamma+t
            factors.append(1/(1+4*a))
            t=a/(1+4*a)
    grad=np.diff(np.eye(n),axis=0)
    A=grad.T@grad/4
    A[0,0]+=t
    A[-1,-1]+=t
    values,V=eigh(A)
    u=abs(V[:,0])
    fall=np.cumprod(factors[::-1])
    x=np.r_[fall[::-1]*u[0],u,u[-1]*fall]
    B=(u[0]**2+u[-1]**2)*np.dot(fall,fall)
    Y=np.sum(np.diff(x)**2)/4
    if np.isfinite(gamma):
        assert abs(Y+gamma*B-values[0])<1e-9
    return max(0.,values[0]),B,Y,x


def sharp(n,L,rho):
    if rho>=2*L/n:
        g=0.
    elif rho==0.:
        g=np.inf
    else:
        top=1.
        while ground(n,L,top)[1]>rho:
            top*=2
        g=brentq(lambda q:ground(n,L,q)[1]-rho,0.,top,xtol=2e-15)
    k,B,Y,x=ground(n,L,g)
    if rho==0.:
        assert abs(Y-sin(pi/(2*n+2))**2)<1e-9
    assert abs(B-min(rho,2*L/n))<1e-8
    return g,k,B,Y,x


def primal(n,L,rho):
    # Independent direct search in all (real) amplitudes, starting flat in
    # the middle and with no exterior amplitude. Real suffices by | |x|-|y| | <= |x-y|.
    m=n+2*L if rho else n
    c=np.r_[np.zeros(L),np.ones(n),np.zeros(L)] if rho else np.ones(n)
    delta=np.diff(np.eye(m) if rho else np.pad(np.eye(m),((1,1),(0,0))),axis=0)
    H=delta.T@delta/4
    con=[dict(type="eq",fun=lambda z:c@(z*z)-1.,jac=lambda z:2*c*z)]
    if rho:
        con.append(dict(type="ineq",fun=lambda z:rho-(1-c)@(z*z),
                        jac=lambda z:-2*(1-c)*z))
    sol=minimize(lambda z:z@H@z,c/sqrt(n),jac=lambda z:2*H@z,
                 method="SLSQP",constraints=con,options={"ftol":1e-10,"maxiter":800})
    assert sol.success and abs(c@(sol.x**2)-1)<1e-8 and (1-c)@(sol.x**2)<rho+1e-8, (n,L,rho,sol.message,sol.fun,(1-c)@(sol.x**2)-rho)
    return sol.fun


def network(x,w,L,k,phase,spare=None,shift=0.):
    # Cells start L+2 delays before nominal launch. Pad on both sides.
    t=(np.arange(len(x))+.5)/k-(L+2)
    P=abs(x)**2
    C=P[(0<=t)&(t<w)].sum()
    A=P[(-L<=t)&(t<0)].sum()
    B=P[(w<=t)&(t<w+L)].sum()
    if spare is None:
        spare=np.zeros_like(x)
    direct=(x-spare)/sqrt(2)
    long=(x+spare)*np.exp(1j*phase)/sqrt(2)
    delayed=np.pad(long,(k,0))[:len(x)]
    minus=(direct-delayed)/sqrt(2)
    plus=(direct+delayed)/sqrt(2)
    assert abs(sum(abs(plus)**2+abs(minus)**2)-sum(P+abs(spare)**2))<1e-8
    mask=(t>=1-L+shift)&(t<w+L+shift)
    return C,A,B,sum(abs(minus[mask])**2)


def chain(z,w,L,k,phi):
    n=ceil(w)
    frames=n+2*L+4
    length=round((w-n+1)*k)
    assert abs(length-(w-n+1)*k)<1e-10
    x=np.zeros((frames,k),complex)
    x[2:-2,:length]=(z*np.exp(1j*phi*np.arange(len(z))))[:,None]/sqrt(length)
    return x.ravel()


def suite():
    rng=np.random.default_rng(SEED+1)
    rows=[]
    err_rows=[]
    for w in (.5,1.,2.,3.,3.5,5.,8.,16.,4.125):
        n=ceil(w)
        for L in (1,2,4,3):
            for r in (0.,.01,.10,.25,.5,1.,2.,.073):
                g,k,B,Y,z=sharp(n,L,r)
                v=primal(n,L,r)
                assert abs(v-Y)<1e-6
                err=[]
                for cells in (8,48):
                    phi=1.13 if w==4.125 else .531
                    x=chain(z,w,L,cells,phi)
                    c,l,b,y=network(x,w,L,cells,phi)
                    err.append(max(abs(c-1),abs(l+b-B),abs(y-Y)))
                assert max(err)<1e-8
                rows.append(dict(W=w,L=L,rho=r,zero=2*L/n,gamma=g,k=k,used=B,
                                 lower=Y,direct=v,difference=abs(Y-v),coarse=err[0],fine=err[1]))
            for g in (0.,.001,.03,.25,.5,2.,10.):
                k,B,Y,z=ground(n,L,g)
                m=n+2*L
                H=np.diff(np.eye(m),axis=0)
                I=np.r_[np.zeros(L),np.ones(n),np.zeros(L)]
                cert=H.T@H/4+np.diag(g*(1-I)-k*I)
                mineig=np.linalg.eigvalsh(cert)[0]
                assert abs(mineig)<1e-8
                # Random complex input, including additional distant energy.
                j=(m+4)*16
                x=rng.normal(size=j)+1j*rng.normal(size=j)
                x[-16:]=0.
                x/=np.linalg.norm(x)
                c,l,b,y=network(x,w,L,16,.14)
                assert y+g*(l+b)>=k*c-1e-8
                err_rows.append(dict(W=w,L=L,gamma=g,k=k,min_eig=mineig,
                                     random_slack=y+g*(l+b)-k*c))
    save("tails-data",rows)
    save("tails-dual",err_rows)


def broken():
    rows=[]
    w,L,h=3,1,16
    for tag in ("valid","missing-right","missing-left","late-first-try","one-delay-late","occupied-spare"):
        g=.5
        k,B,Y,z=ground(3,L,g)
        if tag in ("missing-right","late-first-try"):
            z=np.r_[0.,np.sin(np.arange(1,4)*pi/7)]
            z=np.r_[z,z[-1]]
            z/=np.linalg.norm(z[1:-1])
        if tag=="missing-left":
            z=np.sin(np.arange(1,4)*pi/7)
            z=np.r_[z,z[-1]][::-1]
            z=np.r_[z,0.]
            z/=np.linalg.norm(z[1:-1])
        if tag=="one-delay-late":
            v=np.sin(np.arange(3,0,-1)*pi/7)
            z=np.r_[0.,v/np.linalg.norm(v),0.]
        x=chain(z,w,L,h,0.)
        spare=None
        if tag=="occupied-spare":
            # Interfere two matched wave packets, both arriving in slot 2.
            x=chain(np.array([0.,.5,.5,0.,0.]),w,L,h,0.)
            spare=chain(np.array([0.,.5,-.5,0.,0.]),w,L,h,0.)
        c,l,b,y=network(x,w,L,h,0.,spare,shift=float(tag in ("one-delay-late","late-first-try")))
        Bobs=(l if tag!="missing-left" else 0)+(b if tag!="missing-right" else 0)
        slack=y+g*Bobs-k*c
        rows.append(dict(case=tag,C=c,left=l,right=b,Bobs=Bobs,Y=y,slack=slack))
        if tag not in ("valid","late-first-try"):
            assert slack<-.001, (tag,slack)
    save("tails-controls",rows)


def forecast():
    n=65536
    k=ground(3,1,.5)[0]
    cut=.045
    bias=.003
    null=.6*k
    x=chain(np.r_[0.,.5,1/sqrt(2),.5,0.]*sqrt(.2),3.,1,16,0.)
    c,l,b,y=network(x,3.,1,16,0.)
    assert abs(c-.2)<1e-9 and abs(y-.2*sin(pi/8)**2)<1e-9 and l+b==0
    size=exp(-2*n*((null-bias-cut)/1.5)**2)
    miss=exp(-2*n*((cut-bias-y)/1.5)**2)
    assert null>cut+bias and cut>y+bias and size<.005 and miss<.05
    save("tails-test",[dict(n=n,k=k,null=null,forecast=y,cut=cut,bias=bias,size=size,miss=miss)])
    rng=np.random.default_rng(SEED)
    sample=[]
    for m in (n,4*n):
        for tag,z,amount in [("target",np.r_[0.,.5,1/sqrt(2),.5,0.],.20),
                             ("null",ground(3,1,.5)[3],.60),
                             ("zero-Y",np.ones(5)/sqrt(3),.60)]:
            x=chain(z*sqrt(amount),3.,1,16,0.)
            assert np.linalg.norm(x)**2<=1+1e-10
            C,A,B,Y=network(x,3.,1,16,0.)
            gate=rng.random(m)<2/3
            YB=np.where(gate,Y,A+B)
            # Analog pulse and an ideal photon setting on the same randomized menu.
            for mode,val in (("field",1.5*YB),("photon",1.5*(rng.random(m)<YB))):
                expct=Y+.5*(A+B)
                rad=1.5*sqrt(log(24/.01)/(2*m))
                assert abs(val.mean()-expct)<rad
                sample.append(dict(case=tag,read=mode,n=m,gate=gate.sum(),C=C,B=A+B,Y=Y,
                                   expected=expct,mean=val.mean(),radius=rad))
    save("tails-sample",sample)


if __name__=="__main__":
    suite()
    broken()
    forecast()
