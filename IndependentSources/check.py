"""Conditional tests for independent sources, in real coordinates.

Run with Python 3 and NumPy. All quantities are synthetic. The finite
reconstruction sees local projectors and the translation generators. It
does not receive a target sign sector, target density or target weights.
"""
from itertools import product
from math import sqrt
from functools import reduce
import numpy as np

kron = np.kron
eye = np.eye
L = np.array([[0., -1.], [1., 0.]])
X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
G = [kron(Z, eye(2)), kron(X, eye(2)), kron(L, L)]
J = kron(eye(2), L)
K = kron(J, J)
same, opposite = [(eye(16) + s*K)/2 for s in (-1, 1)]
rng = np.random.default_rng(6172026)


def check(actual, expected):
    np.testing.assert_allclose(actual, expected, rtol=0, atol=5e-11)


def square(p):
    return p[..., 0]**2 - np.sum(p[..., 1:]**2, axis=-1)


def negative_space(p, q):
    # Two independently controlled momentum bins on each side. Real
    # translations rotate the two quadratures of each bin at its own rate.
    t = [kron(kron(np.diag(a), L), eye(4)) + kron(eye(4), kron(np.diag(b), L))
         for a, b in zip(p.T, q.T)]
    invariant = -t[0] @ t[0] + sum(ti @ ti for ti in t[1:])
    values, u = np.linalg.eigh(invariant)
    neg = u[:, values < -1e-10]
    return neg @ neg.T, values


def reconstruct(axes, forbidden=None):
    # Positive pure-pair outputs with certain local rays have orthogonal
    # supports in each joint basis. Their common mixture must therefore
    # commute with every tested local projector. Solve in Sym_16(R).
    basis = []
    for i in range(16):
        for j in range(i+1):
            b = np.zeros((16, 16))
            b[i, j] = b[j, i] = 1
            basis.append(b / np.linalg.norm(b))
    basis = np.array(basis)
    rows = []
    for g in axes:
        for operator in (kron(g, eye(4)), kron(eye(4), g)):
            rows.append(operator @ basis - basis @ operator)
    if forbidden is not None:
        rows.append(forbidden @ basis)
    constraints = np.concatenate(rows, axis=1).reshape(len(basis), -1).T
    _, s, vt = np.linalg.svd(constraints, full_matrices=False)
    return np.einsum('ij,jkl->ikl', vt[s < 1e-10], basis)


def pure(g, sign):
    return (eye(4) + sign*g)/4


def compose(a, b, weight=0.):
    # Only used AFTER reconstruction. 'weight' is the opposite-sector share.
    prod = kron(a, b)
    return 2*((1-weight)*same @ prod @ same + weight*opposite @ prod @ opposite)


