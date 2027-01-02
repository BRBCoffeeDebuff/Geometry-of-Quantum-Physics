"""One linear projection of a recorded history, no conditioning on rare words."""
import numpy as np
from common import save


def sech(z):
    e = np.exp(-abs(z))
    return 2*e/(1+e*e)


def moments(n, c):
    u = np.arctanh(c)
    gamma = np.sqrt(1-c*c)
    v = np.zeros(n)
    f = np.ones(1)
    for j in range(1, n):
        f = np.convolve(f, [.5, .5])
        a = sech(u*np.arange(-j, j+1, 2))
        v[j] = (1-gamma**j*(f@a))/4
    # Terminal share variance conditional on the other n-1 signs,
    # weighted by the law of their count. Remove one exchangeable sign per step.
    rho = gamma**(n-1)*f*a/4
    D = np.zeros(n)
    for j in range(n-1, 0, -1):
        i = np.arange(j)
        rho = (rho[:-1]*(j-i)+rho[1:]*(i+1))/j
        x = u*np.arange(1-j, j, 2)
        D[j] = c*c*(rho@(sech(x)**2/(1-(c*np.tanh(x))**2)))
    r = np.arange(1, n)
    weight = 1/(np.pi*(r+1.)**2)
    coef = np.r_[0., np.cumsum(weight)[:-1]]
    a = np.r_[0., np.cumsum(v)]
    reference = weight@(a[n]-a[r]-a[n-r])
    preload = weight@v[1:]+coef@D[1:]
    return reference, preload, D


def direct(n, c, D):
    S = 2*((np.arange(2**n)[:, None] >> np.arange(n)) & 1)-1
    plus = np.cumprod((1+c*S)/2, axis=1)
    minus = np.cumprod((1-c*S)/2, axis=1)
    weights = (plus[:, -1]+minus[:, -1])/2
    posterior = plus/(plus+minus)
    P = np.column_stack([np.full(len(S), .5), posterior[:, :-1]])
    whole = posterior[:, -1]
    M = (1+np.tanh(np.arctanh(c)*(S.sum(axis=1)[:, None]-S)))/2
    M[:, 0] = .5
    i, j = np.triu_indices(n, 1)
    w = 1/(np.pi*(j-i+1.)**2)
    gap = (P[:, j]-P[:, i])*w
    L = np.zeros((n, n))
    L[i, j] = L[j, i] = -w
    L -= np.diag(L.sum(axis=1))
    assert np.max(abs(L.sum(axis=1))) < 1.e-12
    B = weights@np.sum(gap*(P[:, j]-P[:, i]), axis=1)
    G = weights@np.sum(gap*(M[:, j]-M[:, i]), axis=1)
    gain = weights@np.sum(gap*(M[:, i]-P[:, i]), axis=1)
    e = abs(G+gain-B)
    for k in range(2, n):
        e = max(e, abs(weights@(P[:, k]*(whole-M[:, k-1]))-D[k]))
    # A sign-dependent, ensemble-unbiased meter error fakes the ideal score.
    fake = P-M
    e = max(e, abs(weights@fake).max())
    for z, target in ((P, B), (M, G), (M+fake, B)):
        measured = weights@np.sum((P@L)*z, axis=1)
        e = max(e, abs(measured-target))
    # Paired opposite readout perturbations with increasing resolution
    # have a cancelling linear term but a positive quadratic bias.
    d = .05*(-1.)**np.arange(n)
    measured = [weights@np.sum((P@L)*(M+s*d), axis=1) for s in (-1, 1)]
    e = max(e, abs(np.mean(measured)-G))
    assert d@L@d > 0
    return B, G, e


rows = []
for lam in (.25, 1., 2.):
    for j in range(2, 14):
        n = 2**j
        c = np.sqrt(-np.expm1(-2*lam/n))
        B, G, D = moments(n, c)
        err = ""
        if n <= 8:
            b, g, e = direct(n, c, D)
            err = max(abs(b-B), abs(g-G), e)
            assert err < 1.e-8
        assert 0 <= G <= B+1.e-10 and D.max() <= c*c/4+1.e-10
        rows.append(dict(lam=lam, bins=n, reference=B, preloaded=G,
                         preloaded_floor=G**2/B, hint_gain=B-G, gain_ratio=1-G/B,
                         direct_error=err))
save("signedhistory-data", rows)
print(len(rows), max(r["direct_error"] for r in rows if r["direct_error"] != ""))
for r in rows:
    if r["lam"]==1 and r["bins"] in (8, 64, 8192):
        print(r["bins"], r["reference"], r["preloaded"], r["hint_gain"], r["gain_ratio"])
