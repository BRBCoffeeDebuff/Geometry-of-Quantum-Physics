"""Can a single source select the shared phase operation? Python 3 + NumPy.

No measurement outcomes or future boundary values are sampled. All dynamics
are real. Complex arithmetic is used only to exponentiate skew matrices.
"""
from math import cos, sin, pi, sqrt
import numpy as np

I2, I4, I = map(np.eye, (2, 4, 16))
X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
L = np.array([[0., -1.], [1., 0.]])
kron = np.kron
G = (kron(X, I2), kron(L, L), kron(Z, I2))
J = G[0] @ G[1] @ G[2]
A, B = kron(J, I4), kron(I4, J)
K = A @ B
plus, minus = (I + K) / 2, (I - K) / 2
R = [(kron(J @ g, I4) + kron(I4, J @ g)) / 2 for g in G]
D = 3*A + 2*B


def check(got, expected):
    np.testing.assert_allclose(got, expected, atol=2e-10, rtol=0)


def kernel(m):
    # All matrices here have at least as many rows as columns.
    _, values, vt = np.linalg.svd(m, full_matrices=False)
    return vt[values < 1e-10].T


def rotation(j, angle):
    return cos(angle)*np.eye(len(j)) + sin(angle)*j


def propagator(m, t):
    check(m.T, -m)
    eig, v = np.linalg.eigh(1j*m)
    u = (v * np.exp(-1j*eig*t)) @ v.conj().T
    check(u.imag, 0)
    check(u.real.T @ u.real, np.eye(len(m)))
    return u.real


def transfer(c, omega, g, t):
    # Evolve both orthogonal initial pump quadratures in the full space.
    m = np.block([[omega*L, -g*c.T], [g*c, D]])
    return propagator(m, t)[:, :2]


def tensor(rho):
    return np.array([[np.trace(rho @ kron(a, b)) for b in G] for a in G])


def allowed(d, omega, scalar=True):
    # Solve for W using time translation and optionally internal rotations.
    # Neither K nor a target pair state occurs in these linear equations.
    rows = [kron(I2, d) - kron((omega*L).T, I)]
    if scalar:
        rows.extend(kron(I2, r) for r in R)
    return kernel(np.vstack(rows))


def first_map(space):
    return sqrt(2)*space[:, 0].reshape(16, 2, order='F')


def symmetry():
    # Find the one-mode skew generators preserving every projection.
    basis = []
    for i in range(4):
        for j in range(i):
            m = np.zeros((4, 4))
            m[i, j], m[j, i] = 1, -1
            basis.append(m)
    comm = np.stack([np.stack([m@g-g@m for g in G]).ravel() for m in basis], axis=1)
    gen = kernel(comm)
    check(gen.shape[1], 1)
    generator = sum(a*b for a, b in zip(gen[:, 0], basis))
    check(generator, np.vdot(generator, J)*J/4)
    check(J, kron(I2, L))
    check(J @ J, -I4)
    for a in G:
        check(a @ J, J @ a)
    check(D @ D, -13*I + 12*K)
    check(np.linalg.matrix_rank(minus), 8)
    check(np.linalg.matrix_rank(plus), 8)
    scalar_basis = kernel(np.vstack(R))
    check(scalar_basis.shape[1], 4)
    print('Local skew generator dimension 1. Scalar pair dimension 4.')
    print('Dimensions of the spaces of real 16 x 2 conversion maps')
    for name, d, freq, scalar, count in [
        ('sum, unrestricted spin', D, 5, False, 8),
        ('sum, scalar', D, 5, True, 2),
        ('difference, scalar', D, 1, True, 2),
        ('detuned, scalar', D, 4, True, 0),
        ('one zero frequency, scalar', 3*A, 3, True, 4)
    ]:
        maps = allowed(d, freq, scalar)
        check(maps.shape[1], count)
        print(f'  {name:<29} {maps.shape[1]}')
        for vec in maps.T:
            w = first_map(vec[:, None])
            check(w.T @ w, I2)
            check(d @ w, w @ (freq*L))
            if freq in (5, 1):
                sign = -1 if freq == 5 else 1
                check(K @ w, sign*w)
                if scalar:
                    check(tensor(w @ w.T/2), sign*np.eye(3))
    w = first_map(allowed(D, 5))
    # Time matching alone permits operational product states.
    u = I4[:, 0]
    uv = kron(u, u)
    check(uv @ plus @ uv, .5)
    b = (uv - kron(J@u, J@u))/sqrt(2)
    product = np.column_stack([b, A @ b])
    check(D @ product, product @ (5*L))
    check(b @ kron(G[2], I4) @ b, 1)
    check(tensor(np.outer(b, b)), np.diag([0, 0, 1]))
    # A collision preserving D cannot reassign an initial product to K=-1.
    check(propagator(D, .43).T @ K @ propagator(D, .43), K)
    for area in [0., .2, 1., pi/2, 2.2, pi]:
        t = 1.37
        out = transfer(w, 5, area/t, t)
        p = rotation(L, 5*t)
        check(out, np.vstack([cos(area)*p, sin(area)*w @ p]))
    print('Exact pulse, six areas passed. At pi/2 all pump norm transfers.')
    return w, scalar_basis


