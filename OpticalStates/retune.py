"""39Z. Retuning both components of a local oscillator at fixed photon input."""
from math import pi,sqrt,exp,cos,log
import numpy as np
from scipy.special import roots_legendre,loggamma
from scipy.integrate import quad
from scipy.stats import binom
from common import save
from alarms import target,r0


def weight(k):
    with np.errstate(divide="ignore",invalid="ignore"):
        return np.where(k==0,1/(2*pi),k/(-np.expm1(-2*pi*k)))


def hyper(x):
    with np.errstate(divide="ignore",invalid="ignore"):
        return (1+x*x)*np.where(x==0,1.,pi*x/np.sinh(pi*x))/6


def run_pair(K,n=36,cut=None,other=False):
    if cut is None:
        cut=max(28,int(K)+14)
    # In the second evaluation use an offset mesh, a beta integral and
    # signed integration, then re-evaluate the rotated components directly.
    t,w=roots_legendre(n)
    if other:
        k=(np.arange(-cut,cut+.5,1.)[:,None]+t/2).ravel()
        v=np.tile(w/2,2*cut+1)
        H=np.exp(2*np.real(loggamma(2+1j*k)))/6
        W=weight(k)*v
        F=np.exp(-.5*(k-K)**2)
        R=np.exp(-.5*(k+K)**2)
        norm=H@(W*H)
        a=F@(W*F)
        b=R@(W*R)
        s=F@(W*R)
        coef=np.tanh(.5*np.arctanh(2*s/(a+b)))
        P=F-coef*R
        Q=R-coef*F
        A=P@(W*P)
        B=Q@(W*Q)
        corr=(P*W)@Q/sqrt(A*B)
        u=(H*W)@P/sqrt(A*norm)
        v=(H*W)@Q/sqrt(B*norm)
    else:
        k=(np.arange(cut)[:,None]+.5+t/2).ravel()
        W=weight(k)*np.tile(w/2,cut)
        m=W*np.exp(-2*pi*k)
        F=np.exp(-.5*(k-K)**2)
        R=np.exp(-.5*(k+K)**2)
        H=hyper(k)
        norm=(W+m)@(H**2)
        a=W@(F*F)+m@(R*R)
        b=m@(F*F)+W@(R*R)
        s=(W+m)@(F*R)
        coeff=2*s/(a+b)
        coef=coeff/(1+sqrt(1-coeff**2))
        A=a-2*coef*s+coef**2*b
        B=b-2*coef*s+coef**2*a
        corr=((1+coef*coef)*s-coef*(a+b))/sqrt(A*B)
        U=H@(W*F+m*R)
        V=H@(m*F+W*R)
        u=(U-coef*V)/sqrt(A*norm)
        v=(V-coef*U)/sqrt(B*norm)
    rho=B/A
    x=u*u
    y=v*v
    z=1-x-y
    assert z>=-1e-12
    d=rho*(1-rho)
    g=(1-rho)**2*x
    t=(1-rho)**2*2*rho*y
    h=d*z
    p=g+t+h
    err=(rho*g+t+h)/p
    c=exp(.25)
    energy=2*sqrt(pi)*((1+coef**2)*(K*K+.5+c*(K*K+.75))
                   -2*coef*exp(-K*K)*(.5+.75*c*cos(K)))/A
    return dict(K=K,rho=rho,p=p,d=d,ratio=d/p,error=err,plus=x,minus=y,
        outside=z,energy=energy,wrong_raw=b/a,wrong_corr=s/sqrt(a*b),corr=float(corr),
        alpha=coef,A=A,norm=norm,scaled_ratio=d/p*16*pi**2.5*K**7,
        scaled_error=err*16*pi**2.5*K**7,scaled_energy=energy/K)


def number_check(z,n=40):
    # Photon and blank kets in the two-mode squeezed basis with a spectator.
    u,v,h=np.sqrt([z[key] for key in ["plus","minus","outside"]])
    q=z["rho"]
    j=np.arange(n-1)
    D=np.zeros((n,n,2))
    D[j,j,0]=sqrt(1-q)*np.sqrt(q)**j
    P=np.zeros_like(D)
    P[j+1,j,0]=sqrt(1-q)*u*np.sqrt(j+1)*D[j,j,0]
    P[j,j+1,0]=sqrt(1-q)*v*np.sqrt(j+1)*D[j,j,0]
    P[j,j,1]=h*D[j,j,0]
    O=np.zeros_like(P)
    O[0]=P[1]
    d=np.sum(D[1]**2)
    p=np.sum(O**2)
    residual=O-D*np.sum(O*D)
    return p,d,np.sum(residual**2)/p,abs(np.sum(P**2)-1)


