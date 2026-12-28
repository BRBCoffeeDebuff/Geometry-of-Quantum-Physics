"""Two independent receivers for coherent pulses in a real traveling wave."""
from math import log,pi,exp,sqrt,ceil
import numpy as np
from scipy.integrate import quad
from scipy.linalg import solve_toeplitz,matmul_toeplitz
from scipy.special import ndtr,ndtri
from common import save
from credit import analytic,terms,triangle,held


def covariance(n):
    # Fourier Gram matrix of triangular voltage tests, with second differences
    # of x^2 log |x|. Use the convergent series to avoid tail cancellation.
    def F(x):
        return x*x*log(abs(x)) if x!=0 else 0.
    c=np.empty(n)
    for j in range(min(n,7)):
        c[j]=sum(v*F(j+s) for s,v in zip(range(-2,3),(1,-4,6,-4,1)))/(2*pi)
    j=np.arange(7,n,dtype=float)
    c[7:]=-2/pi*sum((2**r-4)/(r*(r-1)*(r-2))*j**(2-r) for r in range(4,38,2))
    return c


def freq(j):
    # Integrate the triangle's spectrum directly, split off the tail harmonics.
    near=quad(lambda w:w*np.sinc(w/(2*pi))**4*np.cos(j*w),0.,1.,
              epsabs=1e-11,limit=500)[0]
    def oscillation(k):
        if k==0:
            return .5
        return quad(lambda w:1/w**3,1,np.inf,weight="cos",wvar=abs(k),
                    epsabs=1e-11,limit=250,limlst=500)[0]
    return (near+sum(v*oscillation(j+s) for s,v in zip(range(-2,3),(1,-4,6,-4,1))))/pi


def voltage(spec,t,h):
    # Exact triangular sensor integrals of a piecewise constant signed field.
    def F(x):
        x=np.clip(x,-1,1)
        return .5+x-.5*x*np.abs(x)
    return h*sum(v*(F((b-t)/h)-F((a-t)/h))
            for a,b,v in zip(spec[0][:-1],spec[0][1:],spec[1]))


def meter(spec,T,length,h):
    n=round(length/h)-1
    t=T-np.arange(n,0,-1)*h
    c=covariance(n)
    b=voltage(spec,t,h)
    z=solve_toeplitz(c,b)
    prod=matmul_toeplitz(c,z,workers=1)
    err=max(abs(prod-b))
    assert err<1e-8
    z=z/sqrt(z@prod)
    meas=(b@z)**2
    raw=(b@b)**2/(b@matmul_toeplitz(c,b,workers=1))
    return dict(T=T,start=T-length,h=h,n=n,measured=meas,mean=2*sqrt(meas),
              raw=raw,residual=err),t,b,z


def main():
    rows=[]
    for j in (0,1,2,3,6,7,8,33,128):
        v=covariance(j+1)[-1]
        target=freq(j)
        assert abs(v-target)<1.e-6
        rows.append(dict(lag=j,fourier=target,matrix=v,error=abs(v-target)))
    save("overlap-covariance",rows)
    data=[]
    grid=[]
    for name,spec,ends in (("bipolar",triangle,(.5,1,4/3,2,3,4,8)),
                           ("unequal",held,(.75,1.25,2,2.5,4,8))):
        for T in ends:
            comparison=analytic(terms(spec,T),T)
            for length,h in ((8,1/32),(16,1/32),(32,1/32),(64,1/32),
                             (64,1/8),(64,1/16),(64,1/64)):
                out,t,b,z=meter(spec,T,length,h)
                grid.append(dict(name=name,**out,analytic=comparison,gap=comparison-out["measured"]))
                assert out["measured"]<=comparison+1e-7
                if name=="bipolar" and T==2 and length==16:
                    finite=out["mean"]
                    save("overlap-smear",[dict(center=x,h=h,response=r,coefficient=a)
                                           for x,r,a in zip(t,b,z)])
            data.append(dict(name=name,T=T,credit=comparison,overlap=exp(-comparison),
                             quadrature=2*sqrt(comparison),finite=out["measured"],
                             finite_overlap=exp(-out["measured"]),raw=out["raw"],
                             gap=comparison-out["measured"],within=comparison-out["measured"]<.02))
    save("overlap-data",data)
    save("overlap-grid",grid)
    assert data[3]["within"]
    # Known normal noise, two independent contrasts, simultaneous Bonferroni bound.
    size=ceil(2*(ndtri(1-.01/4)/(.10-.02))**2)
    gates=[]
    for eta in (1.,.64):
        mu=sqrt(eta)*finite
        gates.append(dict(power_fraction=eta,mean=mu,squared_affinity=exp(-mu**2/4),
                  standard_error=sqrt(2/size),launches_per_arm=size,threshold=.1,
                  no_loss_mean=finite,contrast=finite-mu))
    save("overlap-test",gates)
    controls=[]
    for A in (.1,.5,analytic(terms(triangle,2.),2.),1.,2.,4.):
        controls.append(dict(action=A,overlap=exp(-A),homodyne_error=ndtr(-sqrt(A)),
                      ideal_on_off=.5*exp(-A),helstrom=(1-sqrt(1-exp(-A)))/2,
                      classical_same_covariance=ndtr(-sqrt(A))))
    save("overlap-controls",controls)
    # Full-mode number-state check. The Fock amplitudes have a common
    # phase convention. One photon and vacuum have the same field mean.
    a=np.zeros(16)
    a[0]=1
    b=np.roll(a,1)
    op=np.diag(np.sqrt(np.arange(1,len(a))),1)
    save("overlap-number",[dict(vac_mean=a@op@a,one_mean=b@op@b,
          mean_formula=1.,overlap=(a@b)**2,
          vac_count=a@op.T@op@a,one_count=b@op.T@op@b)])
    curve=[]
    for t in np.arange(0.,6.001,.02):
        A=analytic(terms(triangle,t),t)
        curve.append(dict(T=t,credit=A,overlap=exp(-A),attenuated=exp(-.64*A)))
    save("overlap-curve",curve)


if __name__=="__main__":
    main()
