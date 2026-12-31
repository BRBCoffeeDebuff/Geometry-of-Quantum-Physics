"""43C. Drive two fermion ladders. The detector sees departure from the sea."""
from math import ceil, exp, log, pi
import numpy as np

from common import save

pauli = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
x, y, z = np.eye(3)
v = np.array([1., 2., 3.])/np.sqrt(14.)
u = np.array([2., -1., 0.])/np.sqrt(5.)


def rot(axis, angle):
    angle = np.asarray(angle)[..., None, None]
    return np.cos(angle/2)*np.eye(2)+1j*np.sin(angle/2)*np.einsum("i,ijk->jk", axis, pauli)


def trajectory(t, beta=pi, a=x, b=y, amp=1., hold=False, mode="echo"):
    f = amp*(np.cos(2*t)+.3*np.sin(3*t) if hold else np.cos(t))
    X, Y = rot(a, f), rot(b, beta)
    if mode == "single":
        return X
    if mode == "broken":
        return Y @ X @ Y.conj().T
    return Y @ X @ Y.conj().T @ rot(a, -f)


def block(coeff, out, inc):
    return coeff[out[:, None]-inc[None, :]].transpose(0, 2, 1, 3).reshape(len(out)*2, -1)


def measure(label, n=256, d=12, **kwargs):
    t = np.arange(n)*2*pi/n
    U = trajectory(t, **kwargs)
    freq = np.fft.ifft(U, axis=0)
    # One physical Fermi edge. Count crossings from negative to positive
    # and the reverse for holes, with no artificial lower-edge source.
    hi, lo = np.arange(d), np.arange(-d, 0)
    B = block(freq, hi, lo)
    C = block(freq, lo, hi)
    blank = np.linalg.det(np.eye(2*d)-B @ B.conj().T).real
    hole_blank = np.linalg.det(np.eye(2*d)-C @ C.conj().T).real
    E = np.sum(np.repeat(hi+.5, 2) @ abs(B)**2)+np.sum(np.repeat(-lo-.5, 2) @ abs(C)**2)
    # Wrong comparison: a finite filled interval with empty levels below.
    bounded = abs(np.linalg.det(block(freq, lo, lo)))**2
    # Independent local derivative via a fourth order stencil.
    h = .0002
    deriv = sum(c*trajectory(t+k*h, **kwargs)
                for k, c in ((-2, 1), (-1, -8), (1, 8), (2, -1)))/(12*h)
    speed = np.sum(abs(deriv)**2)/(2*n)
    return dict(case=label, grid=n, depth=d, angle=kwargs.get("beta", pi), amp=kwargs.get("amp", 1.),
                blank=blank, hole_blank=hole_blank, two_edges=bounded, energy=E, speed=speed,
                difference=abs(E-speed), expected=np.nan)


def main():
    rows = []
    for name, options, exponent in (
        ("single", dict(mode="single"), .125),
        ("single-tilt", dict(mode="single", a=v), .125),
        ("same-axis", dict(b=x), 0.),
        ("inverse", dict(beta=0), 0.),
        ("primary", {}, .5),
        ("reverse", dict(amp=-1), .5),
        ("rotated", dict(a=v, b=u), .5),
        ("half", dict(beta=pi/2), None),
        ("omit-inverse", dict(mode="broken"), .125),
        ("gain", dict(amp=1.1), .605),
        ("held", dict(hold=True, a=v, b=u), 1.135)):
        r = measure(name, d=32, **options)
        if exponent is not None:
            r["expected"] = exp(-exponent)
            assert abs(r["blank"]-r["expected"]) < 1e-9
        assert abs(r["hole_blank"]-r["blank"]) < 1e-9 and r["difference"] < 1e-9
        rows.append(r)
    save("twodrives-data", rows)
    conv = [measure("depth", n=256, d=d, hold=True) for d in (3, 5, 8, 12, 16, 24, 32)]
    conv += [measure("Fourier", n=n, d=12, hold=True) for n in (24, 28, 32, 40, 56, 80, 128, 256)]
    save("twodrives-resolution", conv)
    scan = [measure("scan", beta=b) for b in np.linspace(0, 2*pi, 81)]
    for r in scan:
        assert abs(r["energy"]-.25*(1-np.cos(r["angle"]))) < 1e-9
    save("twodrives-angle", scan)
    strengths = [measure("strength", amp=a, d=22) for a in np.linspace(0, 2, 41)]
    for r in strengths:
        assert abs(r["blank"]-exp(-.5*r["amp"]**2)) < 1e-9
        assert abs(r["two_edges"]-r["blank"]**2) < 1e-9
    save("twodrives-strength", strengths)
    budget = []
    for b in (0., .01, .02, .04, .10):
        gap = (1-exp(-.5))/2-b
        n = ceil(log(100)/(2*gap**2))
        budget.append(dict(bias=b, pulses=n, threshold=(1+exp(-.5))/2,
                           tail=exp(-2*n*gap**2)))
    save("twodrives-sampling", budget)
    print("max speed discrepancy", max(r["difference"] for r in rows), budget[2])


if __name__ == "__main__":
    main()
