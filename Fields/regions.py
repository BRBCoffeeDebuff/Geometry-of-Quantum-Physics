"""Dimensionless region kernels. Independent space and wave-number integrals."""
import csv
from pathlib import Path
from functools import lru_cache

import numpy as np
from scipy.special import beta, k0, k1, roots_legendre, spherical_jn

ROOT = Path(__file__).resolve().parent
MASS = (.25, 1., 4.)
SPACING = (1.5, 2.05, 2.25, 3., 5.)
N2 = 1 / (2*np.pi*beta(1.5, 5))  # unit support radius


def save(name, data):
    with (ROOT/f"{name}.csv").open("w", newline="") as f:
        writer=csv.DictWriter(f,fieldnames=data[0],lineterminator="\n")
        writer.writeheader()
        for row in data:
            writer.writerow({k:f"{v:.15g}" if isinstance(v,float) else v for k,v in row.items()})


@lru_cache(None)
def grid(n):
    x,w=roots_legendre(n)
    return (1+x)/2,w/2


def corr(z):
    """Radial autocorrelation via cylindrical slices of two intersecting unit balls."""
    x,w=grid(10)
    z=np.asarray(z)[...,None,None]
    length=np.maximum(1-z/2,0.)
    h=length*x[:,None]
    cap=1-(h+z/2)**2
    other=1-(h-z/2)**2
    t=cap*x
    v=(cap-t)**2*(other-t)**2*cap
    return 2*np.pi*N2*np.sum(v*length*w[:,None]*w,axis=(-2,-1))


def space(mu,d,n):
    x,w=grid(n)
    z=2*x*x
    s=2*mu**2/np.pi * np.sum(4*x*w*z*corr(z)*k1(mu*z))
    # Both sides of the logarithmic singularity use a quartic substitution.
    def integrand(z):
        return z*corr(z)*(k0(mu*abs(d-z))-k0(mu*(d+z)))
    if d<=2:
        val=0.
        for length in (-d,2-d):
            if length:
                delta=abs(length)*x**4
                z=d+length*x**4
                v=z*corr(z)*(k0(mu*delta)-k0(mu*(d+z)))
                val+=np.sum(4*abs(length)*x**3*w*v)
    else:
        val=np.sum(2*w*integrand(2*x))
    return s,mu*val/(np.pi*d),float(corr(d))


@lru_cache(None)
def spectral(intervals,order):
    x,w=grid(order)
    q=(np.pi*(np.arange(intervals)[:,None]+x)).ravel()
    radial=8*spherical_jn(3,q)/q**3
    weight=8*N2*np.pi*np.tile(w,intervals)*q**2*radial**2
    return q,weight


def fourier(mu,d,intervals,order):
    q,w=spectral(intervals,order)
    factor=mu/np.hypot(mu,q)
    kernel=np.sinc(q*d/np.pi)
    return w@factor,(w*factor)@kernel,w@kernel,w.sum()


def verify():
    assert abs(corr(0.)-1)<1e-13
    rows=[]
    for mu in MASS:
        for d in SPACING:
            ref=np.array([*space(mu,d,160),1.])
            for n in [12,24,48,96,160]:
                z=np.array([*space(mu,d,n),1.])
                rows.append(dict(mR=mu,D_over_R=d,method="space",order=n,cutoff_pi="",
                                 s=z[0],r=z[1],overlap=z[2],norm=z[3],
                                 max_error=max(abs(ref-z))))
                if n==96:
                    assert max(abs(ref-z))<1e-9,(mu,d,ref,z)
            for cutoff,order in [(1,24),(3,24),(12,24),(48,24),(256,8),(256,16),(256,32)]:
                z=np.array(fourier(mu,d,cutoff,order))
                err=max(abs(ref-z))
                rows.append(dict(mR=mu,D_over_R=d,method="wave",order=order,cutoff_pi=cutoff,
                                 s=z[0],r=z[1],overlap=z[2],norm=z[3],max_error=err))
                if cutoff==256 and order==32:
                    assert err<1e-9,(mu,d,ref,z)
    save("region-checks",rows)
    print("max space vs Fourier at final resolution",max(r["max_error"] for r in rows
                                                          if r["order"]==32))
    print("primary s,r,overlap",space(1.,2.25,160))


if __name__=="__main__":
    verify()
