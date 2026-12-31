"""43K. Folded ring versus identical copies, using an occupied projector."""
from math import pi, exp, log, ceil, sqrt
import numpy as np
from twodrives import rot, x, y, block
from common import save

maps = {"power": (2, [0.,0.]), "real": (2, [0.,.45]), "warp": (2, None),
        "complex": (2, [0.,.25+.4j]), "third": (3, [0.,0.,-.32j])}


def folding(t, name):
    d, zeros = maps[name]
    z = np.exp(-1j*t)
    if zeros is None:
        return np.exp(-1j*(d*t+.6*np.sin(t))), d+.6*np.cos(t)
    b, v = np.ones_like(z), np.zeros_like(t)
    for a in zeros:
        b *= (z-a)/(1-np.conj(a)*z)
        v += (1-abs(a)**2)/abs(z-a)**2
    return b, v


def observables(U, depth):
    tab = np.fft.ifft(U, axis=0)
    hi, lo = np.arange(depth),np.arange(-depth,0)
    A = block(tab, hi, lo)
    B = block(tab, lo, hi)
    p = np.linalg.svd(A, compute_uv=False)**2
    energy = np.repeat(hi+.5,2) @ np.sum(abs(A)**2,1)+np.repeat(-lo-.5,2) @ np.sum(abs(B)**2,1)
    return p, np.prod(1-p), energy


def run(name, strength=1., n=512, depth=48):
    d = maps[name][0]
    t = np.arange(n)*2*pi/n
    b, v = folding(t, name)
    s = strength/sqrt(d)
    def matrix(profile):
        return rot(x, -s*profile) @ rot(y, s*profile)
    spec, pb, eb = observables(matrix(b.real),depth)
    ref, p0, e0 = observables(matrix(np.cos(t)),depth)
    extra = np.pad(spec, (0, (d-1)*len(spec)))
    deviation = np.max(abs(extra-np.repeat(ref,d)))
    moment = s**2*np.mean((v*b.imag)**2)/2
    k = np.fft.fftfreq(n,1/n)
    var = sum(.5*k[k>0] @ abs(np.fft.ifft(w)[k>0])**2 for w in (b.real,b.imag))
    leak = -k[k<0] @ abs(np.fft.ifft(b)[k<0])**2
    return dict(map=name, degree=d, strength=strength, grid=n, depth=depth, variance4=4*var,
                leakage=leak, spectral_error=deviation, blank=pb, copies_blank=p0**d,
                copies_energy=d*e0, folded_energy=eb, speed_energy=moment, energy_error=abs(eb-moment))


def main():
    rows = [run(key,a) for key in maps for a in (1.,sqrt(8.))]
    for r in rows:
        assert r["energy_error"] < 1e-8
        assert abs(r["variance4"]-r["degree"]-2*r["leakage"]) < 1e-8
        if r["map"] != "warp":
            assert r["spectral_error"] < 1e-8 and abs(r["blank"]-r["copies_blank"]) < 1e-8
        else:
            assert r["spectral_error"] > 1e-8
    save("foldcopies-data",rows)
    conv = [run("real",sqrt(8.),n=n,depth=32) for n in (64,72,80,96,128,256,512)]
    conv += [run("real",sqrt(8.),depth=j) for j in (4,8,12,16,24,32,48,64)]
    save("foldcopies-resolution",conv)
    scan = [run(key,a,depth=32,n=256) for key in ("power","real","warp")
            for a in np.linspace(0.,4.,33)]
    save("foldcopies-scan",scan)
    # The energy test uses just one axis and resolves parity via a half-period delay.
    # Its signed overlap is positive for the linear coherent drive.
    t = np.arange(256)*2*pi/256
    energy = []
    for d in (1,2,3,4):
        for n,copies in ((1,d),(d,1)):
            f = np.cos(n*t)/sqrt(d)
            _, echo, E = observables(rot(x,np.roll(f,len(t)//2)-f),32)
            _, blank, ep = observables(rot(x,f),32)
            odd = (1-echo**(copies/2))/2
            expected = (1-exp(-.25))/2 if n%2 else 0.
            assert abs(odd-expected)<1e-9
            energy.append(dict(degree=d,harmonic=n,copies=copies,blank=blank**copies,
                               energy=ep*copies,odd=odd,prediction=expected))
    save("foldcopies-energy",energy)
    contrast = (1-exp(-.25))/2
    designs = []
    for frac in (0.,.05,.1,.2):
        gap = contrast*(.5-frac)
        n = ceil(log(100)/(2*gap**2))
        designs.append(dict(bias=contrast*frac, trials=n, threshold=contrast/2,
                            tail=exp(-2*n*gap**2)))
    save("foldcopies-sampling",designs)
    print(designs[2], "max energy error",max(r["energy_error"] for r in rows))


if __name__ == "__main__":
    main()
