"""43J. Neighboring-ray overlap via occupied-to-empty scattering blocks."""
from math import pi, cos, sin, sqrt, ceil, log, exp
import numpy as np
from common import save
from twodrives import rot, block, x
from framecurve import A, B


def profile(t, key):
    return {"first": np.cos(t), "offset": 1.4+np.cos(t), "second": np.cos(2*t),
            "held": np.cos(t)+.3*np.sin(2*t)-.45*np.cos(3*t)}[key]


def pulse_data(key):
    n = 600
    t = np.arange(n)*2*pi/n
    f = profile(t, key)
    h = np.fft.ifft(f)[np.add.outer(np.arange(5), np.arange(5))+1]
    w = np.linalg.svd(h, compute_uv=False)**2
    dd = f[:,None]-f[None,:]
    gap = 4*np.sin((t[:,None]-t[None,:])/2)**2
    np.fill_diagonal(gap, 1.)
    # Near the diagonal the fourth difference integrand vanishes.
    # For the quadratic integrand its diagonal limit is f'(t)^2.
    d4 = 2*pi*np.mean(dd**4/gap)
    q = dd**2/gap
    df = (8*(profile(t+.001,key)-profile(t-.001,key))
          -profile(t+.002,key)+profile(t-.002,key))/.012
    np.fill_diagonal(q,df**2)
    a = 2*pi*np.mean(q)
    purity = w@w/w.sum()**2
    assert abs(a-4*pi*w.sum()) < 1e-10
    assert abs(2*pi*d4/a**2-3*purity) < 1e-10
    return dict(shape=key, A=a, D4=d4, variance=.5*w.sum(), purity=purity,
                scale=sqrt(.5*w.sum()))


def excitation(w, key, scale, r, theta, n, d):
    # Each copy undergoes a full preparation and inverse preparation.
    t = np.arange(n)*2*pi/n
    a = r*profile(t, key)/scale
    axis = np.array([cos(theta),sin(theta),0.])
    logp = 0.
    for weight in w:
        if weight == 0:
            continue
        angles = sqrt(weight)*a
        U = rot(x, -angles)@rot(axis, angles)
        H = block(np.fft.ifft(U,axis=0),np.arange(d),np.arange(-d,0))
        s = np.linalg.svd(H, compute_uv=False)
        logp += np.log1p(-s**2).sum()
    return -np.expm1(logp)


def measure(label, w, key, r=.01, theta=.001, n=160, d=14):
    q = properties[key]
    def speed(rad, step):
        return excitation(w, key, q["scale"], rad, step, n, d)/step**2
    def estimator(rad):
        # Symmetric angular difference error O(step^2), then radial error O(rad^2).
        g = (4*speed(rad,theta/2)-speed(rad,theta))/3
        return 3*(1-g/rad**2)/rad**2
    raw = 3*(1-speed(r,theta)/r**2)/r**2
    curv = (4*estimator(r/2)-estimator(r))/3
    theory = 3*np.dot(w,w)*q["purity"]
    return dict(case=label, shape=key, radius=r, angle=theta, grid=n, depth=d, raw=raw,
                curvature=curv, predicted=theory, error=abs(curv-theory))


def main():
    global properties
    properties = {k:pulse_data(k) for k in ("first","second","offset","held")}
    save("pulsecurve-shapes", list(properties.values()))
    examples = [("spin",[1.]),("A",A),("B",B)]
    rows = [measure(label,w,k) for label,w in examples for k in properties]
    save("pulsecurve-data",rows)
    print("max curvature error",max(r["error"] for r in rows))
    assert max(r["error"] for r in rows)<1e-5
    conv = [measure("radius",[1.],"held",r=r) for r in (.5,.25,.125,.05,.025,.01,.005,.002)]
    conv += [measure("angle",[1.],"held",theta=e) for e in (.3,.1,.03,.01,.003,.001,.0003)]
    conv += [measure("grid",[1.],"held",n=n) for n in (28,30,32,36,48,96,192)]
    conv += [measure("depth",[1.],"held",d=d) for d in (1,2,3,4,5,6,8,12,16)]
    save("pulsecurve-resolution",conv)
    curve = []
    for label,w in examples:
        for k in ("first","second"):
            for r in np.linspace(0.,2.,41):
                q = properties[k]
                prob = 1-excitation(w,k,q["scale"],r,pi/2,256,24)
                curve.append(dict(case=label, shape=k, radius=r, blank=prob, free=exp(-2*r*r)))
    save("pulsecurve-finite",curve)
    refs = [r for r in curve if r["radius"]==1.]
    print(refs)
    lo,hi = sorted(r["blank"] for r in refs if r["case"]=="spin")
    designs = []
    for ratio in (0.,.05,.1,.2):
        bias = ratio*(hi-lo)
        gap = (hi-lo)/2-bias
        shots = ceil(log(100)/(2*gap**2))
        designs.append(dict(bias=bias, shots=shots, threshold=(hi+lo)/2, tail=exp(-2*shots*gap**2)))
    save("pulsecurve-sampling",designs)
    print(designs[2])


if __name__ == "__main__":
    main()
