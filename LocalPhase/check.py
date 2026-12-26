"""Classical phase and energy checks. Only real arithmetic, Python 3 + NumPy.

Use c = epsilon_0 = 1. No action quantum, state vector postulates or photon
counts enter the equations. The carrier model in the last test adds explicit
hypotheses, separate from Maxwell theory.
"""
from math import pi, sqrt
import numpy as np

rng = np.random.default_rng(7026)
I = np.eye(4)
L = np.array([[0., -1.], [1., 0.]])
X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
axes = (np.kron(X, np.eye(2)), np.kron(L, L), np.kron(Z, np.eye(2)))
target = axes[0] @ axes[1] @ axes[2]


def check(a, b):
    np.testing.assert_allclose(a, b, atol=2e-10, rtol=1e-11)


def basis(k, z):
    c, s = np.cos(k*z), np.sin(k*z)
    return np.column_stack((c, s)), k*np.column_stack((-s, c))


def classical_mode():
    # Spatial data only. Recover the time generator from the right-moving
    # vacuum equation d_t E = -d_z E in the real sine/cosine basis.
    z = np.arange(256)*2*pi/256
    for k in range(1, 33):
        f, dz = basis(k, z)
        d = np.linalg.lstsq(f, -dz, rcond=None)[0]
        check(f @ d, -dz)
        t = np.kron(np.eye(2), d)
        check(t.T, -t)
        omega = sqrt(-np.trace(t @ t)/4)
        check(omega, k)
        j = t/omega
        check(j @ j, -I)
        check(j, target)
        for g in axes:
            check(j @ g, g @ j)
        u = rng.normal(size=4)
        tau = rng.uniform(-2, 2)
        v = (np.cos(omega*tau)*I+np.sin(omega*tau)*j) @ u
        shifted, _ = basis(k, z-tau)
        check(f @ v.reshape(2, 2).T, shifted @ u.reshape(2, 2).T)
    print('32 vacuum modes: normalized time generator equals the note 04 turn.')
    # Solve for the symmetric matrices compatible with arbitrary phase.
    sym = []
    for i in range(4):
        for r in range(i+1):
            op = np.zeros((4, 4))
            op[i, r] = op[r, i] = 1
            sym.append(op)
    comm = np.array([op @ j - j @ op for op in sym]).reshape(10, 16)
    check(10-np.linalg.matrix_rank(comm, tol=1e-10), 4)
    check(np.linalg.matrix_rank(np.array([I, *axes]).reshape(4, 16)), 4)
    for _ in range(100):
        v, w = rng.normal(size=(2, 3))
        v, w = v/np.linalg.norm(v), w/np.linalg.norm(w)
        pv, pw = [(I + sum(x*g for x, g in zip(n, axes)))/2 for n in (v, w)]
        check(pv @ pw @ pv, (1+v@w)*pv/2)
    print('Phase-compatible symmetric dimension 4. 100 polarization splits passed.')
    # On +z waves the field duality quarter-turn rotates x and y.
    star = np.kron(L, np.eye(2))
    check(star @ star, -I)
    check(star @ j, j @ star)
    check((star @ I[:, 0]) @ (j @ I[:, 0]), 0.)
    for sign in (-1, 1):
        pol = (I - sign*star@j)/2
        check(np.trace(pol), 2.)
        check(star @ pol, sign*j @ pol)
    print('Field duality and time phase differ. Each helicity gives one sign.')


def energy_and_action():
    # Unit area, one periodic length 2*pi. A is the transverse vector
    # potential. Compute H and the independent canonical integral around
    # a period directly from space-time samples, without using H/omega.
    z = 2*pi*np.arange(128)/128
    volume = 2*pi
    print('  omega   peak E     energy/pi      action/pi     momentum_z/pi')
    for k, peak in [(1., 1.), (1., 2.), (2., 1.), (2., sqrt(2)), (3., 1.37)]:
        t = 2*pi*np.arange(96)/(96*k)
        theta = k*(z[None, :]-t[:, None])
        # A_x = peak*sin(theta)/k. Canonical momentum density is d_t A.
        dt_a = -peak*np.cos(theta)
        by = peak*np.cos(theta)
        ex = -dt_a
        energy = volume*np.mean((ex**2+by**2)/2, axis=1)
        momentum = volume*np.mean(ex*by, axis=1)
        action = (t[1]-t[0])*volume*np.sum(np.mean(dt_a*dt_a, axis=1))/(2*pi)
        check(energy, pi*peak**2)
        check(momentum, energy)
        check(energy, k*action)
        print(f'  {k:5.1f}    {peak:7.4f}    {energy[0]/pi:10.6f}     '
              f'{action/pi:10.6f}       {momentum[0]/pi:10.6f}')
    # Same first time derivative at an event, different common quarter turns.
    frequencies = np.array([1., 2.])
    amplitudes = np.array([1., .5])
    check(frequencies*amplitudes, 1.)
    check(amplitudes*np.sin(frequencies*0 + pi/2), [1., .5])


def square(p):
    return p[0]**2 - p[1:]@p[1:]


def boost(beta):
    b2 = beta@beta
    gamma = 1/sqrt(1-b2)
    lor = np.eye(4)
    lor[0, 0] = gamma
    lor[0, 1:] = lor[1:, 0] = -gamma*beta
    lor[1:, 1:] += gamma**2/(gamma+1)*np.outer(beta, beta)
    return lor


