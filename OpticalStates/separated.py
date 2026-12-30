"""43E. Compare an occupied-ladder Wick expansion to a line kernel on the circle."""
from math import pi, ceil
import numpy as np
from scipy.special import roots_legendre

from common import save


def pulse(t, width, odd):
    z = t*pi/width
    return (.5+.5*np.cos(z))*(np.sin(z) if odd else 1.)


def fourier(k, width, odd):
    # Transform of the raised cosine by elementary integration on its interval.
    def base(m):
        z = m*width/pi
        return width/(2*pi)*(np.sinc(z)+.5*(np.sinc(z-1)+np.sinc(z+1)))
    return (base(k+pi/width)-base(k-pi/width))/(2j) if odd else base(k)


def modes(plus, minus, width, delay, odd):
    n = max(plus.max(), minus.max()) - min(plus.min(), minus.min())
    k = np.arange(-n, n+1)
    tab = fourier(k, width, odd)*np.exp(-1j*delay*k)
    cross = tab[plus[:, None]-minus[None, :]+n]
    pp = tab[plus[:, None]-plus[None, :]+n]
    mm = tab[minus[:, None]-minus[None, :]+n]
    return cross, pp@cross-cross@mm


def direct(d, width, sep, odd1, odd2, extra_edge=False):
    plus = np.arange(d)
    minus = np.arange(-d, 0)
    if extra_edge:
        plus = np.r_[np.arange(-2*d, -d), plus]
    f, p = modes(plus, minus, width, 0, odd1)
    g, q = modes(plus, minus, width, sep, odd2)
    h = f.conj().T@g
    return (.5*np.vdot(f, f).real, .5*np.vdot(g, g).real, .5*np.trace(h),
            np.vdot(p, q)/8, np.einsum("ij,ji->", h, h)/4)


def kernel(width, sep, odd1, odd2, order):
    t, w = roots_legendre(order)
    t, w = t*width, w*width
    a, b = w*pulse(t, width, odd1), w*pulse(t, width, odd2)
    c = .5/np.sin((t[:, None]-t[None, :]-sep)/2)
    r = (a[:, None]*c)@(b[:, None]*c.T)
    return np.einsum("ij,ji->", r, r)/(32*pi**4)


def row(name, d, order=48, sep=1.65, odd1=False, odd2=False, angle=pi/2, extra_edge=False):
    width = .65
    vf, vg, cross, one, two = direct(d, width, sep, odd1, odd2, extra_edge)
    c = np.cos(angle)
    joint = one-(2*c*c-1)*two
    target = (1-c*c)*kernel(width, sep, odd1, odd2, order)
    k = np.arange(1, 8193)
    ref = [.5*k @ abs(fourier(k, width, odd))**2 for odd in (odd1, odd2)]
    return dict(case=name, depth=d, order=order, sep=sep, angle=angle,
                var1=vf, var2=vg, corr=c*cross.real/np.sqrt(vf*vg), one=one.real, two=two.real,
                residual_imag=abs(joint.imag), connected=joint.real/(vf*vg),
                predicted=target/np.prod(ref), difference=abs(joint.real/(vf*vg)-target/np.prod(ref)))


def main():
    cases = [("primary", {}), ("parallel", dict(angle=0.)), ("tilt", dict(angle=pi/4)),
             ("odd", dict(odd1=True)), ("both-odd", dict(odd1=True, odd2=True)),
             ("held", dict(sep=2.2))]
    results = [row(name, 384, **opts) for name, opts in cases]
    print([(r["case"], r["connected"], r["predicted"]) for r in results])
    save("separated-data", results)
    conv = [row("depth", d) for d in (8, 16, 32, 64, 96, 192, 384, 512)]
    conv += [row("quadrature", 96, order=n) for n in (3, 5, 8, 16, 32, 64)]
    save("separated-resolution", conv)
    broken = [row("two-edges", d, extra_edge=True) for d in (16, 32, 64, 128, 192)]
    save("separated-control", broken)
    scan = [row("scan", 96, sep=s) for s in np.linspace(1.31, pi, 40)]
    save("separated-distance", scan)
    assert max(r["difference"] for r in results) < 1e-4
    assert abs(broken[-1]["connected"]-.5*results[0]["predicted"]) < 1e-4
    excess = results[0]["predicted"]
    trials = []
    for bias in (0., .01*excess, .05*excess, .1*excess, .2*excess):
        gap = excess/2-bias
        # Cantelli for a mean of products of squared standard Gaussian marginals.
        trials.append(dict(bias=bias, threshold=1+excess/2,
                           trials=ceil(99*105/gap**2)))
    save("separated-sampling", trials)
    print("max discrepancy", max(r["difference"] for r in results), trials[2])


if __name__ == "__main__":
    main()
