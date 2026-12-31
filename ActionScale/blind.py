"""Numerical checks on the future-to-past block of the physical quarter-cycle turn."""
from math import pi,cosh,exp,sqrt
import numpy as np
from scipy.integrate import quad
from scipy.signal import fftconvolve
from common import save
from credit import terms,analytic,triangle,one


def target(z,k):
    return np.exp(-z*z/8)*np.cos(k*z)/sqrt(sqrt(pi)*(1+exp(-4*k*k)))


def inverse(u,k):
    return -np.real(target(u+1j*pi,k))


def symbol(k):
    x=quad(lambda u:np.cos(k*u)/(2*pi*np.cosh(u/2)),-90,90,epsabs=1e-12,
           epsrel=1e-12,limit=500)[0]
    assert abs(x-1/cosh(pi*k))<1e-10
    return x


def spectral_cost(k):
    # Plancherel on the line in log time. Integrate directly in frequency.
    def integrand(w):
        h=sqrt(8*pi)/2*(exp(-2*(w-k)**2)+exp(-2*(w+k)**2))
        return (cosh(pi*w)*h)**2/(2*pi*sqrt(pi)*(1+exp(-4*k*k)))
    return quad(integrand,-18,18,epsabs=1e-10,epsrel=1e-12,limit=500)[0]


def finite(k,L,dx):
    u=np.linspace(-L,L,int(2*L/dx)+1)
    offset=np.arange(-len(u)+1,len(u))*dx
    kernel=1/(2*pi*np.cosh(offset/2))
    g=target(u,k)
    h=inverse(u,k)
    mapped=-dx*fftconvolve(h,kernel,mode="valid")
    return dict(k=k,window=L,dx=dx,cost=dx*(h@h),target=dx*(g@g),
                   residual=np.linalg.norm(g-mapped)*sqrt(dx),largest=max(abs(g-mapped)))


def compact(D):
    # The rotated past of the causal half integral is a right half integral
    # of the unrotated voltage. Rationalize the cancellation at long delays.
    def partner(x):
        a,b,c=sqrt(x+D),sqrt(x+D+1),sqrt(x+D+2)
        return -2/sqrt(pi)*(c-a)/((a+b)*(b+c))
    # Direct Hilbert integral of the causal output on the opposite half-line.
    def vq(t):
        z=t-D
        if z<=0:
            return 0.
        if z<=2:
            return 2/sqrt(pi)*(sqrt(z)-2*sqrt(max(0.,z-1)))
        a,b,c=sqrt(z-2),sqrt(z-1),sqrt(z)
        return -2/sqrt(pi)*(c-a)/((a+b)*(b+c))
    def at(x):
        cuts=[D,D+1,D+2,np.inf]
        return -sum(quad(lambda t:vq(t)/(pi*(t+x)),a,b,epsabs=2e-12,epsrel=2e-12,limit=250)[0]
                    for a,b in zip(cuts,cuts[1:]))
    err=max(abs(at(x)-partner(x)) for x in (.01,.2,1.,5.,40.))
    p=quad(lambda x:partner(x)**2,0,np.inf,epsabs=1e-12,epsrel=1e-12)[0]/one
    remaining=1-analytic(terms(triangle,2.+D),2.+D)/one
    assert err<1e-6 and abs(p-remaining)<1e-6
    return dict(start=D,original_past=0.,turned_past=p,independent=remaining,
                phase_blind_past=p/2,whole=1.,zero_past_control=0.,quadrature_error=err,
                nominal_reject=p>.02,robust_reject=p>.04)


def main():
    costs=[]
    rows=[]
    for k in (0.,.5,1.,1.25,2.,3.):
        for L,dx in ((8,1.),(16,1.),(32,1.),(32,.5),(32,.25),(32,.125),(32,.0625)):
            row=finite(k,L,dx)
            rows.append(row)
        cost=spectral_cost(k)
        assert abs(row["cost"]/cost-1)<1e-10 and row["residual"]<1e-6
        costs.append(dict(k=k,multiplier=symbol(k),cost=cost,unit_input_match_fraction=1/cost,
                        max_abs_error=row["largest"],time_grid_cost=row["cost"]))
    save("blind-data",costs)
    save("blind-grid",rows)
    save("blind-pulse",[compact(D) for D in (.01,.1,.25,1.,2.,5.)])
    save("blind-delay",[compact(float(D)) for D in np.geomspace(.01,5,65)])
    # Direct test with two independent *real* channels using a pointwise
    # rotation. This control has two causally accessible coordinates.
    u=np.linspace(-12,12,2049)
    a,b=target(u,.5),target(u,1.25)
    pairs=[]
    for phi in (0.,.3,pi/2,2.1):
        z=a*np.cos(phi)-b*np.sin(phi)
        w=a*np.sin(phi)+b*np.cos(phi)
        err=np.max(abs(z*z+w*w-a*a-b*b))
        assert err<1e-10
        pairs.append(dict(angle=phi,intensity_defect=err))
    save("blind-channels",pairs)


if __name__=="__main__":
    main()
