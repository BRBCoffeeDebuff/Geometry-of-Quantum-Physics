"""Recording at finite accuracy. Compare causal ramps with a lag bound."""
import numpy as np
from common import save


def primitive(x):
    a = np.abs(x)
    return a*a*(.5*np.log(np.where(a > 0, a, 1))-.75)


def variances(n, lam):
    # Change of measure to the fair sign walk, as in 58R.
    beta = np.arctanh(np.sqrt(-np.expm1(-2*lam/n)))
    mass = np.ones(1)
    v = np.zeros(n)
    for i in range(n):
        e = np.exp(-beta*abs(np.arange(-i, i+1, 2)))
        v[i] = .25*(1-np.exp(-lam*i/n)*(mass@(2*e/(1+e*e))))
        mass = np.convolve(mass, [.5, .5])
    return v


def design(v, rho):
    n = len(v)
    r = np.arange(1, n)
    a = np.r_[0, np.cumsum(v)]
    D = np.maximum(a[n]-a[r]-a[n-r], 0.)
    lower = np.sum((np.maximum(np.sqrt(D)-2*np.sqrt(n)*rho, 0)/(r+1))**2)/np.pi
    if v.mean() <= rho*rho:
        return -1, lower, 0., v.mean(), 0.
    m = min(n, int(3*n*rho*rho/v[-1]))
    if m:
        knots = np.array([0., m, n, 2*n])
        changes = np.array([1./m, -1./m, -1./n, 1./n])
        # The final available bin truncates the last few ramps.
        rms2 = np.dot((1-(np.arange(m)+.5)/m)**2, v[n-1-np.arange(m)])/n
        energy = (n/m+1)*v[-1]
    else:
        knots = np.array([0., .5, 1., n, 2*n])
        changes = np.array([3., -4., 1., -1./n, 1./n])
        rms2 = 0.
        energy = (5*n+1)*v[-1]
    action = v[-1]*(changes@primitive(knots[:, None]-knots)@changes)/np.pi
    return m, lower, action, rms2, energy


def direct(n, lam, m):
    # Generate complex likelihood amplitudes for all words, then the actual
    # derivative on half bins. No independence of the changes is used.
    c = np.sqrt(-np.expm1(-2*lam/n))
    R = np.sqrt(np.array([[1+c, 1-c], [1-c, 1+c]])/2)
    V = np.ones((1, 2))/np.sqrt(2)
    path = np.array([[.5]])
    for _ in range(n-1):
        V = (V[:, None, :]*R).reshape(-1, 2)
        path = np.column_stack((path.repeat(2, axis=0), V[:, 1]**2/(V*V).sum(axis=1)))
    weights = (V*V).sum(axis=1)
    f = np.zeros((len(V), 6*n))
    if m >= 0:
        for j, change in enumerate(np.diff(path).T, 1):
            if m:
                f[:, 2*j:2*(j+m)] += change[:, None]/m
            else:
                f[:, 2*j:2*j+2] += change[:, None]*[3., -1.]
            f[:, 2*(n+j):2*(2*n+j)] -= change[:, None]/n
    trace = np.cumsum(f/2, axis=1)
    mids = trace-f/4
    means = mids[:, :2*n].reshape(len(V), n, 2).mean(axis=2)
    d = np.arange(6*n)*.5
    x = d[:, None]-d
    G = (2*primitive(x)-primitive(x+.5)-primitive(x-.5))/np.pi
    assert abs(weights.sum()-1) < 1.e-12 and max(abs(trace[:, -1])) < 1.e-12
    return np.array([weights@np.sum((f@G)*f, axis=1),
                     weights@np.mean((means+.5-path)**2, axis=1),
                     weights@np.sum(f*f, axis=1)*n/2])


rows = []
for lam in (.25, 1., 2.):
    for j in range(1, 14):
        n = 2**j
        v = variances(n, lam)
        for name, rho in (("exact", 0.), ("fixed", .05), ("coarse", .18),
                          ("quarter", .15/n**.25), ("half", .15/np.sqrt(n)),
                          ("blank", .5)):
            m, L, U, err2, E = design(v, rho)
            assert err2 <= rho**2+1.e-12 and 0 <= L <= U+1.e-10
            check = ""
            if n <= 8:
                check = max(abs(direct(n, lam, m)-[U, err2, E]))
                assert check < 1.e-8
            lead = v[-1]*np.log(n/max(1., n*rho*rho))/np.pi
            rows.append(dict(lam=lam, bins=n, case=name, budget=rho, ramp=m,
                             rms=np.sqrt(err2), lower=L, achieved=U, energy=E,
                             leading=lead, direct_error=check))
assert design(variances(16, 0.), 0.)[2] == 0.
save("softrecording-data", rows)
print(len(rows), max(r["direct_error"] for r in rows if r["direct_error"] != ""))
for r in rows:
    if r["lam"] == 1 and r["bins"] in (64, 8192) and r["case"] in ("exact", "fixed"):
        print(r["bins"], r["case"], r["ramp"], r["rms"], r["lower"], r["achieved"], r["energy"])
