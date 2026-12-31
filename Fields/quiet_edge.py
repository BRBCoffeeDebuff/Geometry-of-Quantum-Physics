"""Upper sequence for the two-term cost. Shifted Fourier integrals avoid cancellation."""
import numpy as np
from scipy.special import airy,ai_zeros
from scipy.linalg import eigh_tridiagonal
from scipy.signal import fftconvolve
from quiet import thermal
from regions import save


Z = ai_zeros(1)[0][0]
MU = 2**(1/3)*abs(Z)
ROOT = 4**(1/3)


def eigen():
    rows = []
    for length,n in [(3,1500),(5,2500),(10,1000),(10,2500),(10,5000),(10,10000)]:
        h = length/n
        y = h*np.arange(1,n)
        lam = eigh_tridiagonal(1/h**2+2*y, np.full(n-2,-.5/h**2),
                               select="i",select_range=(0,0),eigvals_only=True)[0]
        rows.append(dict(length=length,panels=n,step=h,lowest=lam,abs_error=abs(lam-MU)))
    assert abs(lam-MU)<1e-4
    print("Airy formula, grid",MU,lam)
    save("quiet-eigen",rows)


def construction(b,step,span=10.,sigma=.5,base="airy"):
    # a=b^3, v=k-a. Real, half-line trial profile convolved with Gaussian.
    a = b**3
    n = int(round(span*b/step))
    g = int(np.ceil(13*sigma/step))
    y = np.arange(n+1)*step/b
    profile = airy(Z+ROOT*y)[0] if base=="airy" else np.exp(-.5*(y-1)**2)
    profile[[0,-1]] *= .5
    grid = np.arange(-g,g+1)*step
    v = np.arange(-g,n+1+g)*step
    k = v+a

    def transform(offset):
        y = (grid+offset)/sigma
        kernel = np.exp(-.5*y*y)*step/(np.sqrt(2*np.pi)*sigma)
        F = fftconvolve(profile,kernel)
        # Recompute the exponentially weighted left edge with local positive
        # summation. FFT roundoff here would be multiplied by exp(-2*pi*v).
        F[:2*g+1] = np.convolve(profile[:2*g+1],kernel)[:2*g+1]
        return F

    F = transform(0.)
    shift = transform(.5j)
    W = thermal(k)
    norm = W*F**2
    A = step*norm.sum()
    scaled_dark = step*(np.exp(-2*np.pi*v)*norm).sum()/A
    total = step*np.sum(k*k*F**2+(k*k+.25)*abs(shift)**2)/A
    ratio = (total-2*a)/b
    return dict(family=base,b=b,a=a,sigma=sigma,width=span,step=step,
                scaled_dark=scaled_dark,negative_log_ratio=2*np.pi*a-np.log(scaled_dark),
                total=total,excess_scaled=ratio,relative_gap=ratio/MU-1)


def profiles():
    rows = []
    for b in (2,4,8,16,32,64,128,256,512):
        for width,h in [(5.,.0625),(10.,.25),(10.,.125),(10.,.0625),(10.,.03125)]:
            row = construction(b,h,width)
            rows.append(row)
        print("b, dark/budget, scaled excess",b,row["scaled_dark"],row["excess_scaled"])
        assert abs(row["excess_scaled"]-rows[-2]["excess_scaled"]) < .01
        if b >= 8:
            assert 0 < row["scaled_dark"] < 1.
        rows.append(construction(b,.0625,base="nonzero_boundary"))
    save("quiet-edge",rows)


if __name__ == "__main__":
    eigen()
    profiles()