def derivative(z):
    K=z["K"]
    def f(s):
        a=(s+1j*K)*np.exp(-1j*K*s)
        return 2*exp(-s*s)*(1+np.cosh(s))*abs(a-z["alpha"]*a.conjugate())**2
    return quad(f,-14,14,epsabs=1e-12,epsrel=1e-12,limit=300)[0]/z["A"]


def timecheck():
    # Independent Fourier transforms in log time from the actual two weights.
    rows=[]
    for k in [0.,1.,2.,3.,4.]:
        def profile(s):
            t=1/(1+exp(-s))
            return (t*(1-t))**2
        C=quad(profile,-36,36,weight="cos",wvar=k,epsabs=2e-14,limit=300)[0]
        expected=hyper(k)
        osc=quad(lambda s:exp(-s*s/2)/sqrt(2*pi),-14,14,weight="cos",
                 wvar=k-2,epsabs=2e-14,limit=300)[0]
        assert abs(C-expected)<1e-11 and abs(osc-exp(-.5*(k-2)**2))<1e-11
        rows.append(dict(k=k,H=C,H_error=abs(C-expected),G=osc,G_error=abs(osc-exp(-.5*(k-2)**2))))
    save("retune-time",rows)


def check():
    rows=[]
    for K in [2,3,4,5,6,8,12]:
        ref=run_pair(K)
        assert abs(ref["corr"])<1e-12 and abs(ref["norm"]*72-1)<1e-12
        energy=derivative(ref)
        p,d,e,res=number_check(ref)
        prob=max(abs(p/ref["p"]-1),abs(d/ref["d"]-1),abs(e/ref["error"]-1))
        assert max(abs(energy/ref["energy"]-1),prob,res)<1e-10
        for n,cut in [(6,12),(6,24),(12,24),(24,24)]:
            a=run_pair(K,n,cut,True)
            diff=max(abs(a[m]/ref[m]-1) for m in ["p","d","error","plus","minus","rho"])
            rows.append(dict(K=K,nodes=n,cutoff=cut,relative=diff,
                    norm_error=abs(a["norm"]*72-1),ket_error=prob,ket_norm=res,
                    derivative_error=abs(energy/ref["energy"]-1),corr=a["corr"]))
        assert diff<1e-8
    save("retune-grid",rows)


def cubic():
    # Integrate the boundary projection from scratch rather than prescribing
    # the two nonzero coefficients.
    vals=[]
    A=35/(48*pi)
    for order in [8,16,32,64,128]:
        x,w=roots_legendre(order)
        t=(x+1)*pi/2
        j=np.arange(1,25)
        load=sqrt(210)*np.sin(t)**3*np.cos(t)/8
        b=(w*load)@np.sin(np.outer(t,j))*pi/2
        r=sqrt((2/pi)*np.dot(b/j,b)/A)
        vals.append(dict(nodes=order,r=r,absolute=abs(r-9*pi/32),
                         threshold=target(r),original=target(r0)))
    assert abs(r-9*pi/32)<1e-12
    save("retune-fixed",vals)


def test(v):
    # One-sided exact tests, Bonferroni across p, blank and joint.
    n=16000
    bias=.0004
    eta=.8
    noise=.001
    lower=.18
    upper=.004
    eps=upper/(eta*lower)
    r=9*pi/32
    from alarms import floor
    gap=floor(r,eps)-upper/lower
    assert gap>0
    first=int(binom.isf(.05/3,n,lower+bias))+1
    last=int(binom.ppf(.05/3,n,upper-bias))-1
    size1=binom.sf(first-1,n,lower+bias)
    size2=binom.cdf(last,n,upper-bias)
    assert size1+2*size2<=.05
    joint=v["p"]*(noise+(1-noise)*v["error"])
    loss=binom.cdf(first-1,n,v["p"]-bias)+binom.sf(last,n,v["d"]+bias)+binom.sf(last,n,joint+bias)
    save("retune-test",[dict(n_each=n,bias=bias,efficiency=eta,noise=noise,
                primary=v["K"],p=v["p"],d=v["d"],joint_upper=joint,
                first=first,last=last,size=size1+2*size2,miss_upper=loss,epsilon=eps,
                ratio_max=upper/lower,ratio_min=floor(r,eps),gap=gap)])


if __name__=="__main__":
    data=[run_pair(k) for k in [2,3,4,5,6,8,12,16,24,32,48]]
    for z in data:
        assert z["A"]>=z["K"]*sqrt(pi)*(1-1.e-12)
        assert abs(z["corr"])<1.e-10
    save("retune-data",data)
    check()
    cubic()
    test(data[0])
    timecheck()
    save("retune-curve",[run_pair(k) for k in np.linspace(2,12,101)])
