"""51C. Perfect late sign with a two-sided unbounded angular spectrum."""
from math import pi,cos,sin
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre
from common import save

VALUE=.5+2/pi**2


def coeff(n):
    if abs(n)==1:
        return .5
    if abs(n)%2:
        return 0.
    return (2/pi)*(-1.)**(abs(n)//2)/(1-n*n)


def audit(K,positive=False):
    n=np.arange(0 if positive else -K,K+1)
    c=np.array([coeff(int(i)) for i in n])
    norm=c@c
    c/=np.sqrt(norm)
    mean=abs(n)@(c*c)
    second=n**2@(c*c)
    # Opposite semicircle. Integral of exp(i*j*t) with normalized angular measure.
    j=n[:,None]-n[None,:]
    overlap=.5*np.sinc(j/2)*(-1.)**j
    err=c@overlap@c
    # Independent probability from direct angular quadrature.
    g,w=roots_legendre(3*K+60)
    angle=pi+pi*g/2
    amp=np.exp(1j*np.outer(angle,n))@c
    cost=w@abs(amp)**2/4
    assert abs(cost-err)<1.e-9
    # With no external phase record, only +j and -j may interfere.
    twirl=c@(overlap*(abs(n[:,None])==abs(n[None,:])))@c
    assert abs(twirl-.5)<1.e-10
    if not positive:
        assert abs(mean*norm-(VALUE-2/pi**2/(2*(K//2)+1)**2))<1.e-10
        assert err<=1-norm+1.e-10
    return dict(K=K,one_sided=int(positive),norm=norm,mean=mean,second=second,error=err,
                integral=cost,difference=abs(cost-err),twirled_error=twirl)


def main():
    rows=[]
    for n in range(257):
        x=quad(lambda t:2*cos(t)*cos(n*t)/pi,0,pi/2,epsabs=1.e-13,limit=256)[0]
        assert abs(x-coeff(n))<1.e-9
        rows.append(dict(n=n,c=coeff(n),integral=x,error=abs(x-coeff(n))))
    save("halfwave-coeff",rows)
    tests=[audit(k,o) for k in [1,2,3,4,8,16,32,64,128,256] for o in [False,True]]
    save("halfwave-data",tests)
    profile=[]
    for t in np.linspace(-pi,pi,501):
        amps={}
        for k in [2,8,32]:
            n=np.arange(-k,k+1)
            c=np.array([coeff(int(j)) for j in n])
            amps["k"+str(k)]=abs(np.exp(1j*n*t)@c)**2/(c@c)
        profile.append(dict(t=t,exact=4*max(cos(t),0)**2,**amps))
    save("halfwave-angle",profile)
    print(VALUE,tests[-2],max(x["error"] for x in rows))


if __name__=="__main__":
    main()
