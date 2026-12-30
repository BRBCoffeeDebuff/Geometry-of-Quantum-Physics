"""43H. Frequency shell estimate for two oscillators and a soft-band check."""
from math import pi, sqrt, floor, exp, expm1, factorial
import numpy as np
from scipy.integrate import quad

from common import save


def oscillators(freq, energy, levels, lower=None):
    # Input and output cutoffs are deliberately different.
    basis = [(m,n) for m in range(levels) for n in range(levels)
             if m*freq[0]+n*freq[1] <= energy]
    coeff = np.array([.8,.6])
    M = np.zeros(((levels+1)**2, len(basis)))
    for k, pair in enumerate(basis):
        for j, step in enumerate((levels+1,1)):
            idx = pair[0]*(levels+1)+pair[1]
            M[idx+step,k] += sqrt(pair[j]+1)*coeff[j]
            if pair[j]:
                M[idx-step,k] += sqrt(pair[j])*coeff[j]
    op = np.linalg.svd(M, compute_uv=False)[0]
    # Independent tensor construction and eigenvalue comparison.
    a = np.diag(np.sqrt(np.arange(1,levels+1)),1)
    b = np.kron(coeff[0]*a, np.eye(levels+1))+np.kron(np.eye(levels+1), coeff[1]*a)
    ix = [i*(levels+1)+j for i,j in basis]
    X = (b+b.T)[:, ix]
    alt = sqrt(np.linalg.eigvalsh(X.T@X)[-1])
    d = min(freq) if lower is None else lower
    L = floor(energy/d)
    cap = sqrt(L)+sqrt(L+1)
    assert abs(op-alt) < 1e-10
    if lower is None:
        assert op <= cap+1e-10
    return dict(w1=freq[0], w2=freq[1], cap=energy, levels=levels, dimension=len(basis),
                norm=op, independent=alt, lower=d, bound=cap, slack=cap-op)


def soft(eps, order):
    # Unit vacuum strength. Fourier magnitude p^order exp(-p^2/2).
    z = eps*eps
    numerical = eps**(2+2*order)*quad(lambda t:t**(1+2*order)*exp(-z*t*t),0,1)[0]/pi
    exact = (-expm1(-z) if order == 0 else
             sum((-1)**j*z**(j+2)/((j+2)*factorial(j)) for j in range(20)))/(2*pi)
    assert abs(numerical/exact-1) < 1e-8
    # Sum (3) on half-open dyadic shells via a geometric majorant,
    # bounding p by 2d inside each shell and taking the energy cap as 1.
    def majorant(q):
        return eps**q/(2**q-1)
    bound = sqrt(3/(2*pi))*2**order*(majorant(1+order)+2*majorant(.5+order))
    return dict(eps=eps, order=order, integral=numerical, analytic=exact,
                vacuum_norm=sqrt(numerical), shell_upper=bound)


def main():
    rows = [oscillators(w, e, 12) for w in ((1.,2.),(1.,sqrt(2.)),(.75,np.sqrt(3.)))
            for e in (0., .5, 1., 2., 3., 5., 8.)]
    save("lowbands-data", rows)
    conv = [oscillators((1.,sqrt(2.)), 8., k) for k in (2,3,4,6,8,9,10,12)]
    assert abs(conv[-1]["norm"]-conv[-3]["norm"]) < 1e-10
    save("lowbands-depth", conv)
    broken = oscillators((1.,sqrt(2.)), 8., 12, lower=4.)
    assert broken["slack"] < 0
    save("lowbands-control", [broken])
    scales = [soft(2.**(-k), o) for o in (0,1) for k in range(21)]
    save("lowbands-soft", scales)
    # A time-independent projector on the nonvacuum states of another field.
    # Its action on the other's first excitation has norm one.
    proj = np.diag([0.,1.])
    exc = np.array([[0.,1.],[1.,0.]])
    vacuum = np.array([1.,0.])
    ctrl = []
    for r in (.125,.25,.5,1.,2.,4.,8.):
        extra = r*(proj@exc-exc@proj)@vacuum
        ctrl.append(dict(scale=r, blank=np.linalg.norm(r*proj@vacuum),
                         mixed=np.linalg.norm(extra), hole_test=0.))
    save("lowbands-zero", ctrl)
    print("held", conv[-1], "broken", broken["slack"], "soft", scales[20])


if __name__ == "__main__":
    main()
