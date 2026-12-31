"""27R. Separate calibration accuracy, law, digitizer resolution, and held-out rays."""
from math import sqrt, pi, exp, sinh, cos, ceil, log
import numpy as np
from scipy.integrate import quad
from scipy.special import ndtr
from join import save
from narrow import g

SEED = 271800
PRIMARY = .2
STEPS = [.4, .2, .1, .05]
BANDS = [.56, .2, 1., 1.6]


def integral(f, bounds=(-np.inf, np.inf)):
    return quad(f, *bounds, epsabs=1e-12, epsrel=1e-12, limit=180)[0]


def differences():
    rows = []
    for var in [1., 1.04]:
        for n in range(8):
            d = 2.**(-n)
            a = exp(-d*d/(8*var))
            normD2 = 2*(1-a)/d**2
            qdiff2 = 2*(var-(var-d*d/4)*a)
            residual2 = normD2 + var/4 - a/2

            def values(x):
                u, v = g(x,0,sqrt(var)), g(x,d,sqrt(var))
                return (v-u)/d, x*u, (x-d)*v

            def check(x):
                r, u, v = values(x)
                return np.array([r*r,(u-v)**2,(r-u/2)**2,r*(u+v)])

            ref = [normD2, qdiff2, residual2, a]
            numeric = [integral(lambda x: check(x)[k]) for k in range(4)]
            err = np.max(np.abs(np.array(numeric)-ref))
            assert err < 1.e-9
            if var == 1.:
                assert normD2 <= .25 and qdiff2 <= d*d and residual2 <= d*d/4
            rows.append(dict(variance=var, separation=d, affinity=a, secant_squared=normD2,
                             q_difference_squared=qdiff2, residual_squared=residual2,
                             ideal_bound_squared=d*d/4, quad_max_error=err))
    assert residual2 > d*d/4
    save("gain-slope",rows)


def reflected(x,b):
    t = b*b/4
    c = sqrt(t/sinh(t))
    odd = (g(x,b)-g(x,-b))/sqrt(-2*np.expm1(-2*t))
    return 2*c*odd-x*g(x)


def finite():
    rows = []
    for b in BANDS:
        # Direct weighted least squares with numerical inner products.
        for n in [160,320]:
            u,w = np.polynomial.legendre.leggauss(n)
            x, w = 12*u,12*w
            design = np.array([g(x,-b),g(x,b)]).T
            data = np.column_stack([design,x*g(x)])
            coef = np.linalg.lstsq(design*np.sqrt(w[:,None]),data*np.sqrt(w[:,None]),rcond=None)[0]
            out = 2*design@coef-data
            err = np.max(np.abs(out[:,:2]-design))
            sqnorm = (w @ out[:,2]**2)
            assert err < 1.e-11 and abs(sqnorm-1) < 1.e-10
            for refl in [False,True]:
                analytic = integral(lambda x: (reflected(x,b) if refl else x*g(x))**2,(-.5,.5))
                z = u/2
                v = np.array([g(z,-b),g(z,b)]).T
                y = z*g(z)
                estimate = (w/24)@((2*v@coef[:,2]-y if refl else y)**2)
                assert abs(analytic-estimate) < 1.e-10
                rows.append(dict(center=b,n=n,reflection=int(refl),probe_error=err,
                                 norm2=sqnorm,central=analytic,by_projection=estimate))
    save("gain-span",rows)


def cell(y,h,jitter,tail,n):
    # Integrate normal density times the two randomized endpoint weights in each cell.
    m = ceil(tail/h)
    grid = h*np.arange(-m,m+1)
    t,w = np.polynomial.legendre.leggauss(n)
    t = (t+1)/2
    x = grid[:-1,None]+h*t
    d = h*w/2*np.exp(-.5*(x-y)**2)/sqrt(2*pi)
    mass = np.zeros(grid.size)
    mass[1:] += d@t
    mass[:-1] += d@(1-t)
    added = mass@(grid-y)**2+jitter**2/3-1
    high = (mass@np.cos(2*pi*grid/h))*np.sinc(2*jitter/h)
    low = (mass@np.cos(grid))*np.sinc(jitter/pi)
    theory = np.sinc(2*jitter/h)
    fine_bands = (ndtr(grid+jitter-y)-ndtr(grid-jitter-y)).sum()
    # The rounded, jittered law puts at least the truncated input mass on this set.
    lower = (ndtr(m*h-y)-ndtr(-m*h-y))-fine_bands
    coarse = cos(y)*exp(-.5)
    if tail==12 and n>=8:
        assert abs(mass.sum()-1)<1.e-13 and abs(mass@grid-y)<1.e-12
        assert -1.e-13 <= added <= h*h/4+jitter**2/3
        assert abs(high-theory)<1.e-12
        assert abs(low-coarse) <= h*h/8+jitter**2/6+1.e-13
    return dict(y=y,h=h,jitter=jitter,tail=tail,n=n,mass=mass.sum(),mean=mass@grid,
                excess_variance=added,harmonic=high,gaussian_harmonic=cos(2*pi*y/h)*exp(-2*pi*pi/h**2),
                prediction=theory,coarse=low,coarse_gaussian=coarse,TV_lower=lower)


def simulate():
    rng = np.random.default_rng(SEED)
    rows = []
    h = PRIMARY
    for y in [0., .37]:
        for rule in ["normal","wide","rounded","jittered"]:
            x = rng.normal(y,1.,20_000)
            if rule=="wide":
                x = y+(x-y)*sqrt(1.04)
            if rule in ("rounded","jittered"):
                z = x/h
                k = np.floor(z)
                x = h*(k+(rng.random(x.size)<z-k))
                if rule=="jittered":
                    x += rng.uniform(-h**3,h**3,x.size)
            score = np.cos(2*pi*x/h)
            for n in [10_000,20_000]:
                rows.append(dict(seed=SEED,y=y,rule=rule,n=n,missed=0,mean=x[:n].mean(),
                                 variance=x[:n].var(ddof=1),harmonic=score[:n].mean(),
                                 standard_error=score[:n].std(ddof=1)/sqrt(n)))
    gap = np.sinc(2*h*h)-exp(-2*pi*pi/h**2)-2*.01
    need = ceil(2*(sqrt(log(100))+sqrt(log(20)))**2/gap**2)
    print("Primary conservative gap and launches",gap,need)
    save("gain-trials",rows)


if __name__=="__main__":
    differences()
    finite()
    save("gain-grid",[cell(y,h,j,tail,n) for y in [0.,.37] for h in STEPS
                      for j in [0.,h**3] for tail in [6,9,12] for n in [2,4,8,16]])
    simulate()
