"""43G. Check bracket geometry and occupation amplitudes by finite matrices."""
from math import ceil, exp, log, sqrt
import numpy as np
from scipy.linalg import block_diag

from common import save

sx = np.array([[0., 1], [1, 0]])/2
sy = np.array([[0., -1j], [1j, 0]])/2
create = np.array([[0., 0.], [1., 0.]])
eye = np.eye(2)


def bracket(a, b):
    return (a@b-b@a)/1j


def inner(a, b):
    return 2*np.vdot(a, b).real


def test(label, wa, wb):
    wa, wb = np.array(wa), np.array(wb)
    X = block_diag(*(sqrt(t)*sx for t in wa))
    Y = block_diag(*(sqrt(t)*sy for t in wb))
    Z = bracket(X, Y)
    L, M = bracket(Z, X), bracket(Y, Z)
    r = inner(Z, Z)
    d1 = inner(L-r*Y, L-r*Y)
    d2 = inner(M-r*X, M-r*X)
    assert abs(inner(X, X)-1)+abs(inner(Y, Y)-1)+abs(inner(X, Y)) < 1e-10
    assert abs(r-wa@wb)+abs(inner(L, Y)-r)+abs(inner(M, X)-r) < 1e-10
    assert max(d1, d2) <= r*(1-r)+1e-10
    return dict(case=label, rho=r, left=inner(L, L), right=inner(M, M), residual1=d1,
                residual2=d2, bound=r*(1-r), wrong_unit_closure=inner(L-Y, L-Y))


def ladder(weights):
    R = np.zeros((2**len(weights), 2**len(weights)))
    for j, w in enumerate(weights):
        R += sqrt(w)*np.kron(np.kron(np.eye(2**j), create), np.eye(2**(len(weights)-1-j)))
    return R


def instrument(label, w):
    R = ladder(w)
    K = R/sqrt(3)
    for j in range(len(K)):
        if j.bit_count() >= 3:
            K[:,j] = 0.
    norm = np.linalg.norm(K, 2)
    assert norm <= 1+1e-10
    v = np.zeros(len(K))
    v[0] = 1.
    prob = [1.]
    for _ in range(3):
        v = K@v
        prob.append(v@v)
    r = sum(x*x for x in w)
    s = sum(x**3 for x in w)
    assert abs(prob[2]*9-2*(1-r))+abs(prob[3]*27-6*(1-3*r+2*s)) < 1e-10
    return dict(case=label, rho=r, norm=norm, two_norm=9*prob[2], three_norm=27*prob[3],
                none=1-prob[1], one=prob[1]-prob[2], two=prob[2]-prob[3], all_three=prob[3])


def main():
    a, b = [.5, .5, 0.], [2/3, 1/6, 1/6]
    weights = {"maximum": [1., 0., 0.], "A": a, "B": b, "asymmetric": [.71, .18, .11]}
    cases = [test(key, w, w) for key, w in weights.items()]
    cases.append(test("held-unequal", [.57,.3,.13], [.24,.68,.08]))
    save("maxpair-data", cases)
    save("maxpair-instrument", [instrument(key, w) for key, w in weights.items()])
    bound = [test("one-shared", [1.,0.], [r,1-r]) for r in np.linspace(0.,1.,51)]
    assert max(abs(row["residual1"]-row["bound"]) for row in bound) < 1e-10
    save("maxpair-bound", bound)
    near = []
    for e in (.001, .003, .01, .03, .1, .2, .4, .6, .8, 1.):
        pair = [instrument(key, [1-e]+[v*e for v in w]) for key, w in [("A",a),("B",b)]]
        diff = pair[1]["all_three"]-pair[0]["all_three"]
        assert abs(diff-2*e**3/81) < 1e-10 and abs(pair[0]["rho"]-pair[1]["rho"]) < 1e-10
        near.append(dict(epsilon=e, rho=pair[0]["rho"], triple1=pair[0]["all_three"],
                         triple2=pair[1]["all_three"], gap=diff))
    save("maxpair-near", near)
    design = []
    for fraction in (0., .02, .05, .1, .2):
        bias = fraction*2/81
        gap = 1/81-bias
        n = ceil(log(100)/(2*gap**2))
        design.append(dict(bias=bias, threshold=1/81, samples=n, tail=exp(-2*n*gap**2)))
    save("maxpair-sampling", design)
    print("matched", cases[1:3], design[3])


if __name__ == "__main__":
    main()
