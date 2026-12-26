"""Exact algebra checks for notes 08 and 09. Requires SymPy (tested with 1.14).
Run with python3 checks_phase_cavity.py. No sampling or numerical fitting.
"""
from itertools import product
import sympy as sp


def check_reference():
    j = sp.Matrix([[0, -1], [1, 0]])
    unit = sp.eye(16)

    def pair(i, k):
        return sp.kronecker_product(*(j if a in (i, k) else sp.eye(2)
                                      for a in range(4)))

    target, ref, left, right = pair(0, 1), pair(2, 3), pair(0, 2), pair(1, 3)
    for p, q in product((target, ref, left, right), repeat=2):
        assert p.T == p and p*p == unit and p*q == q*p
    assert left*right == target*ref
    for t, r in product((-1, 1), repeat=2):
        sector = (unit + t*target)*(unit + r*ref)/4
        assert sector.trace() == 4 and sector**2 == sector
        assert (unit - left*right)*sector/2 == int(t != r)*sector
    # All real symmetric local effects lie in the span of these three.
    basis = [sp.eye(2), sp.diag(1, -1), sp.Matrix([[0, 1], [1, 0]])]
    for u, v in product(basis, repeat=2):
        assert (sp.kronecker_product(u, v)*sp.kronecker_product(j, j)).trace() == 0
    T, omega = sp.symbols("T omega", positive=True)
    x = T/3
    assert sp.simplify(T-x-2*x) == 0
    # Squared norm of the opposed pair plus the extremal null target.
    gap = sp.factor(omega**2 - (2*x-omega)**2)
    assert sp.simplify(gap + 4*T*(T-3*omega)/9) == 0
    for t, r, s in product((-1, 1), repeat=3):
        time = 3 + t + 15*(r+s)
        space = 5*(r-s)
        assert (time**2-space**2 < 0) == (r != s)
    print("Reference: local blindness, parity identity, extremal cone and rest example OK")


def check_integral():
    x, y, z, w, a, b, h = sp.symbols("x y z w a b h", real=True)
    sin, cos = sp.sin, sp.cos
    P = (1+a*sin(x)*sin(y)*sin(z)*cos(w))/2
    V = (1+(b+h*cos(z))*cos(w))/2
    jac = sp.Matrix([P, cos(x), V, cos(y)]).jacobian([x, y, z, w])
    det = sp.trigsimp(4*jac.det())
    integrand = a*sin(x)**2*sin(y)**2*(b*cos(z)+h)*sin(w)*cos(w)
    assert any(sp.trigsimp(det-sign*integrand) == 0 for sign in (-1, 1))
    total = sp.integrate(integrand, (x, 0, sp.pi), (y, 0, sp.pi),
                         (z, 0, sp.pi), (w, 0, sp.pi/2))
    assert sp.simplify(total-a*h*sp.pi**3/8) == 0
    assert total.subs({a: sp.Rational(1, 4), h: sp.Rational(1, 4)}) == sp.pi**3/128
    print("Symmetry-only control: normalized absolute integral =", total)


def check_mode():
    x, y, z, t, A = sp.symbols("x y z t A", real=True)
    u, v, w = sp.symbols("u v w", real=True)
    sin, cos = sp.sin, sp.cos
    k = sp.Matrix([1, 1, 1])
    omega = k.norm()
    e2 = sp.Matrix([1, -1, 0])/sp.sqrt(2)
    e1 = e2.cross(k/omega)
    assert e1 == sp.Matrix([-1, -1, 2])/sp.sqrt(6)
    pos = x, y, z

    def curl(vec):
        return sp.Matrix([sp.diff(vec[(i+2) % 3], pos[(i+1) % 3])
                          - sp.diff(vec[(i+1) % 3], pos[(i+2) % 3])
                          for i in range(3)])

    def zero(vec):
        assert all(sp.trigsimp(e) == 0 for e in vec), vec

    potential = A*cos(omega*t)*sp.Matrix([
        e1[i]*cos(pos[i])*sin(pos[(i+1) % 3])*sin(pos[(i+2) % 3])
        for i in range(3)])
    electric, magnetic = -potential.diff(t), curl(potential)
    zero(curl(magnetic)-electric.diff(t))
    zero(curl(electric)+magnetic.diff(t))
    assert sp.simplify(electric.dot(magnetic)) == 0
    assert sp.simplify(magnetic[0].subs({y: 0, z: 0, t: 0}) -
                       omega*A*e2[0]*sin(x)) == 0
    X = sp.Matrix([-electric[2], magnetic[1], -magnetic[0]])
    X = X.subs({t: (w+sp.pi)/omega, x: u+sp.pi/2, y: v+sp.pi/2})
    scale = omega*A*cos(z)
    a = [e1[2], -e2[1], e2[0]]
    predicted = scale*sp.Matrix([a[0]*sin(w)*cos(u)*cos(v),
                                 -a[1]*cos(w)*sin(u)*cos(v),
                                 -a[2]*cos(w)*cos(u)*sin(v)])
    zero(X-predicted)
    jac = X.jacobian([w, u, v]).subs({w: 0, u: 0, v: 0})
    assert sp.simplify(jac.det()-scale**3*sp.prod(a)) == 0
    s = sum(ai**2 for ai in a)
    bound = sp.simplify(2*sp.prod(a)/s)
    assert bound == sp.sqrt(6)/5
    print("Standing mode: Maxwell equations, edge and slice OK. Bound coefficient =", bound)


if __name__ == "__main__":
    check_reference()
    check_integral()
    check_mode()
