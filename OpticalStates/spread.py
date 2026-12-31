"""42C. Absolute rms bounds and a finite rectangle of passive receiver settings."""
from math import sqrt,pi,exp,log,ceil
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre,spherical_jn
from numpy.polynomial.legendre import legvander,legder
from common import save

DARK=.001
GAIN=.25*.70*.60*(1-DARK)**2   # half the launches carry the pair


def lower(D,W):
    b=.25/D
    T=6*D
    R=8*W
    v=exp(-2*b*D)
    s=v-2*(D/T)**2-sqrt(2*v)*W/R
    M=2*sqrt(b*b+W*W)+2*D/T**2
    return 2*pi*b*b*max(0.,s)**2/(T*R*M**2)


def decision(p,bias):
    mu=GAIN*p
    # Chernoff for a bounded score by its affine map to [0,1].
    d=DARK
    span=1-d
    cut=d+mu/(2*span)
    low=d+bias/span
    high=d+(mu-bias)/span
    def kl(x,y):
        return x*log(x/y)+(1-x)*log((1-x)/(1-y))
    e=min(kl(cut,low),kl(cut,high)) if mu>2*bias else 0.
    n=ceil(log(100)/e) if e else 0
    return dict(pair=p,score=mu,bias=bias,mid=mu/2,n=n if n else "",
                risk=exp(-n*e) if n else "",exponent=e)


@lru_cache(None)
def gl(n):
    return roots_legendre(n)


def profiles(name):
    if name=="node":
        x,w=gl(24)
        h=(1-x*x)*(1-5*x*x)
        R=legvander(x,6)*np.sqrt(.5+np.arange(7))
        B=R.T@((w*h)[:,None]*np.stack([np.ones_like(x),x,x*x],axis=1))
        K=B@np.array([[0.,0.,1.],[0.,-2.,0.],[1.,0.,0.]])@B.T
    else:
        K=np.zeros((3,3),complex)
        K[0,0]=1
        if name=="phase":
            K[1,1]=.35j
        if name=="opposite":
            K[0,0]=0
            K[2,0]=K[0,2]=1.
    return K/np.linalg.norm(K)


def shapes(name,L,x):
    # x in [-1,1], frequency relative to the carrier is L*x.
    if name=="node":
        fac=np.sqrt(.5+np.arange(7))
        A=legvander(x,6)*fac
        E=legvander(x,5)@legder(np.diag(fac))
    else:
        r=np.arange(1,4)*pi/2
        y=(x[:,None]+1)*r
        A=np.sin(y)
        E=r*np.cos(y)
    return A/sqrt(L),E/(L*sqrt(L))


def pulses(name,L,t):
    t=np.asarray(t)[...,None]
    if name=="node":
        j=np.arange(7)
        z=spherical_jn(j,abs(t)*L)*np.where(t<0,(-1)**j,1.)
        return z*(-1j)**j*np.sqrt(L*(2*j+1)/pi)
    r=np.arange(1,4)*pi/2
    return sqrt(L/(2*pi))/1j*(np.exp(1j*r)*np.sinc((L*t-r)/pi)-
                                np.exp(-1j*r)*np.sinc((L*t+r)/pi))


def moments(name,L=2.):
    K=profiles(name)
    x,w=gl(72)
    A,E=shapes(name,L,x)
    N=K@K.conj().T
    assert np.linalg.norm(A.T@((w*L)[:,None]*A)-np.eye(len(K)))<1.e-10
    def cost(F):
        return sqrt((np.trace(F.T@((w*L)[:,None]*F)@N)).real)
    return cost(E),cost((L*x)[:,None]*A)


def response(name,L,b,t,a,n):
    u,w=gl(n)
    A=shapes(name,L,u)[0]
    wave=w*L*np.exp(-1j*L*t[:,None]*u)
    spectra=1/(L*u-a[:,None]+1j*b)
    return 1j*sqrt(b/pi)*np.stack([(wave*r)@spectra.T for r in A.T],axis=-1)


def bilinear(x,K,y):
    return ((x@K)*y).sum(axis=-1)


def pooled(name,D,W,nt,na,n,delay=0.,shift=0.):
    t,v=gl(nt)
    a,w=gl(na)
    z=response(name,2.,.25/D,6*D*t-delay,8*W*a-shift,n)
    K=profiles(name)
    return v@abs(bilinear(z,K,z))**2@w/4


def time_test(name,D,W):
    K=profiles(name)
    b=.25/D
    t=np.array([-1.5,-.25,0.,.4,1.7])*D
    rows=[]
    for a in [-.8,1.2]:
        def rhs(s,y):
            return -(b+1j*a)*y+sqrt(2*b)*pulses(name,2.,s)
        ref=response(name,2.,b,t,np.array([a]),448)[:,0]
        for past,rtol in [(5,1.e-10),(24,1.e-10),(96,1.e-6),(96,1.e-11)]:
            y=solve_ivp(rhs,(-past*D,t[-1]),np.zeros(len(K),complex),t_eval=t,
                        method="DOP853",rtol=rtol,atol=.01*rtol)
            assert y.success
            delta=abs(bilinear(y.y.T,K,y.y.T)-bilinear(ref,K,ref))
            rows.append(dict(case=name,a=a,past=past,tol=rtol,error=max(delta)))
            if past==96 and rtol==1.e-11:
                assert max(delta)<1.e-7
    return rows