def two_bins():
    p = np.array([[3., 0, 0, 0], [3.75, 2.25, 0, 0]])
    q = np.array([[1., 0, 0, 0], [1.25, -.75, 0, 0]])
    check(square(p), 9)
    check(square(q), 1)
    neg, eigenvalues = negative_space(p, q)
    print('Two bins per source. Entries are invariant mass squared.')
    for s, name in [(1, 'sum'), (-1, 'difference')]:
        grid = square(p[:, None] + s*q)
        print(f'  {name:<11} {grid.tolist()}')
    check(np.count_nonzero(eigenvalues < -1e-10), 2)
    print('Dimensions of linear solution spaces before normalization')
    for n, counts in enumerate([(40, 33), (10, 3), (2, 1)], start=1):
        free = reconstruct(G[:n])
        restricted = reconstruct(G[:n], neg)
        print(f"  {'ZXY'[:n]:<4}   mixtures {len(free):2}   with spectrum {len(restricted):2}")
        check([len(free), len(restricted)], counts)
        if n >= 2:
            # Even without Y, all survivors live in the shared plane.
            check(opposite @ restricted, 0.)
        else:
            assert np.linalg.norm(opposite @ restricted) > 1
    print('Z and X already fix the sector. Y fixes the density within it.')
    # Match the unconstrained span, then normalize the unique constrained Z.
    for target in (same, opposite):
        coeff = np.einsum('ijk,jk->i', free, target)
        check(np.einsum('i,ijk->jk', coeff, free), target)
    mixed = restricted[0]/np.trace(restricted[0])
    check(mixed, same/8)
    check(np.linalg.eigvalsh(mixed).min(), 0.)
    check(np.trace(neg @ mixed), 0.)
    check(np.trace(neg @ eye(16)/16), 1/8)
    for g, h, i, j in product(G, G, (-1, 1), (-1, 1)):
        a, b = pure(g, i), pure(h, j)
        ray = kron(2*a, 2*b)
        output = 4*ray @ mixed @ ray
        check(np.trace(output), 1.)
        check(output, compose(a, b))
        check(K @ output, -output)
    print('All 36 joint ray preparations recovered. Opposite weight 0.')
    print('Raw real product at fully mixed input: spacelike weight 1/8.')
    # A classical choice of sign per bin pair passes the spectrum test.
    # Extend to coherent rays by choosing opposite only for a safe support.
    def context(a, b):
        wrong = compose(a, b, 1.)
        return wrong if np.trace(neg @ wrong) < 1e-12 else compose(a, b)

    def average(g):
        return sum(context(pure(g, i), pure(g, j))
                   for i, j in product((-1, 1), repeat=2))/4

    zz, xx = average(G[0]), average(G[1])
    for state in (zz, xx):
        check(np.trace(neg @ state), 0.)
    for i, j in product((-1, 1), repeat=2):
        a, b = pure(G[1], i), pure(G[1], j)
        # Compression of the forbidden-subspace projector onto the
        # opposite part of the X/X ray pair is exactly I/4 there.
        r = opposite @ kron(2*a, 2*b)
        check(r @ neg @ r, r/4)
    check(np.trace(opposite @ zz), .75)
    check(np.trace(opposite @ xx), 0.)
    print('Context-dependent rule passes spectrum but gives different mixtures.')
    print('  Opposite weight with Z/Z randomization 0.75, with X/X 0.')
    return mixed


def local_density():
    m = rng.normal(size=(4, 4))
    p = m @ m.T
    return (p + J @ p @ J.T)/(2*np.trace(p))


def sector_projection(n):
    gen = [reduce(kron, [J if i == j else eye(4) for j in range(n)])
           for i in range(n)]
    return reduce(np.matmul, [(eye(4**n) - gen[0] @ g)/2 for g in gen[1:]])


def independence():
    for _ in range(500):
        a, b = local_density(), local_density()
        e, f = [2*local_density() for i in range(2)]
        expected = np.trace(a @ e)*np.trace(b @ f)
        for weight in [0., 1., rng.uniform()]:
            s = compose(a, b, weight)
            check(np.trace(s), 1.)
            check(np.trace(opposite @ s), weight)
            check(np.trace(s @ kron(e, f)), expected)
            check(np.einsum('ijkj->ik', s.reshape(4, 4, 4, 4)), a)
            check(np.einsum('ijil->jl', s.reshape(4, 4, 4, 4)), b)
        check(compose(a, b, .5), kron(a, b))
    print('500 independent local tests: both marginals and product statistics passed.')

    p3 = sector_projection(3)
    a, b, c = [local_density() for _ in range(3)]
    s3 = 4*p3 @ kron(a, kron(b, c)) @ p3
    check(s3, 2*p3 @ kron(compose(a, b), c) @ p3)
    check(s3, 2*p3 @ kron(a, compose(b, c)) @ p3)
    check(np.einsum('ijkljm->iklm', s3.reshape((4,)*6)).reshape(16, 16), compose(a, c))
    check(np.trace(p3), 16)
    print('Three sources: both bracketings and the nonadjacent marginal agree.')

    # Compare two internally singlet pairs, prepared by separate sources.
    # The second construction treats an entire pair as one system.
    corr = [kron(g, g) for g in G]
    singlet = reduce(np.matmul, [(eye(16)-x)/2 for x in corr])/2
    check(np.trace(singlet), 1.)
    p4 = sector_projection(4)
    raw = kron(singlet, singlet)
    middle = kron(eye(4), kron(K, eye(4)))
    ref = 2*p4 @ raw @ p4
    check(np.trace(p4), 32)
    check(np.trace(ref), 1.)
    check(ref, (eye(256)-middle) @ raw)
    check(np.trace(middle @ raw), 0.)
    check(np.trace(middle @ ref), -1.)
    for state in (raw, ref):
        check(np.einsum('ijkj->ik', state.reshape(16, 16, 16, 16)), singlet)
        check(np.einsum('ijil->jl', state.reshape(16, 16, 16, 16)), singlet)
        for g, h in product(G, repeat=2):
            obs = kron(kron(eye(4), g), kron(h, eye(4)))
            check(np.einsum('ij,ji->', state, obs), 0.)
    print('Two singlet sources: middle opposite weight 1/2 raw, 0 balanced.')
    print('Both singlets unchanged. All nine middle spin correlations still zero.')
    # Measure the middle pair jointly. A,D are the outer modes.
    outcomes = []
    for label in product((-1, 1), repeat=3):
        if np.prod(label) != -1:
            continue
        effect = same @ (eye(16)+sum(t*c for t, c in zip(label, corr)))/4
        check(effect @ effect, effect)
        outcomes.append(effect)
        for state, expected in ((raw, 1/8), (ref, 1/4)):
            post = np.einsum('aibcjd,ji->abcd', state.reshape(4,16,4,4,16,4),
                             effect).reshape(16, 16)
            check(np.trace(post), expected)
            check(post/expected, effect/2)
    check(sum(outcomes), same)
    print('Four Bell effects: each weight 1/4 balanced, 1/8 raw (+1/2 no report).')
    print('Conditional outer pairs have the predicted Bell parities in every case.')