def frames():
    for _ in range(1000):
        m, n = rng.normal(size=(2, 3))
        m, n = m/np.linalg.norm(m), n/np.linalg.norm(n)
        lam = boost(m*rng.uniform(0, .995))
        k = rng.uniform(.1, 3.)*np.r_[1., n]
        p = rng.uniform(.1, 5.)*k
        kp, pp = lam @ k, lam @ p
        assert kp[0] > 0
        check(square(kp), 0.)
        check(pp[0]/kp[0], p[0]/k[0])
        check(kp[0]-kp[1:] @ (kp[1:]/kp[0]), 0.)
        # A timelike dispersion branch gives the same orientation.
        massive = k.copy()
        massive[0] = sqrt(k[0]**2+1)
        assert (lam@massive)[0] > 0
        check(square(lam@massive), 1.)
    # A spacelike phase freezes and reverses for physical observers.
    k = np.array([1., 2., 0., 0.])
    rates = [(boost(np.array([b, 0., 0.])) @ k)[0] for b in (0, .5, .8)]
    check(rates, [1., 0., -1.])
    # A wave-vector difference and a momentum difference need not agree.
    a, b = np.array([1., 0., 0., 0.]), np.array([1.25, .75, 0., 0.])
    check([square(a-b), square(3*a-b)], [-.5, 2.5])
    print('1000 boosts: causal phase sense preserved, null ray phase rate zero.')
    print('Spacelike control: observer frequencies +1, 0, -1.')
    print('Unequal scale control: wave difference square -0.5, momentum +2.5.')


def classical_exchange():
    # Four phase-matched classical modes in a chosen lab frame. This is
    # an idealized nonlinear Hamiltonian, not an interaction in free Maxwell.
    k = np.array([[1., 1, 0, 0], [1., -1, 0, 0],
                  [1., 0, 1, 0], [1., 0, -1, 0]]) @ boost(np.array([.6, 0, 0])).T
    for vector in k:
        check(square(vector), 0.)
    signs = np.array([1., 1., -1., -1.])
    check(signs @ k, 0.)
    omega = k[:, 0]
    g = .12

    def rhs(y):
        actions, angles = y[:4], y[4:]
        amp = g*sqrt(np.prod(actions))
        phase = signs @ angles
        return np.r_[signs*amp*np.sin(phase),
                     omega + amp*np.cos(phase)/(2*actions)]

    def interaction(y):
        return g*sqrt(np.prod(y[:4]))*np.cos(signs @ y[4:])

    start = np.array([.7, 1.1, 1.6, .9, -1., 0., 0., 0.])
    y = start.copy()
    dt = .001
    print('Four classical modes. Initial actions 0.7, 1.1, 1.6, 0.9.')
    for step in range(1, 401):
        a = rhs(y)
        b = rhs(y+dt*a/2)
        c = rhs(y+dt*b/2)
        d = rhs(y+dt*c)
        y += dt*(a+2*b+2*c+d)/6
        change = y[:4] - start[:4]
        check(change, signs*change[0])
        check(change @ k, 0.)
        check(interaction(y), interaction(start))
        if step in (1, 100, 200, 400):
            print(f'  t={step*dt:.3f}   common action exchanged {abs(change[0]):.9f}')
    assert abs(change[0]) > .01


def collision(m1, m2, forward=False):
    # On-shell nonforward elastic scattering in a centre-of-momentum
    # frame, followed by a change to a generic observer.
    e, f = sqrt(1+m1*m1), sqrt(1+m2*m2)
    v = np.array([1., 0., 0.])
    w = v if forward else np.array([0., .6, .8])
    lam = boost(np.array([.3, -.4, .1]))
    momenta = np.array([np.r_[e, v], np.r_[f, -v], np.r_[e, w], np.r_[f, -w]])
    p, q, new_p, new_q = momenta @ lam.T
    check([square(x) for x in (p, q, new_p, new_q)], [m1*m1, m2*m2]*2)
    check(p+q, new_p+new_q)
    return new_p-p, new_q-q


def scale_constraints():
    # Unknowns a_s convert mechanical momentum to the phase wavevector.
    # Each column uses the corresponding leg's actual momentum change.
    masses = [0., 1., 2., 3.]

    def edge(i, j, weights=(1., 1.), forward=False):
        dp, dq = collision(masses[i], masses[j], forward)
        rows = np.zeros((4, 4))
        rows[:, i], rows[:, j] = weights[0]*dp, weights[1]*dq
        return rows

    disconnected = np.vstack([edge(0, 1), edge(2, 3)])
    for name, bridge, count, example in [
        ('disconnected', np.zeros((4, 4)), 2, [1, 1, .5, .5]),
        ('forward only', edge(1, 2, forward=True), 2, [1, 1, .5, .5]),
        ('fundamental', edge(1, 2), 1, [1, 1, 1, 1]),
        ('second harmonic', edge(1, 2, (1, 2)), 1, [1, 1, .5, .5]),
    ]:
        r = np.vstack([disconnected, bridge])
        check(4-np.linalg.matrix_rank(r, tol=1e-10), count)
        check(r @ example, 0.)
        check(r @ (17*np.array(example)), 0.)
        print(f'{name:17} free scales {count}, example actions {(1./np.array(example)).tolist()}')
    # Requiring both incompatible links makes nonzero scales impossible.
    check(np.linalg.matrix_rank(np.vstack([disconnected, edge(1, 2),
                                           edge(1, 2, (1, 2))]), tol=1e-10), 4)
    print('Competing fundamental and harmonic constraints: no positive solution.')


if __name__ == '__main__':
    classical_mode()
    energy_and_action()
    frames()
    classical_exchange()
    scale_constraints()
