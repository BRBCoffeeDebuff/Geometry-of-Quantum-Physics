"""43I. Finite spin rotations and small geodesic triangles."""
from math import ceil, pi, sqrt, log, exp
import numpy as np
from common import save
from twodrives import measure, rot, x, y

A = np.array([.5, .5, 0.])
B = np.array([2/3, 1/6, 1/6])
TURN = 2*pi*sqrt(2)


def trial(label, w, angle=TURN, amp=1., n=256, d=12):
    parts = [measure("copy", n=n, d=d, amp=amp*sqrt(p), beta=angle*sqrt(p)) for p in w if p]
    blank = np.prod([r["blank"] for r in parts])
    energy = sum(r["energy"] for r in parts)
    pred = .25*amp**2*(1-w@np.cos(angle*np.sqrt(w)))
    return dict(case=label, angle=angle, amplitude=amp, grid=n, depth=d, blank=blank,
                energy=energy, theory=pred, error=abs(energy-pred))


def triangle(name, w, t, shear, dilation):
    # Numerically measure the shortest path on the product SU(2) in a local chart.
    # The second vector has an extra x component and rescaled y component.
    gamma = 1/(8*pi)
    flat = gamma*((1-shear)**2+dilation**2)*t*t
    area2 = gamma**2*dilation**2
    delta = np.hypot(shear, dilation)
    axis = (shear*x+dilation*y)/delta
    dist = 0.
    for p in w:
        M = rot(x, -t*sqrt(p)) @ rot(axis, delta*t*sqrt(p))
        phase = np.angle(np.linalg.eigvals(M))
        dist += 2*gamma*(phase@phase)
    return dict(case=name, t=t, shear=shear, dilation=dilation, distance2=dist,
                flat=flat, estimated=3*(flat-dist)/(t**4*area2), limit=2*pi*(w@w))


def main():
    models = [("A", A), ("B", B), ("one-spin", np.ones(1))]
    data = [trial(name, w, angle=b) for b in (TURN, TURN/2, pi, 0.) for name, w in models]
    assert max(r["error"] for r in data) < 1e-9 and abs(data[0]["blank"]-1)<1e-9
    assert data[1]["blank"] < .96
    save("framecurve-data", data)
    scan = [trial(name, w, angle=b, n=128, d=10) for name, w in models
            for b in np.linspace(0, 1.3*TURN, 105)]
    save("framecurve-angles", scan)
    conv = [trial("Fourier", B, d=12, n=n) for n in (24, 26, 28, 32, 40, 64, 128, 256)]
    conv += [trial("levels", B, d=d) for d in (1,2,3,4,6,8,12,24)]
    conv += [trial("pulse", B, amp=2.**(-j)) for j in range(9)]
    assert abs(conv[15]["blank"]-data[1]["blank"]) < 1e-9
    save("framecurve-resolution", conv)
    triangles = [triangle(name, w, t, a, b) for name, w in models[:2]
                 for a, b in [(0., 1.), (.34, 1.73)]
                 for t in (1., .5, .25, .125, .0625, .03125, .015625, .0078125)]
    for r in triangles:
        if r["t"] < .008:
            assert abs(r["estimated"]-pi) < 1e-4
    save("framecurve-triangles", triangles)
    gap = 1-data[1]["blank"]
    budgets = []
    for bias in (0., .01, .02, .04):
        assert gap/2 > bias
        n = ceil(log(100)/(2*(gap/2-bias)**2))
        budgets.append(dict(bias=bias, trials=n, midpoint=1-gap/2,
                            max_tail=exp(-2*n*(gap/2-bias)**2)))
    save("framecurve-sampling", budgets)
    print(data[:3], budgets[2], triangles[-1])


if __name__ == "__main__":
    main()
