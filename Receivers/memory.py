"""One accelerating charge. Dimensionless times and retarded radiation. No endpoint-driven spectra."""
import numpy as np
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss
from common import save

A = (0, 2, 7, 9)
B = (0, 4, 5, 9)
W = np.pi/2


def schedule(starts, stop=False, step=.1):
    t = tuple(starts)+((12,) if stop else ())
    return np.array(t), np.array([step]*4+([-4*step] if stop else []))


def orbit(t, starts, stop=False, step=.1, smooth=False):
    t = np.asarray(t)
    x, beta, acc = [np.zeros_like(t, dtype=float) for _ in range(3)]
    for at, dv in zip(*schedule(starts, stop, step)):
        q = t-at
        r = q.clip(0., 1.)
        if smooth:
            beta += dv*(3*r*r-2*r**3)
            acc += dv*6*r*(1-r)
            x += dv*(r**3-r**4/2+np.maximum(0., q-1))
        else:
            beta += dv*r
            acc += dv*((q >= 0) & (q < 1))
            x += dv*(r*r/2+np.maximum(0., q-1))
    return x, beta, acc


def gauss(n, lo, hi):
    v, w = leggauss(n)
    return (lo+hi)/2+(hi-lo)*v/2, (hi-lo)*w/2


def emitted(starts, mu, stop=False, step=.1, smooth=False, n=32):
    t0, _ = schedule(starts, stop, step)
    v, w = gauss(n, 0, 1)
    t = (t0[:, None]+v).ravel()
    x, beta, acc = orbit(t, starts, stop, step, smooth)
    u = t-mu*x
    jac = 1-mu*beta
    du = np.tile(w, len(t0))*jac
    field = np.sqrt(1-mu**2)*acc/jac**3
    return u, field, du


def spectrum(case, mu, freq, stop=False, step=.1, smooth=False, n=32):
    u, f, du = emitted(case, mu, stop, step, smooth, n)
    return np.exp(1j*np.outer(freq, u)) @ (f*du)


def transverse(starts, freq, stop=False, step=.1):
    t0, jump = schedule(starts, stop, step)
    return np.sinc(freq/(2*np.pi))*(np.exp(1j*np.outer(freq, t0+.5)) @ jump)


def band(case, stop=False, step=.1, smooth=False, n=16):
    mu, wm = gauss(n, -.005, .005)
    nu, wn = gauss(n, W-.01, W+.01)
    f = np.array([spectrum(case, x, nu, stop, step, smooth, n) for x in mu])
    power = abs(f)**2
    return ((wm @ power @ wn)/(.01*.02*(4*step)**2),
            wm @ power @ (wn/nu)/(.01*np.pi), power.min(), power.max())


def far_meter(case, mu, freq, radius):
    # Exact finite-radius Lienard-Wiechert field, both terms, projected on fixed e_theta.
    local, wt = gauss(40, 0, 1)
    times = (local+np.arange(-1, 11)[:, None]).ravel()
    x, beta, acc = orbit(times, case)
    r = np.sqrt(radius**2+x**2-2*radius*mu*x)
    u = times+(x**2-2*radius*mu*x)/(r+radius)
    co = (mu*radius-x)/r
    si = np.sqrt(1-mu**2)*radius/r
    den = 1-co*beta
    vel = (1-beta**2)*radius/(r*r*den**3)
    rad = (radius/r)*acc/den**3
    # Local ray (si,0,co) and global polarization (mu,0,-sin theta).
    ex = si*(vel+co*rad)
    ez = (co-beta)*vel-si**2*rad
    field = mu*ex-np.sqrt(1-mu**2)*ez
    return np.exp(1j*np.outer(freq, u)) @ (field*np.tile(wt, 12)*den)


def moments():
    rows, checks, curves, ranges = [], [], [], []
    freq = np.linspace(0, 6., 601)
    for stop in (False, True):
        for name, case in (("A", A), ("B", B)):
            for mu in (-.85, -.005, 0., .005, .37, .85):
                u, f, du = emitted(case, mu, stop)
                end = 13 if stop else 10
                x, v, _ = orbit(end, case, stop)
                m0, m1, energy = f @ du, (u*f) @ du, (f*f) @ du
                q = np.sqrt(1-mu**2)
                assert abs(m0-q*v/(1-mu*v)) < 1e-10
                assert abs(m1-((end-mu*x)*m0-q*x)) < 1e-10
                rows.append(dict(motion=name, brake=int(stop), mu=mu, x=float(x), beta=float(v),
                                 M0=m0, M1=m1, energy=energy, M2=(u*u*f) @ du))
            z = spectrum(case, 0, freq, stop)
            assert abs(z-transverse(case, freq, stop)).max() < 1e-10
            for omega, power in zip(freq, abs(z)**2):
                curves.append(dict(motion=name, brake=int(stop), nu=omega, power=power))
            for step, smooth in ((.1, False), (.08, False), (.1, True)):
                values = []
                for n in (6, 12, 24):
                    score, action, lo, hi = band(case, stop, step, smooth, n)
                    checks.append(dict(motion=name, brake=int(stop), step=step, smooth=int(smooth),
                                       order=n, score=score, action=action, smallest=lo, largest=hi))
                    values.append(score)
                assert abs(values[-1]-values[-2]) < 1e-9
            if not stop:
                for r in (100., 1000., 10000., 100000.):
                    nu = np.array([0., W-.01, W, W+.01])
                    for mu in (0., .005, .37):
                        y = far_meter(case, mu, nu, r)
                        target = spectrum(case, mu, nu)
                        ranges.append(dict(motion=name, mu=mu, radius=r,
                                           kick_error=abs(y[0]-target[0]),
                                           largest_amplitude_error=max(abs(y-target))))
    for i in range(0, len(rows), 12):
        for j in range(6):
            for col in ("x", "beta", "M0", "M1", "energy"):
                assert abs(rows[i+j][col]-rows[i+j+6][col]) < 1e-10
    save("memory-data", rows)
    save("memory-band", checks)
    save("memory-curve", curves)
    save("memory-range", ranges)


