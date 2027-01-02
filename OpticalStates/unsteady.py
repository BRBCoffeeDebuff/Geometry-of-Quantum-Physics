"""Tests of an imperfect full space. Construct event lists, never sample moments."""
import itertools
import numpy as np
from scipy.linalg import null_space
from common import save

rng = np.random.default_rng(55725)
rows = []


def vector(x):
    return x / np.linalg.norm(x)


def events(cols, d, r, t):
    # The first d lab axes span S. Input 0 is the special direction.
    n = len(cols[0])
    W = np.column_stack(cols)
    U = np.column_stack((W, null_space(W.conj().T))).conj().T
    assert np.max(abs(U @ U.conj().T - np.eye(n))) < 1e-11
    amounts, weights = [], []
    for m, weight in [(d, 1-r), (1, r)]:
        for subset in itertools.combinations(range(n), m):
            V = U[list(subset), :m]
            weights.append(weight * abs(np.linalg.det(V))**2)
            amounts.append(np.isin(np.arange(n), subset) * (d/m))
    X, p = np.array(amounts), np.array(weights)
    assert abs(sum(p)-1) < 1e-11
    # Dilute with reproducible classical wave powers.
    baseline = (1-r)*np.sum(abs(U[:, :d])**2, axis=1)+r*d*abs(U[:, 0])**2
    X = t*X+(1-t)*baseline
    assert np.min(X) >= -1e-13 and np.max(abs(X.sum(1)-d)) < 1e-11
    M = p @ X
    C = ((X-M).T * p) @ (X-M)
    return M, C, X, p


def test(name, d, n, r, t, a, e, p, k):
    # Independently sum aligned outcomes and the joint records after a split.
    y = abs(a[0])**2
    v = np.sqrt(p)*a+np.sqrt(1-p)*e
    h = np.sqrt(1-p)*a-np.sqrt(p)*e
    M, C, X, prob = events([v, h], d, r, t)
    m, A, Y, q = events([a, e], d, r, t)
    def histogram(z, weight):
        tab = {}
        for value, w in zip(z, weight):
            key = round(float(value), 10)
            tab[key] = tab.get(key, 0.)+w
        return tab
    a1 = histogram(X[:, 0]+X[:, 1], prob)
    a2 = histogram(Y[:, 0], q)
    err = sum(abs(a1.get(i, 0)-a2.get(i, 0)) for i in set(a1)|set(a2))/2
    M0 = 1-r+d*r*y
    def var(x):
        return t*t*(r*d*d*x*(1-x)+r*(1-r)*(d*x-1)**2)
    sigma = np.sqrt(var(min(1, (d-2+2*r)/(2*r*d)) if r else 0))
    D = -C[0, 1]/(p*(1-p))
    err = max(err, abs(M[0]-p*m[0]), abs(m[0]-M0), abs(A[0, 0]-var(y)),
              abs(C[0, 0]-p*A[0, 0]-p*(1-p)*D), abs(D-t*t*M0*M0))
    assert err < 1e-9, (name, k, err)
    if p == .5:
        assert D <= (1-r)**2+32*d*sigma+1e-9
        if name == 'raw_equal':
            assert abs(4*C[0, 0]-1) < 1e-10
        if name == 'corrected_equal':
            assert abs(D-1) < 1e-10
    # Rescale the entire event record, then form the score in the new units.
    scaled = (4*X - prob @ (4*X))
    D4 = -np.dot(prob, scaled[:, 0]*scaled[:, 1])/(p*(1-p))
    assert abs(D4-16*D) < 1e-9
    probe, bound, bridge = 0., 0., 0.
    if d >= 2 and p == .5:
        # An orthogonal full direction, matched to the input phase.
        u = np.r_[rng.normal(size=d)+1j*rng.normal(size=d), np.zeros(n-d)]
        u = vector(u-a*np.vdot(a, u))
        # Scan cross term by both signs. The small tilt uses the noise bound.
        def cross(s):
            return (1+s*s)/(4*s)*sum(sign*events([v, vector(u+sign*s*h)], d, r, t)[1][0, 1]
                                      for sign in [1, -1])
        probe = abs(cross(1))
        if sigma > 1e-7:
            err = max(err, abs(abs(cross(sigma/d))-probe))
        bound = 1.3*d*sigma
        assert probe <= bound+1e-9
        # A real 45 degree turn in this (possibly complex) two-plane.
        c = (a+u)/np.sqrt(2)
        b = (a-u)/np.sqrt(2)
        z = np.sqrt(2/3)*c-np.sqrt(1/3)*e
        j = np.sqrt(1/3)*c+np.sqrt(2/3)*e
        def cv(x, y):
            return events([x, y], d, r, t)[1][0, 1]
        hz = (cv(z, vector(b+j))-cv(z, vector(b-j)))/2
        Da = D
        Dc = -cv(z, j)*9/2
        # Compare actual mixed-pair covariance to both decompositions.
        direct = cv(v, z)
        from_v = (cv(a, u)-Da)/6 + 2*np.sqrt(2)/3*cross(1)
        from_z = (cv(c, b)-Dc)/6 + np.sqrt(3)/2*hz
        bridge = max(abs(direct-from_v), abs(direct-from_z))
        assert abs(Da-Dc) <= 16*d*sigma+1e-9 and abs(hz) <= bound+1e-9
    assert max(err, bridge) < 1e-9, (name, k, err, bridge)
    rows.append(dict(case=name, index=k, n=n, d=d, rare=r, fraction=t, alignment=y, mix=p,
                     full_mean=m[0], min_mean=1-r, full_var=A[0, 0], sigma=sigma,
                     output_var=C[0, 0], pair_cov=C[0, 1], corrected=D, scaled_score=D4,
                     lower=np.sqrt(max(0, D-32*d*sigma)) if p == .5 else '',
                     cross=probe, cap=bound, error=err, bridge_error=bridge))


for k, r in enumerate(np.r_[0., np.logspace(-10, -1, 37), .04, .25]):
    a, e = np.eye(4, dtype=complex)[[0, 2]]
    for name, t in [('exclusive', 1.), ('corrected_equal', 1/(1+r)),
                    ('raw_equal', 1/np.sqrt(1+4*r-r*r)), ('wave', 0.)]:
        for p in [.5, .7]:
            test(name, 2, 4, r, t, a, e, p, k)
for d, n in [(2, 4), (3, 4), (4, 7)]:
    for k in range(20):
        a = vector(np.r_[rng.normal(size=d)+1j*rng.normal(size=d), np.zeros(n-d)])
        e = vector(np.r_[np.zeros(d), rng.normal(size=n-d)+1j*rng.normal(size=n-d)])
        for p in [.5, .7]:
            for t in [1., .55]:
                test("rotated", d, n, [.01, .04, .25, .7][k % 4], t, a, e, p, k)
save("unsteady-data", rows)
for label in ("error", "bridge_error"):
    print(label, max(r[label] for r in rows))
print(len(rows), "rows")
