"""Geometry upstream of a fixed outcome sampler. Run with Python and NumPy.

This is a linear-algebra check. No quantum data are loaded, no Kadri clocks
are sampled, and no simulation output counts are mistaken for observations.
"""
from itertools import product
from math import sqrt
import numpy as np

I2 = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
L = np.array([[0., -1.], [1., 0.]])
G = np.array([np.kron(X, I2), np.kron(L, L), np.kron(Z, I2)])
I = np.eye(4)
J = G[0] @ G[1] @ G[2]
signs = list(product([-1, 1], repeat=3))
labels = [q for q in signs if np.prod(q) == -1]


def check(a, b):
    np.testing.assert_allclose(a, b, atol=2e-12, rtol=0)


def unit(x):
    return x / np.linalg.norm(x)


def P(n):
    return (I + np.einsum('i,ijk->jk', n, G)) / 2


def local(rng):
    check(J, np.kron(I2, L))
    check(J.T, -J)
    check(J @ J, -I)
    for i, a in enumerate(G):
        check(a @ J, J @ a)
        for j, b in enumerate(G):
            check(a @ b + b @ a, 2 * int(i == j) * I)
    for _ in range(1000):
        n, m = map(unit, rng.normal(size=(2, 3)))
        check(P(n) @ P(n), P(n))
        check(P(-n), I - P(n))
        check(P(n) @ P(m) @ P(n), ((1 + n @ m) / 2) * P(n))
    px, py, pz = map(P, np.eye(3))
    left, right = pz @ py @ px @ pz, pz @ px @ py @ pz
    check(left, (I - J) @ pz / 4)
    check(right, (I + J) @ pz / 4)
    check(left.T @ left, pz / 8)
    check(right.T @ right, pz / 8)
    check(right, J @ left)
    print('Four real coordinates: 1000 direction pairs passed.')
    print('Coherent loops: transmitted fraction 1/8 each, relative angle 90 degrees.')


def feature(n):
    """Normalized components of n tensor-cubed in its symmetric basis."""
    return np.array([a**3 for a in n] +
                    [sqrt(3) * n[i]**2 * n[j] for i in range(3)
                     for j in range(3) if i != j] + [sqrt(6) * np.prod(n)])


def cubic_reflect(n, v):
    """Apply sum of ten symmetric anticommuting matrices without forming them."""
    out = np.zeros_like(v)
    k = np.arange(2**10)
    parity = np.ones(len(k))
    for j, c in enumerate(feature(n)):
        out += c * parity * v[k ^ (1 << j)]
        parity *= 1 - 2 * ((k >> j) & 1)
    return out


def larger_model(rng):
    n, m = np.array([1., 0., 0.]), np.array([.5, sqrt(.75), 0.])
    for j in range(101):
        if j:
            n, m = map(unit, rng.normal(size=(2, 3)))
        check(feature(n) @ feature(m), (n @ m)**3)
        v = unit(rng.normal(size=2**10))
        check(cubic_reflect(n, cubic_reflect(n, v)), v)
        u = unit(v + cubic_reflect(n, v))
        proj = (u + cubic_reflect(m, u)) / 2
        check(proj @ proj, (1 + (n @ m)**3) / 2)
        if not j:
            print(f'At 60 degrees: minimal 0.7500, larger countermodel {proj @ proj:.4f}.')


def tensor(a, b):
    return np.kron(a, b)


W = np.eye(16)
S = [tensor(g, g) for g in G]
K = tensor(J, J)
minus, plus = (W - K) / 2, (W + K) / 2


def spectrum():
    spec = {}
    check(S[0] @ S[1] @ S[2], K)
    for s in signs:
        R = W.copy()
        for t, op in zip(s, S):
            R = R @ ((W + t * op) / 2)
        check(R, R.T)
        check(R @ R, R)
        check(np.trace(R), 2)
        check(K @ R, np.prod(s) * R)
        spec[s] = R
    check(sum(spec.values()), W)
    return spec


def mismatch(q, s):
    return sum(x != y for x, y in zip(q, s))


def optimal_station(spec, eta):
    # Accept the negative sector first. Report a nearest odd-parity
    # label in Hamming distance, sharing ties equally.
    E = {q: np.zeros_like(W) for q in labels}
    for s, R in spec.items():
        accept = min(1, 2*eta) if np.prod(s) == -1 else max(0, 2*eta - 1)
        near = [q for q in labels if mismatch(q, s) == int(np.prod(s) == 1)]
        for q in near:
            E[q] += accept * R / len(near)
    return E


def joint(rng):
    spec = spectrum()
    check(np.trace(minus), 8)
    check(np.trace(plus), 8)
    # Operator inequality behind the bound, valid for every positive effect.
    for q in labels:
        cost = sum((W - qi * op) / 2 for qi, op in zip(q, S))
        assert np.linalg.eigvalsh(cost - plus).min() > -1e-12

    print('Ordinary real product / per launched trial')
    print('Report rate     Forbidden rate     Lower bound')
    for eta in (0., .25, .5, .625, .75, .9, 1.):
        E = optimal_station(spec, eta)
        for effect in [*E.values(), W - sum(E.values())]:
            assert np.linalg.eigvalsh(effect).min() > -1e-12
        report, errors = 0., 0.
        for i, axis in enumerate(np.eye(3)):
            for a, b in product([-1, 1], repeat=2):
                state = tensor(P(a*axis)/2, P(b*axis)/2)
                for q, effect in E.items():
                    p = np.trace(effect @ state) / 12
                    report += p
                    if q[i] != a*b:
                        errors += p
        bound = max(0., (eta - .5)/3)
        check(report, eta)
        check(errors, bound)
        print(f'{report:11.3f}     {errors:14.8f}     {bound:11.8f}')

    # A different state space for a pair, with a common phase operation.
    check(tensor(J, I) @ minus, tensor(I, J) @ minus)
    check(sum(spec[q] for q in labels), minus)
    for k in range(1012):
        if k < 12:
            a, b = list(product([-1, 1], repeat=2))[k % 4]
            x, y = a*np.eye(3)[k//4], b*np.eye(3)[k//4]
        else:
            x, y = map(unit, rng.normal(size=(2, 3)))
        state = 2*minus @ tensor(P(x)/2, P(y)/2) @ minus
        check(np.trace(state), 1.)
        for q in labels:
            p = np.trace(state @ spec[q])
            check(p, (1 + np.dot(q, x*y)) / 4)
            if k < 12 and q[k//4] != a*b:
                check(p, 0.)
    print('Common phase operation: zero ideal forbidden rate, 1000 random pairs passed.')


if __name__ == '__main__':
    rng = np.random.default_rng(20261226)
    local(rng)
    larger_model(rng)
    joint(rng)