def finite_steps():
    rows = []
    for name, case in (("A", A), ("B", B), ("altered", (0, 2, 6, 9))):
        for mu in (0., .37):
            freq = np.array([0., W, 2.25])
            ref = spectrum(case, mu, freq)
            for n in (16, 64, 256, 1024):
                t = (np.arange(n*10)+.5)/n
                x, beta, acc = orbit(t, case)
                # Piecewise constant beta on short cells, visible change of apparent velocity.
                v1 = (beta+acc/(2*n))/(1-mu*(beta+acc/(2*n)))
                v0 = (beta-acc/(2*n))/(1-mu*(beta-acc/(2*n)))
                y = np.exp(1j*np.outer(freq, t-mu*x)) @ (v1-v0)*np.sqrt(1-mu**2)
                rows.append(dict(motion=name, mu=mu, n=n, amplitude_error=max(abs(y-ref)),
                                 displacement=beta.sum()/n, memory=y[0].real))
    save("memory-step", rows)


def log_kernel(delta):
    def h(v):
        return v*v*np.log(abs(v)) if v else 0.
    return .5*(h(delta+1)+h(delta-1)-2*h(delta))-1.5


def full_action():
    rows, ir = [], []
    for name, case in (("A", A), ("B", B)):
        t0, v = schedule(case, True)
        exact = -sum(v[i]*v[j]*log_kernel(int(abs(t-s))) for i, t in enumerate(t0)
                     for j, s in enumerate(t0))/np.pi
        # Spectrum breaks into 2-pi cells with a rational tail. No analytic kernel used.
        nu, wt = gauss(96, 0., 2*np.pi)
        base = abs(transverse(case, nu, True))**2*nu**2
        for blocks in (10, 100, 1000, 5000):
            value = ((base*wt) @ (1/(nu[:, None]+2*np.pi*np.arange(blocks))**3).sum(axis=1))/np.pi
            upper = 2*(2*sum(abs(v)))**2/(2*np.pi*blocks)**2/np.pi
            rows.append(dict(motion=name, periods=blocks, log_formula=exact, spectral=value,
                             truncation_bound=upper, gap=exact-value))
            assert -1e-10 < exact-value < upper+1e-10
        assert abs(exact-value) < 1e-5
        for stop in (False, True):
            for floor in (.1, .01, .001, .0001, .00001):
                def integrand(s):
                    return abs(transverse(case, np.array([np.exp(s)]), stop)[0])**2/np.pi
                value = quad(integrand, np.log(floor), np.log(6.), epsabs=1e-12, epsrel=1e-12)[0]
                ir.append(dict(motion=name, brake=int(stop), floor=floor, upper=6., action=value))
    save("memory-full", rows)
    save("memory-ir", ir)


def trial():
    rng = np.random.default_rng(3214000)
    rows = []
    n = 2048
    for name, first, second, bias0, bias1 in (("pair", A, B, .03, -.03),
                                              ("same", A, A, 0., .03), ("drift", A, A, 0., .18)):
        def sample(case, bias):
            score = min(1., band(case, n=24)[0])
            # Bernoulli encoding of a bounded meter reading, after an adverse offset.
            return score, int(np.sum(rng.uniform(size=n) < np.clip(score+bias, 0, 1)))
        p, a = sample(first, bias0)
        q, b = sample(second, bias1)
        rows.append(dict(model=name, n=n, first_score=p, second_score=q, first_bias=bias0,
                         second_bias=bias1, first_count=a, second_count=b, gap=(b-a)/n,
                         reject=int((b-a)/n > .14), size=np.exp(-n*.08**2), miss=np.exp(-n*.10**2)))
    save("memory-test", rows)


if __name__ == "__main__":
    moments()
    finite_steps()
    full_action()
    trial()
