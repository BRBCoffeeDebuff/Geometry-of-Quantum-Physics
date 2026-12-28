"""Fixed interval smears for a one-particle signal. Time and frequency calculations."""
import numpy as np
from scipy.special import spherical_jn
from math import factorial, pi
from regions import grid, save


def physical(m):
    # Fractional Sobolev norm on the whole line. Include the exterior of (-1,1).
    u, w = grid(80)
    t, w = 2*u-1, 2*w
    f = (1-t*t)**m
    g = t*f

    def variance(y, deriv):
        divide = np.subtract.outer(t,t)
        np.fill_diagonal(divide, 1)
        dif = np.subtract.outer(y,y)/divide
        np.fill_diagonal(dif, deriv)
        return .5*w@(dif*dif)@w+2*w@(y*y/(1-t*t))

    fp = -2*m*t*(1-t*t)**(m-1)
    a, b = variance(f, fp), variance(g, f+t*fp)
    c = pi*w@(f*f)
    F = 2/(1+1j*t)**2
    return np.array([a, b, c, (w@(f*F)).real, (1j*(w@(g*F))).real])


def spectrum(m, cutoff, order):
    # Real Fourier amplitude fhat=F, ghat=i G, with sign convention +i wt.
    u, w = grid(order)
    x = ((np.arange(cutoff//4)[:,None]+u)*4).ravel()
    weights = np.tile(4*w, cutoff//4)*x
    pref = (2**(m+1)*factorial(m))*x**(-m)
    F, G = pref*spherical_jn(m, x), pref*spherical_jn(m+1, x)
    y = np.exp(-x)
    obs = np.array([weights@(F*F), weights@(G*G), 2*weights@(F*G),
                    2*weights@(F*y), 2*weights@(G*y)])
    # Excitation frequencies for the two normalized purification directions.
    a,b,c = obs[:3]
    k = (b/a)**.25
    plus = (k*F+G/k)**2
    minus = (k*F-G/k)**2
    energies = [weights@(x*s)/(weights@s) for s in [plus,minus]]
    return obs, energies


def inputs(m):
    a,b,c,X,Y = physical(m)
    k = (b/a)**.25
    n = np.sqrt(a*b)/c-.5
    r = n/(n+1)
    u = (k*X+Y/k)/np.sqrt(2*c*(1+n))
    v = (k*X-Y/k)/np.sqrt(2*c*n)
    assert 0 < r < 1 and u*u+v*v <= 1
    return r, u, v


if __name__ == "__main__":
    checks, rows = [], []
    for m in (3,2,5):
        ref = physical(m)
        r,u,v = inputs(m)
        for cutoff, order in [(32,24), (128,24), (512,24), (2048,4), (2048,8), (2048,24)]:
            obs, energies = spectrum(m, cutoff, order)
            err = max(abs(obs-ref))
            checks.append(dict(power=m, cutoff=cutoff, order=order, max_error=err,
                               plus_frequency=energies[0], minus_frequency=energies[1]))
        assert err < 1e-7
        scale = (1-r)/(-np.log(r))
        rows.append(dict(power=m, variance_f=ref[0], variance_g=ref[1], commutator=ref[2],
                         f_transition=ref[3], ig_transition=ref[4], ratio=r,
                         nbar=r/(1-r), u=u,v=v, residual=1-u*u-v*v,
                         phase_coefficient=scale*(abs(u)/np.sqrt(r)+abs(v))**2,
                         number_coefficient=scale*(u*u/r+v*v),
                         homodyne_coefficient=2*(abs(u)+np.sqrt(r)*abs(v))**2/(1+r)))
        print(m, "input error",err,"r,u,v",r,u,v)
    save("fixed-inputs",rows)
    save("fixed-smears",checks)