def causal(n, null=False):
    v = rng.normal(size=(n, 3))
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    if not null:
        v *= rng.uniform(0, 1, size=(n, 1))
    return rng.uniform(1, 3, size=(n, 1))*np.column_stack([np.ones(n), v])


def boosts(gamma):
    for i in range(1, 4):
        for sign in (-1, 1):
            m = eye(4)
            m[0, 0] = m[i, i] = gamma
            m[0, i] = m[i, 0] = sign*sqrt(gamma**2 - 1)
            yield m


def relativity():
    # Null modes with arbitrary directions and an exactly parallel subset.
    n = 4096
    p, q = causal(n, True), causal(n, True)
    q[:n//2] = 1.3*p[:n//2]
    rotations = np.array([[1., 1., 1., 1.], [1., 1., -1., -1.],
                          [1., -1., 1., -1.], [1., -1., -1., 1.]])
    vals = np.stack([square(p-q*r) for r in rotations])
    check(vals.mean(axis=0), -2*p[:, 0]*q[:, 0])
    assert np.all(vals.min(axis=0) < -1.)
    print('Four rotations exclude the difference in 4096 null pairs, 2048 parallel.')

    # Mixed massive and massless pairs with energy ratios bounded by 3.
    p = np.vstack([causal(n), causal(n, True)])
    q = np.vstack([causal(n, True), causal(n)])
    q[:n//2] = causal(n//2)
    gamma = 4.
    diffs = []
    for m in boosts(gamma):
        check(square(p @ m.T - q @ m.T), square(p-q))
        diffs.append(square(p - q @ m.T))
        assert np.all(square(p+q @ m.T) >= -1e-10)
    bound = square(p)+square(q) - (4/3)*(gamma-1)*p[:, 0]*q[:, 0]
    assert np.all(np.mean(diffs, axis=0) <= bound+1e-10)
    assert np.all(bound < 0)
    print('Six relative boosts exclude the difference for 8192 in-band pairs.')
    print('Common boosts leave every tested invariant unchanged.')

    # Several relative signs can pass a single total-spectrum test.
    p = np.array([[1., 1., 0., 0.], [1., -1., 0., 0.], [.5, 0., .5, 0.]])
    check(square(p[0]+p[1]-p[2]), 2.)
    count = 0
    for n in range(2, 8):
        momenta = causal(n)
        for signs in product((-1, 1), repeat=n-1):
            mask = np.array((1,)+signs) == 1
            if mask.all():
                continue
            a, b = momenta[mask].sum(axis=0), momenta[~mask].sum(axis=0)
            ratio = max(a[0]/b[0], b[0]/a[0])
            gamma = 2 + .75*(ratio + 1/ratio)
            assert min(square(a-m@b) for m in boosts(gamma)) < 0
            count += 1
    print(f'Nonuniform signs excluded for {count} patterns across 2 to 7 sources.')


if __name__ == '__main__':
    two_bins()
    independence()
    relativity()
