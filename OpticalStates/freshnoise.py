"""Multitime score versus a classical preloaded word. No sampling."""
import numpy as np
from common import save


def geometry(n):
    # Each triple k<=i<j carries weight 1/(j-k+1)^2. Return marginal
    # time weights of a fair choice between i and j by range sums.
    r = np.arange(1, n)
    w = r/(r+1.)**2
    mass = w@(n-r)
    J = np.r_[0., np.cumsum(w)]
    # For the i marginal each pair (i,j) has weight sum_{k<=i} 1/(j-k+1)^2.
    H = np.r_[0., np.cumsum(1/(r+1.)**2)]
    A = np.r_[0., np.cumsum(H)]
    i = np.arange(n)
    I = A[n]-A[i+1]-A[n-i-1]
    weights = (I+J)/(2*mass)
    assert min(weights) >= -1.e-10 and abs(weights.sum()-1) < 1.e-10
    return mass, weights


def smoothed(n, c):
    # Distribution of plus counts in n-1 observations, conditional on
    # positive endpoint. Reflection yields the same fringe at the other.
    p = np.ones(1)
    for _ in range(n-1):
        p = np.convolve(p, [(1-c)/2, (1+c)/2])
    return p@(1/np.cosh(np.arctanh(c)*np.arange(1-n, n, 2)))


def enumeration(n, c, mass, weights):
    idx = np.arange(1 << n)[:, None]
    S = 2*((idx >> np.arange(n)) & 1)-1
    L = np.cumprod((1-c*S)/2, axis=1)
    R = np.cumprod((1+c*S)/2, axis=1)
    w = (L[:, -1]+R[:, -1])/2
    P = np.column_stack([np.zeros(len(w)), ((R-L)/(R+L))[:, :-1]])
    X = np.tanh(np.arctanh(c)*(S.sum(axis=1)[:, None]-S))
    X[:, 0] = 0.
    B = np.tanh(np.arctanh(c)*S.sum(axis=1))
    delta = (X-B[:, None])/2
    # Preamble plus correction triangles. L2 derivative inequality.
    bound = np.square(np.sqrt(np.sqrt(10/3.)*B**2/4)
                      +np.sqrt(8/np.sqrt(3)*(delta**2).sum(axis=1)))
    assert w@bound <= (.5*np.sqrt(10/3.)+4/np.sqrt(3)*(1+n*np.arctanh(c)**2))+1.e-9
    M = S.T@(w[:, None]*S)
    e = abs(M-np.eye(n)*(1-c*c)-c*c).max()
    # Calibration conditional on all other labels by exact pairing.
    for t in range(1, n):
        minus = np.flatnonzero(S[:, t] < 0)
        plus = minus+2**t
        e = max(e, max(abs(X[minus, t]-X[plus, t])),
                max(abs(2*w[plus]/(w[plus]+w[minus])-1-c*X[minus, t])))
    weighted = 0.
    phase = np.zeros(n)
    for k in range(n-1):
        for j in range(k+1, n):
            for i in range(k, j):
                weight = 1/(j-k+1)**2
                weighted += weight*M[i, j]
                phase[i] += .5*weight
                phase[j] += .5*weight
    eta = S-c*X
    lag = eta.T@(w[:, None]*X)
    fresh = (S-c*P).T@(w[:, None]*P)
    e = max(e, max(abs(phase/mass-weights)), abs(weighted/mass-c*c),
            abs(np.tril(fresh)).max())
    return e, abs(np.tril(lag, -1)).max(), w@np.sqrt(1-X**2)@weights


rows = []
for lam in (.25, 1., 2.):
    for j in range(2, 14):
        n = 2**j
        mass, weights = geometry(n)
        c = np.sqrt(-np.expm1(-2*lam/n))
        ref = np.exp(-lam*np.arange(n)/n)@weights
        V = weights[0]+(1-weights[0])*smoothed(n, c)
        lower = mass*c*c*ref**4/(4*np.pi)
        alt = mass*c*c*V**4/(4*np.pi)
        check = defect = ""
        if n <= 8:
            e, defect, val = enumeration(n, c, mass, weights)
            check = max(e, abs(V-val))
            assert check < 1.e-8 and defect > 1.e-6
        rows.append(dict(lam=lam, bins=n, correlation=c*c, weight=mass,
                         reference_contrast=ref, reference_floor=lower,
                         preloaded_contrast=V, hypothetical_fresh_floor=alt,
                         preloaded_ceiling=.5*np.sqrt(10/3.)+4/np.sqrt(3)*(1+n*np.arctanh(c)**2),
                         hidden_correlation=defect, tree_error=check))
save("freshnoise-data", rows)
print(len(rows), max(r["tree_error"] for r in rows if r["tree_error"] != ""))
for r in rows:
    if r["bins"] in (8, 64, 8192) and r["lam"] == 1:
        print(r["bins"], r["reference_contrast"], r["reference_floor"],
              r["preloaded_contrast"], r["preloaded_ceiling"], r["hidden_correlation"])