def dual(name,D,W):
    # Test the integration by parts, independently on the two incident times.
    L=2.
    T=6*D
    b=.25/D
    K=profiles(name)
    t,wt=gl(144)
    t=t*T
    wt=wt*T
    y,wy=gl(224)
    a=L*y
    wa=wy*L
    f=pulses(name,L,t)
    x,w=gl(160)
    df=(np.exp(-1j*L*t[:,None]*x)*(-1j*L*x)*w*L)@shapes(name,L,x)[0]/sqrt(2*pi)
    H=shapes(name,L,y)[0]
    phase=np.exp(-1j*t[:,None]*a)
    U=phase*((f@K)@H.T)
    wrap=1-(t/T)**2
    V=wrap[:,None]*((2*b-1j*a)*U-phase*((df@K)@H.T))+(2*t/T**2)[:,None]*U
    r=response(name,L,b,t,a,512)
    both=bilinear(r,K,r)
    left=wt@(V.conj()*both)@wa
    broken=wt@(V.conj()*np.conj(phase)**2*both)@wa
    z,w=gl(500)
    delay=(z+1)*60*D
    g=pulses(name,L,t[:,None]-delay)
    prob=abs(bilinear(f[:,None,:],K,g))**2
    right=4*b*sqrt(2*pi)*(wt*wrap)@prob@(60*D*w*np.exp(-b*delay))
    assert abs(left-right)<1.e-7
    return dict(case=name,lhs=left.real,imag=left.imag,rhs=right,error=abs(left-right),
                broken=broken.real,broken_error=abs(broken-right))


def examples():
    rows=[]
    conv=[]
    ode=[]
    duals=[]
    for name in ["cos","phase","opposite","node"]:
        d,w=moments(name)
        D,W=max(d,1.),max(w,1.)
        p=lower(D,W)
        # The integrands have narrow Lorentzian poles, so split pitch into panels.
        for nt,na,n in [(120,64,64),(120,64,160),(120,64,448),
                       (12,64,448),(44,64,448),(180,16,448),(180,32,448),(180,80,448)]:
            value=panels(name,D,W,nt,na,n)
            conv.append(dict(case=name,nt=nt,panel_order=na,nfreq=n,probability=value))
        err=abs(conv[-1]["probability"]-conv[-6]["probability"])
        assert err<1.e-7 and value>=p
        rows.append(dict(case=name,rms_time=d,rms_frequency=w,D=D,W=W,carrier=max(10.,8*W+1),floor=p,
                         stored=value,ratio=value/p,refinement=err))
        ode.extend(time_test(name,D,W))
        duals.append(dual(name,D,W))
    save("spread-data",rows)
    save("spread-grid",conv)
    save("spread-ode",ode)
    save("spread-dual",duals)


def panels(name,D,W,nt,na,n):
    R=8*W
    t,wt=gl(nt)
    x,w=gl(na)
    K=profiles(name)
    total=0.
    bounds=np.linspace(-R,R,17)
    for l,r in zip(bounds,bounds[1:]):
        a=l+(1+x)*(r-l)/2
        z=response(name,2.,.25/D,t*6*D,a,n)
        total+=wt@abs(bilinear(z,K,z))**2@w/64
    return total


def tests():
    rows=[]
    for s in np.geomspace(.5,20,181):
        rows.append(dict(DW=s,**decision(lower(1.,s),1.e-5)))
    save("spread-width",rows)
    rows=[]
    for name,p in [("resonator",lower(1.,1.)),("broadband",1-2/36)]:
        rows.append(dict(case=name,**decision(p,1.e-5)))
    save("spread-test",rows)
    controls=[]
    for shift in [0,4,8,12,16,32,64]:
        controls.append(dict(offset=shift,delay=pooled("cos",1.,1.,160,512,224,delay=shift),
                             frequency=pooled("cos",1.,1.,160,512,224,shift=shift)))
    save("spread-escape",controls)
    # Endpoint Bernoulli trials used in the exponential moment bound on the range of the rescaled score.
    rng=np.random.default_rng(4203)
    sim=[]
    for row in rows:
        n=row["n"]
        cut=ceil(n*(DARK+row["mid"]/(1-DARK)))
        for side,m in [("low",row["bias"]),("high",row["score"]-row["bias"])]:
            hits=rng.binomial(n,DARK+m/(1-DARK),100000)
            sim.append(dict(case=row["case"],side=side,n=n,scaled_cut=cut,
                            wrong=np.mean(hits>=cut) if side=="low" else np.mean(hits<cut)))
    save("spread-sampling",sim)


if __name__=="__main__":
    tests()
    examples()
