"""Elementary finite bounds for R=tau. Gate counts and controls."""
import numpy as np
from scipy.stats import beta, norm
from regions import save


def closed():
    d = 1.e-4
    X = .6*np.log(1/d)
    c = 1/np.pi**2
    q = np.exp(-X)
    M = 4*c*((X/2-1)/np.sqrt(q)+1)
    P = .5-c*(2*X+4)*np.sqrt(q)
    D = d+q**2/(1-q)
    w = np.sqrt(q/D)
    high = 8*c*np.sqrt(D)/(1-q)*(np.pi/2*np.log(w)+1/w
                     + X/2*(np.pi/2-1/w+1/(3*w**3)))
    low = 2*d*M+P*(P/(P+M))**2
    minus = 24*c*d+(.5-4*c)*(1-8*c)**5
    upper = (np.sqrt(low)+np.sqrt(minus)+np.sqrt(high))**2
    assert low < .00280 and minus < .000267 and high < .0598 and upper < .099

    # Ti_2(z) at z=80. Enclose with alternating terms at 1/z.
    z = 80.
    t = z*z
    outcomes = []
    for endpoint in (0, 1):
        ti = np.pi/2*np.log(z)+1/z-endpoint/(9*z**3)
        I = (.5+4*c*z*ti)/(1+t)
        J = (I+2*c*z*(ti+np.arctan(z)))/(1+t)
        # I2=I1+t I1'. For these bounds only I1 and I2 need endpoints.
        outcomes.append((I, J))
    (imax, jmax), (imin, jmin) = outcomes
    lower = imin**2/jmax
    dark = (imax/jmin-1)/t
    assert lower > .057 and dark < d

    # One fixed homodyne quadrature, best two-sided threshold.
    h = norm.isf(d/2)
    quad = d+2*h*norm.pdf(h)
    bias = 1.e-5
    gates = int(np.ceil(np.log(.025)/np.log1p(-(d-bias))))
    assert 1-.025**(1/gates)+bias <= d < 1-.025**(1/(gates-1))+bias
    # Invert exact one-sided binomial tests. Require 10% for a safety margin.
    lo, hi = 0, gates
    while hi-lo > 1:
        mid = (hi+lo)//2
        if beta.ppf(.025, mid, gates+1-mid)-bias > .10:
            hi = mid
        else:
            lo = mid
    save("local-gates", [dict(d=d, cut=X, upper_low=low, upper_minus=minus,
         upper_high=high, upper=upper, t=t, dark_bound=dark, lower=lower,
         homodyne_z=h, best_quadrature=quad, silent_global_hit=1,
         per_arm_bias=bias, trials_per_arm=gates, reject_if_zero_vacuum_and_hits_at_least=hi)])
    print("Finite bracket", lower, upper, "gates and hits", gates, hi)


if __name__ == "__main__":
    closed()
