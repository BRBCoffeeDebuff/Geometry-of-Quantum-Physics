"""46F. Fixed-brightness phase retrieval and cost of quiet-only observations."""
from math import exp,factorial,lgamma,sqrt,log,log1p,ceil,pi
from decimal import Decimal as Dec,localcontext
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import roots_chebyt
from common import save


def amplitudes(N,gen,broken=False):
    c=np.tri(N+1,dtype=complex)
    c=(c[:,::-1] if broken else c[::-1,:]).copy()
    c*=gen.normal(size=c.shape)+1j*gen.normal(size=c.shape)
    return c/np.linalg.norm(c)


def scan(c,t,x,a,b):
    # Product of normalized coherent reference coefficients in a truncated basis.
    def v(z):
        return np.array([z**n/sqrt(factorial(n))*np.exp(-abs(z)**2/2) for n in range(len(c))])
    X=v(np.sqrt(t*x)*np.exp(1j*a))
    Y=v(np.sqrt(t*(1-x))*np.exp(1j*b))
    return abs(np.einsum('ij,i...,j...->...',c,X,Y))**2


def interpolate(c,t,points,nr,na,average=False):
    # Input only the sampled joint silence at this brightness. Strip
    # the known radial prefactors of individual angular harmonics.
    N=len(c)-1
    nodes=(1+roots_chebyt(nr)[0])/2
    angles=np.arange(na)*2*pi/na
    grid=scan(c,t,nodes[:,None,None],angles[None,:,None],angles[None,None,:])
    coeff=np.fft.fft2(grid,axes=(1,2))/na**2
    x,a,b=points
    pred=np.zeros_like(x,dtype=complex)
    for i in range(-N,N+1):
        for j in range(-N,N+1):
            if average and i+j!=0:
                continue
            def power(y):
                return y**(abs(i)/2)*(1-y)**(abs(j)/2)
            f=coeff[:,i%na,j%na]/power(nodes)
            poly=np.polynomial.chebyshev.chebfit(2*nodes-1,f,nr-1)
            pred+=np.exp(1j*(i*a+j*b))*power(x)*np.polynomial.chebyshev.chebval(2*x-1,poly)
    return pred


def sample():
    rows=[]
    gen=np.random.default_rng(4606)
    bad=np.random.default_rng(4606)
    for N in [1,2,3,4,6]:
        c=amplitudes(N,gen)
        high=amplitudes(N,bad,True)
        bad.random((3,205))
        assert sum(abs(c[i,j]) for i,j in np.ndindex(c.shape) if i+j>N)==0
        points=gen.random((3,205))
        points[0,:5]=[0.,1.e-7,.5,1-1.e-7,1.]
        points[1:]*=2*pi
        t=1.4
        actual=scan(c,t,*points)
        for nr,na,average in [(N,2*N+1,False),(N+1,2*N,False),
                                (N+1,2*N+1,False),(N+2,2*N+3,False),(N+1,2*N+1,True)]:
            pred=interpolate(c,t,points,nr,na,average)
            err=np.max(abs(pred-actual))
            violation=np.max(abs(interpolate(high,t,points,nr,na,average)-scan(high,t,*points)))
            if nr>=N+1 and na>=2*N+1 and not average:
                assert err<1.e-9
            rows.append(dict(N=N,radial=nr,angles=na,averaged=int(average),
                             tests=nr*na*na,max_error=err,wrong_cutoff=violation))
    save("oneshell-grid",rows)


def false_pair():
    # Signed difference of diagonal states proportional to
    # (|x|^2-|y|^2)(|x|^2+|y|^2-1).
    data=[]
    for t in [.4,1.,1.6]:
        for x in np.linspace(0,1,101):
            z=sqrt(t*x)
            w=sqrt(t*(1-x))
            def p(n,m):
                return exp(-t)*z**(2*n)*w**(2*m)/factorial(n)/factorial(m)
            a=(2*p(2,0)+p(0,1))/3
            b=(2*p(0,2)+p(1,0))/3
            assert abs(a-b-exp(-t)*t*(2*x-1)*(t-1)/3)<1.e-14
            data.append(dict(t=t,x=x,mix_a=a,mix_b=b,blank=p(0,0),first=p(1,0)))
    save("oneshell-data",data)


def height(n,t):
    # One minus the classical affinity of full-contrast Bernoulli outcomes
    # via square roots of each outcome. Avoid cancellation even in the tails.
    a=exp(-t/2)
    b=exp((n*log(t)-t-lgamma(n+1))/2)
    u,v=(a+b)/sqrt(2),abs(a-b)/sqrt(2)
    return .5*((sqrt(2)*min(a,b))**2+((2*a*b)/(sqrt(1-u*u)+sqrt(1-v*v)))**2)


def costs():
    rows=[]
    for n in [3,4,5,6,8,10,12,14,16,20,24,28,32,40,48,56,64,80,96]:
        with localcontext() as ctx:
            ctx.prec=220
            one=Dec(1)
            t=(Dec(factorial(n)).ln()/n).exp()
            p=2*(-t).exp()
            exponent=-(one-p).ln()
            need=ceil(-Dec('.0396').ln()/exponent)
            enough=ceil(-Dec('.01').ln()/exponent)
            # A shell of squared radius 1 for any choice of directions.
            a=(-one).exp()
            c=a/factorial(n)
            beta=(a-c)/2+(one-a-c+(a-c)**2/4).sqrt()
            assert beta<one
            fixed_log=(-(Dec('.0396').ln())/(-2*beta.ln())).log10()
            xstar=float(t)
        res=minimize_scalar(lambda y:-log(height(n,y)),bounds=(1.e-7,2*n),method='bounded',
                            options={'xatol':1.e-13})
        assert abs(res.x/xstar-1)<2.e-7
        rows.append(dict(n=n,optimum=xstar,numeric=res.x,relative_error=abs(res.x/xstar-1),
                     exponent=float(exponent),signal=float(p),necessary=need,sufficient=enough,
                     fixed_log10=float(fixed_log)))
    save("oneshell-cost",rows)


def direct():
    # Omitted coherent reference components reduce overlap uniformly.
    # Search arbitrary complex directions, using direct Bernoulli probabilities.
    rng=np.random.default_rng(4626)
    rows=[]
    for n in (3,4,8,12,24,32,64):
        t=exp(lgamma(n+1)/n)
        for split in (1.,.65):
            a=np.geomspace(.03,2*n,2000)
            w=np.sqrt(a*split)*np.exp(1j*rng.uniform(0,2*pi,len(a)))
            ref=np.exp(-a/2)
            top=ref*w**n/sqrt(factorial(n))
            u=abs(ref+top)/sqrt(2)
            v=abs(ref-top)/sqrt(2)
            h=.5*((u-v)**2+(np.sqrt(1-u*u)-np.sqrt(1-v*v))**2)
            bound=height(n,t)
            assert max(h)<=bound*(1+1.e-8)
            rows.append(dict(n=n,split=split,max_seen=max(h),bound=bound,ratio=max(h)/bound))
    save("oneshell-directions",rows)


def test():
    lower=(1-.001)**2*exp(-1.02)-.01
    upper=exp(-.98)*(.07+.93*.01)+.01
    gap=lower-upper
    assert gap>0
    save("oneshell-test",[dict(blank_min=lower,first_max=upper,
              midpoint=(lower+upper)/2,launches=ceil(2*log(100)/gap**2))])


if __name__=="__main__":
    sample()
    false_pair()
    costs()
    direct()
    test()