def pulse_data(c, freq, t):
    g = sqrt(2)*pi/t
    q = transfer(c, freq, g, t)
    rho = q[2:] @ q[2:].T/2
    emitted = np.trace(rho)
    check(emitted + np.linalg.norm(q[:2])**2/2, 1)
    error = np.trace(plus @ rho)
    # Off-resonant weights are unconditional. Check the commutator bound.
    for target, weight in [(1, error), (5, emitted-error)]:
        assert weight*(freq-target)**2 <= 4*g*g + 1e-12
    if freq != 1 and freq != 5:
        assert emitted*min(abs(freq-1), abs(freq-5))**2 <= 4*g*g + 1e-12
    return emitted, error/emitted, tensor(rho/emitted)


def finite_pulses(basis):
    # An unselective scalar seed. The source couples one pump coordinate
    # to w, with no reference to phase sign, frequency or target state.
    u = I4[:, 0]
    v = (u + I4[:, 2])/sqrt(2)
    w = basis @ (basis.T @ kron(u, v))
    w /= np.linalg.norm(w)
    c = np.outer(w, I2[:, 0])
    check(w @ plus @ w, .5)
    print('Bare scalar coupling, split equally between the two sectors.')
    print('  pump       T       pair yield     K=+1 fraction of pair')
    raw = np.outer(kron(u, v), I2[:, 0])
    for freq in (5., 1., 4.):
        for t in [.1, 1., 5., 10., 50., 100., 500.]:
            emitted, leak, corr = pulse_data(c, freq, t)
            check(corr, (2*leak - 1)*np.eye(3))
            # Remove the scalar constraint. A simple real product seed gives
            # identical sector weights, but its internal correlations differ.
            total, frac, corr_raw = pulse_data(raw, freq, t)
            check([total, frac], [emitted, leak])
            check(corr_raw, np.outer([0, 0, 1], [1, 0, 0]))
            print(f'{freq:6.1f} {t:7.1f}   {emitted:14.9f}   {leak:18.9f}')
        if freq == 4:
            assert emitted < .001
        else:
            assert emitted > .999 and abs(leak - int(freq == 1)) < .0001
    print('Unprojected product seed: same yields and fractions, product correlations.')
    print('Off-resonance bound passed for both seeds at all 21 pulse settings.')


