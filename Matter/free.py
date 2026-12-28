"""Unitary free-packet imaging and kick interferometer. Run on Python 3.12."""
from pathlib import Path
from math import pi, exp, sqrt, ceil
import csv
import numpy as np
from scipy.integrate import quad_vec

ROOT = Path(__file__).resolve().parent
TOL = 1e-8


def save(name, rows):
    with (ROOT / (name + ".csv")).open("w", newline="") as f:
        writer = csv.DictWriter(f, rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        for r in rows:
            writer.writerow({k: f"{v:.14g}" if isinstance(v, (float, np.floating)) else v
                             for k, v in r.items()})


def match(beta, double):
    a = beta * exp(-beta**2 / 2)
    b = (1 - exp(-2 * beta**2)) / 2
    if double:
        a -= beta * exp(-2 * beta**2)
        b += (1 - exp(-8 * beta**2)) / 8 - (exp(-beta**2 / 2) - exp(-4.5 * beta**2)) / 2
    return -2*a/b


A1, A3 = match(1, False), match(3, True)
assert abs(6*A3) < 1


def omega(k, law):
    w = k**2 / 2
    if law == "ordinary":
        return w
    if law == "single":
        return w + A1*(1 - np.cos(k))
    if law == "convex":
        return w + A3*((1 - np.cos(3*k))/3 - (1 - np.cos(6*k))/12)
    if law == "cubic":
        return w + 0.025*(k**3-3*k)
    if law == "quartic":
        return w + 0.02*k**4
    raise ValueError(law)


def velocity(k, law):
    if law == "ordinary":
        return k
    if law == "single":
        return k + A1*np.sin(k)
    if law == "convex":
        return k + A3*(np.sin(3*k) - np.sin(6*k)/2)
    if law == "cubic":
        return k + 0.075*(k**2-1)
    if law == "quartic":
        return k + 0.08*k**3
    raise ValueError(law)


def mean(f):
    value, error = quad_vec(lambda y: exp(-y*y/2)/sqrt(2*pi)*f(y), -13, 13,
                            epsabs=1e-12, epsrel=2e-13)
    assert error < 1e-9
    return value


def reference(q, law, chirp):
    def integrand(y):
        v = velocity(y+q, law)
        return np.array([v, y*v, v*v])
    a, b, second = mean(integrand)
    D = second-a*a
    widths = [0.25+4*chirp**2-4*chirp*b*t+D*t*t for t in range(3)]
    return a, b, D, np.array(widths)


def coherence(q, law, step, broken):
    # Spectrum after a missing final kick is displaced by -step.
    delta = step if broken else 0

    def lag(y):
        k = q + y - delta/2
        return ((omega(k+delta+step, law)+omega(k+delta-step, law))/2
                - omega(k, law))
    return exp(-delta**2/8)*mean(lambda y: np.exp(-1j*lag(y)))


def position(f):
    return np.fft.fftshift(np.fft.ifft(np.fft.ifftshift(f), norm="ortho"))


def momentum(f):
    return np.fft.fftshift(np.fft.fft(np.fft.ifftshift(f), norm="ortho"))


def grid(h, divisions, margin):
    dk = h/divisions
    size = 2*ceil((3*h+margin)/dk)
    index = np.arange(-size//2, size//2)
    return index*dk, index*(2*pi/(size*dk))


def kick(f, x, amount):
    return momentum(position(f)*np.exp(1j*amount*x))


def fly(f, k, law, t):
    return f*np.exp(-1j*t*omega(k, law))


def recoil(base, x, k, law, step, broken):
    arm = kick(base, x, step)
    arm = kick(fly(arm, k, law, .5), x, -2*step)
    arm = fly(arm, k, law, .5)
    if not broken:
        arm = kick(arm, x, step)
    return np.vdot(fly(base, k, law, 1), arm), abs(np.vdot(arm, arm)-1)


def images(k, x, q, law, chirp):
    # Prepared amplitudes, propagated without any velocity or centroid formula.
    y = k-q
    amp = np.exp(-y*y/4 + 1j*chirp*y*y)
    centers = np.zeros((3, 3))
    widths = np.zeros_like(centers)
    image = []
    power = 0.
    for i, sign in enumerate((0, 1, -1)):
        f = amp*(1+sign*y)
        f /= np.linalg.norm(f)
        if not sign:
            base = f
        for t in range(3):
            p = abs(position(fly(f, k, law, t)))**2
            power = max(power, abs(p.sum()-1))
            centers[i,t] = x @ p
            widths[i,t] = (x-centers[i,t])**2 @ p
            if t == 1:
                image.append(p/(x[1]-x[0]))
    slopes = centers[:,1]-centers[:,0]
    b = (slopes[1]-slopes[2])/2
    D = (widths[0,2]-2*widths[0,1]+widths[0,0])/2
    return (base, centers, widths, slopes[0], b, D, power, np.array(image).T)


def study():
    rows, recoils, shapes, distance, refinement = [], [], [], [], []
    final = (512, 14)
    for divisions, margin in [(16,14), (32,14), (64,14), (128,14),
                              (512,4), (512,6), (512,10), final]:
        report = (divisions, margin) == final
        ep = em = ec = er = 0.
        for beta, law in [(1,"ordinary"), (1,"single"), (3,"ordinary"), (3,"convex"),
                          (1,"cubic"), (1,"quartic")]:
            h = 2*pi/beta
            k, x = grid(h, divisions, margin)
            stress = law in ("cubic", "quartic")
            for launch, chirp in ([(0,0)] if stress else [(-1,0),(0,0),(1,0),(0,.35)]):
                q = launch*h
                meta = dict(law=law, beta=beta, launch=launch, chirp=chirp)
                base, centers, widths, a, b, D, power, image = images(k,x,q,law,chirp)
                ar, br, Dr, wr = reference(q,law,chirp)
                e2 = D-b*b
                ep = max(ep, power)
                em = max(em, abs(a-ar), abs(b-br), abs(D-Dr), max(abs(widths[0]-wr)),
                         max(abs(centers[0]-np.arange(3)*ar)))
                er = max(er, abs(e2-(Dr-br*br)))
                if report:
                    rows.append(dict(**meta, a=a, b=b, D=D, residual2=e2, W0=widths[0,0],
                                     W1=widths[0,1], W2=widths[0,2], u_plus=centers[1,1]-centers[1,0],
                                     u_minus=centers[2,1]-centers[2,0], reference_b=br))
                    if not stress and not chirp:
                        assert max(abs(a-q),abs(D-1),abs(widths[0,1]-1.25)) < TOL
                    if law == "ordinary":
                        assert abs(e2) < TOL
                if chirp or launch:
                    continue
                if report:
                    if not stress:
                        for xx, (p, plus, minus) in zip(x, image):
                            if abs(xx) < 12:
                                shapes.append(dict(law=law,beta=beta,x=xx,base=p,plus=plus,minus=minus))
                    for t in (.02, 1.):
                        y = k-q
                        f = fly(base, k, law, t)
                        g = base*np.exp(-1j*t*(a*y+b*y*y/2))
                        # Remove overall phase and use a stable expression near equality.
                        z = np.vdot(g, f)
                        dist = np.linalg.norm(f-g*z/abs(z))*sqrt((1+abs(z))/2)
                        bound = t*sqrt(max(0,e2)/3)
                        assert dist <= bound + TOL
                        distance.append(dict(law=law,beta=beta,t=t,trace_distance=dist,
                                             upper=bound,upper2_raw=t*t*e2/3))
                if stress:
                    continue
                for multiple, broken in [(1,False),(2,False),(.5,False),(1,True)]:
                    step = h*multiple
                    z, err = recoil(base,x,k,law,step,broken)
                    ref = coherence(q, law, step, broken)
                    standard = np.exp(-.5j*step**2)
                    change = abs(z-standard)
                    ep, ec = max(ep,err), max(ec,abs(z-ref))
                    if report:
                        if not broken and (multiple != .5 or law == "ordinary"):
                            assert change < TOL
                        if not broken and multiple == .5 and law != "ordinary":
                            assert change > .001
                        if broken and beta == 1 and law == "ordinary":
                            assert change > .1
                        recoils.append(dict(law=law,beta=beta,multiple=multiple,broken=int(broken),
                                            real=z.real,imag=z.imag,complex_difference=change,
                                            plus_at_zero=(1+z.real)/2,quadrature=(1+z.imag)/2,
                                            error=abs(z-ref)))
        refinement.append(dict(divisions=divisions,margin=margin,power=ep,moments=em,
                               squared_residual=er,coherence=ec))
        if report:
            assert max(ep,em,ec,er) < TOL, refinement[-1]
    for name, out in [("packets",rows),("kicks",recoils),("profiles",shapes),
                      ("prediction",distance),("free-refinement",refinement)]:
        save(name, out)
    print("Matching amplitudes", A1, A3, "curvature floor", 1-6*abs(A3))
    print("Max errors", refinement[-1])


if __name__ == "__main__":
    study()
