"""Further checks on the mean-distance identities. Python 3 and NumPy."""
import numpy as np
from math import gamma
from oscillator import save,measure
rng=np.random.default_rng(634121)
rows=[]
for n in [2,3,4,7]:
    N=350000
    X=rng.exponential(size=(N,n));X/=X.sum(1,keepdims=True)
    for scenario in range(4):
        s=np.ones(n) if scenario==0 else rng.uniform(.1,2,n)
        S=s.sum()
        idx,T=measure(X,s)
        rate=np.bincount(idx,minlength=n)/N
        for p in [.5,1.,1.7]:
            C=gamma(n)*gamma(1+p)/gamma(n+p)
            moment=(T*S)**p
            bywin=np.bincount(idx,weights=X[np.arange(N),idx]**p,minlength=n)/N
            err_rate=max(abs(rate-s/S))
            err_moment=abs(moment.mean()-C)
            err_weight=max(abs(bywin-C*(s/S)**(1+p)))
            assert max(err_rate,err_moment,err_weight)<.0045
            rows.append(dict(n=n,scenario=scenario,p=p,probability_error=err_rate,
                   moment_error=err_moment,weighted_identity_error=err_weight))
save('moments.csv',rows)
# Arbitrary continuous symmetric distributions, independent of t.
# Use exact polynomial integration and central differences to check the
# derivative and error bound in the report.
from numpy.polynomial import Polynomial as Poly
tab=[]
for k in range(1,6):
    t=np.linspace(.00001,.99999,2001)
    q=Poly([0,1]);f=(q*(1-q))**k;f=f/f.integ()(1.)
    F=f.integ();G=(q*f).integ()
    K=(1-q)*G+q*G(1-q)
    err=np.max(abs((.5-K.deriv()(t))-F(t)))
    approxerr=np.max(abs((.5-(K(t+1e-6)-K(t-1e-6))/(2e-6))-F(t)))
    delta=np.max(abs(K(t)/(t*(1-t))-.5));gap=np.max(abs(F(t)-t))
    assert err<1e-8 and approxerr<2e-6 and gap<=np.sqrt(delta)
    tab.append(dict(density_power=k,derivative_error=err,finite_difference_error=approxerr,
                    worst_clock_drift=delta,worst_probability_drift=gap,upper_bound=np.sqrt(delta)))
save('derivatives.csv',tab)
print('Additional checks passed.')