def separation(w):
    rng = np.random.default_rng(271828)
    psi = w[:, 0]
    rho = np.outer(psi, psi)
    check(tensor(rho), -np.eye(3))
    for a in G:
        check(psi @ kron(a, I4) @ psi, 0)
        check(psi @ kron(I4, a) @ psi, 0)
    n_a, n_b = np.array([1., 2., 2.])/3, np.array([2., -2., 1.])/3
    for t in np.linspace(0, 1000, 1001):
        # Unit-speed packet centers, c=1. Integrate two different linear
        # phase gradients along x_i(s)=n_i*s and add analyzer offsets.
        x_a, x_b = t*n_a, t*n_b
        check(np.linalg.norm(x_a - x_b), sqrt(2)*t)
        a, b = (np.array([3., 2.])*t
                + .5*t*np.array([x_a @ [0., .001, 0.], x_b @ [.001, 0., .002]])
                + rng.uniform(-1000, 1000, 2))
        state = kron(rotation(J, a), rotation(J, b)) @ psi
        check(state, rotation(A, a+b) @ psi)
        check(tensor(np.outer(state, state)), -np.eye(3))
        # General proper rotations around independently chosen internal axes.
        ua, ub = [rotation(J @ G[rng.integers(3)], angle/2)
                  for angle in rng.uniform(-pi, pi, 2)]
        changed = kron(ua, ub) @ state
        check(K @ changed, -changed)
        c = tensor(np.outer(changed, changed))
        check(c.T @ c, np.eye(3))
    print('1001 separations, arbitrary carrier delays and local rotations passed.')
    # A shift between the alternatives is different from a carrier delay.
    for a, b in rng.uniform(-pi, pi, (100, 2)):
        relative = kron(rotation(J@G[2], a/2), rotation(J@G[2], b/2)) @ psi
        check(relative @ kron(G[0], G[0]) @ relative, -cos(a-b))
        check(relative @ kron(G[2], G[2]) @ relative, -1)
    print('100 relative phase tests: E_xx = -cos(a-b), E_zz = -1.')
    # Averaging over a forgotten pi rotation about z removes transverse spin
    # correlations while leaving K fixed. A real reflection swaps sectors.
    flip = kron(J @ G[2], I4)
    mixed = (rho + flip @ rho @ flip.T)/2
    check(K @ mixed, -mixed)
    check(tensor(mixed), np.diag([0, 0, -1]))
    reflected = kron(kron(I2, Z), I4) @ psi
    check(K @ reflected, reflected)
    print('Random half-turn: correlations (0, 0, -1), still K=-1.')
    print('One local clock reflection swaps sectors in the real model.')


def spacetime():
    # Metric (+---), c=1. Test the full real translation Casimir.
    for theta in np.linspace(0, pi, 181):
        a = 3*np.array([1., 1., 0., 0.])
        b = 2*np.array([1., cos(theta), sin(theta), 0.])
        q = [x*A + y*B for x, y in zip(a, b)]
        mass2 = -q[0]@q[0] + sum(m@m for m in q[1:])
        size = 12*(1-cos(theta))
        check(mass2, -size*K)
        check(mass2 @ minus, size*minus)
        check(mass2 @ plus, -size*plus)
    print('181 opening angles: invariant squares +12(1-cos theta) and its negative.')
    ac = kron(J, kron(I4, J))
    bc, ab = kron(I4, K), kron(K, I4)
    check(ac @ bc, -ab)
    both = (np.eye(64) - ac) @ (np.eye(64) - bc)/4
    check(np.linalg.matrix_rank(both), 16)
    check(ab @ both, -both)
    print('Spectator identity: K_AC = K_BC = -1 implies K_AB = -1.')


def independent_sources(w):
    # The four-mode real state is a product across the two sources AB and CD.
    pair = w[:, 0]
    links = kron(pair, pair)
    middle_k = kron(I4, kron(K, I4))
    check(links @ middle_k @ links, 0)
    check(np.linalg.norm((links + middle_k @ links)/2)**2, .5)
    print('Two independent real sources: cross-pair K=+1 weight 1/2.')


if __name__ == '__main__':
    exact, scalars = symmetry()
    finite_pulses(scalars)
    separation(exact)
    spacetime()
    independent_sources(exact)
