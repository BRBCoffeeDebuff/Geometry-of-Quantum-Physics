"""43D. Mixed norm from an echo at small amplitudes, using one filled edge."""
from math import pi
import numpy as np
from scipy.stats import binom
from common import save
from twodrives import rot, block, x, y, v, u


def shapes(t, name):
    if name == "plateau":
        return np.cos(t), np.ones_like(t)
    if name == "cos":
        return np.cos(t), np.cos(t)
    if name == "sine":
        return np.cos(t), np.sin(2*t)
    if name == "constant":
        return 2+np.cos(t), 1/(2+np.cos(t))
    if name == "held":
        return np.cos(2*t)+.3*np.sin(3*t), .4+np.sin(4*t)
    raise KeyError(name)


def cost(name):
    # Independent fixed quadrature for the product only. This does not
    # enter the propagation or the inferred return.
    t = np.arange(513)*2*pi/513
    f, g = shapes(t, name)
    m = np.arange(1, 64)
    return .5*m @ abs(np.exp(1j*np.outer(m, t)) @ (f*g)/len(t))**2


def echo(name, s, d=24, n=512, a=x, b=y, label="xy"):
    f, g = shapes(np.arange(n)*2*pi/n, name)
    U = rot(b, s*g) @ rot(a, s*f) @ rot(b, -s*g) @ rot(a, -s*f)
    B = block(np.fft.ifft(U, axis=0), np.arange(d), np.arange(-d, 0))
    singular = np.linalg.svd(B, compute_uv=False)
    loss = -np.expm1(np.log1p(-singular**2).sum())
    ordinary = 1.-np.linalg.det(np.eye(2*d)-B@B.conj().T).real
    limit = np.linalg.norm(np.cross(a, b))**2*cost(name)
    return dict(profile=name, axes=label, strength=s, grid=n, levels=d,
                excitation=loss, ratio=loss/s**4, ordinary=ordinary/s**4, limit=limit,
                abs_error=abs(loss/s**4-limit))


def counts(p, bias):
    # Reject independent fields if at least k excitations are seen.
    # For each k take the first n meeting the miss target. Size increases with n.
    assert p > 2*bias
    for k in range(1, 200):
        lo, hi = 0, 1
        while binom.cdf(k-1, hi, p-bias) > .01:
            hi *= 2
        while hi-lo > 1:
            n = (lo+hi)//2
            if binom.cdf(k-1, n, p-bias) <= .01:
                hi = n
            else:
                lo = n
        size = binom.sf(k-1, hi, bias)
        if size <= .01:
            return dict(bias=bias, alternative=p, pulses=hi, at_least=k, size=size,
                        miss=binom.cdf(k-1, hi, p-bias))
    raise AssertionError("enlarge count range")


def main():
    rows = [echo(name, 2.**(-k)) for name in ("plateau", "cos", "sine", "constant", "held")
            for k in range(15)]
    resolved = [r for r in rows if r["strength"] == 2**-10]
    assert max(r["abs_error"] for r in resolved) < 1e-5
    save("mixedprobe-data", rows)
    seq = [echo("held", .25, d=d) for d in (4, 8, 12, 16, 24, 32, 48)]
    seq += [echo("held", .25, d=24, n=n) for n in (48, 56, 64, 96, 128, 256, 512)]
    assert abs(seq[6]["ratio"]-seq[-1]["ratio"]) < 1e-10
    save("mixedprobe-convergence", seq)
    control = [echo("plateau", 2*pi), echo("plateau", .25, b=x, label="parallel"),
               echo("plateau", .25, a=v, b=u, label="rotated"),
               echo("cos", 2**-10, b=(x+y)/np.sqrt(2), label="diagonal"),
               echo("plateau", 1e-5)]
    assert all(r["excitation"] < 1e-20 for r in control[:2])
    assert control[-1]["ordinary"] == 0 and abs(control[-1]["ratio"]-.125) < 1e-5
    assert control[-2]["abs_error"] < 1e-5
    save("mixedprobe-controls", control)
    p = next(r["excitation"] for r in rows if r["profile"]=="plateau" and r["strength"]==.25)
    assert abs(control[2]["excitation"]-p) < 1e-12
    samples = [counts(p, b) for b in (0., 1e-5, 5e-5, 1e-4, 1.5e-4)]
    save("mixedprobe-sampling", samples)
    print([(r["profile"], r["limit"], r["abs_error"]) for r in resolved], samples[2])


if __name__ == "__main__":
    main()
