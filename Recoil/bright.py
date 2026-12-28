"""28B. Ordinary stimulated transfer at a tie. Propagate every occupation amplitude."""
from math import pi, sqrt, factorial, sin, log, ceil
from functools import lru_cache
from itertools import product
import csv
import numpy as np
from check import ROOT, save, evolve


@lru_cache(None)
def sector(K, m):
    return tuple(t for t in product(range(K+1), repeat=m) if sum(t) == K)


def prepare(K, m, name):
    basis = sector(K, m)
    w = np.ones(m, dtype=complex)
    if name == "phase":
        w[0] = 1j
    if name == "tilt":
        w[0] = 2.
    if name == "left":
        w[1:] = 0.
    w /= np.linalg.norm(w)
    a = np.array([sqrt(factorial(K)/np.prod([factorial(v) for v in n]))
                  * np.prod(w**n) for n in basis])
    rho = np.outer(a, a.conj())
    if name == "mixed":
        rho = np.diag(np.diag(rho))
    return rho


def addition(K, m, boson=True):
    before, after = sector(K, m), sector(K+1, m)
    x = np.zeros((m, len(after), len(before)))
    for j, n in enumerate(before):
        for i in range(m):
            v = list(n)
            v[i] += 1
            x[i, after.index(tuple(v)), j] = sqrt(v[i]) if boson else 1.
    return x


@lru_cache(None)
def direct(K, m, T, g, boson, detune, imbalance, tol):
    # Center with full source plus every active column with empty source.
    # Free source and receiver phase is common within this subspace.
    d, e = len(sector(K, m)), len(sector(K+1, m))
    links = np.ones(m)
    links[-1] *= imbalance
    arrow = np.zeros((d+m*e, d+m*e))
    arrow[d:, :d] = g*(addition(K, m, boson)*links[:, None, None]).reshape(-1, d)
    arrow += arrow.T
    frequencies = np.full(m, .5)
    frequencies[0] += detune
    bare = np.zeros((m+1, m+1))
    bare[0, 1:] = bare[1:, 0] = links

    def h(s, reverse=False):
        center = -.2+1.4*s*s*(3.-2*s)
        weights = .4*sin(pi*s)**2/sqrt(m)
        if reverse:
            return np.diag(np.r_[center, frequencies])+weights*bare
        return np.diag(np.repeat(np.r_[center, frequencies], [d]+[e]*m))+weights*arrow

    psi = evolve(h, np.eye(d+m*e, d), T, tol=tol)
    u = evolve(lambda s: -h(1-s, True), np.eye(m+1), T, tol=tol)
    return psi[:d], psi[d:].reshape(m, e, d), u


@lru_cache(None)
def two(T, strength, tol=1.e-12):
    # Independent RK45 propagation of a two-state comparison in a rotating frame.
    def h(s):
        return np.array([[1.4*(3*s*s-2*s**3)-.7, strength*.4*sin(pi*s)**2],
                         [strength*.4*sin(pi*s)**2, 0.]])
    return abs(evolve(h, np.array([1.,0.]), T, "RK45", tol)[1])**2


def one_body(K, m, rho):
    if K == 0:
        return np.zeros((m,m), complex)
    operators = addition(K-1, m)
    return np.array([[np.trace(rho @ a @ b.T) for b in operators] for a in operators])


def predict(K, m, rho, T, g, boson):
    b, r = two(T, g*sqrt((K+m)/m) if boson else g), two(T, 1.)
    if boson:
        state = (np.eye(m)+one_body(K, m, rho))/(K+m)
    else:
        ops = addition(K, m, False)
        state = np.array([[np.trace(x @ rho @ y.T)/m for y in ops] for x in ops])
    def c(phase):
        signs = np.ones(m, dtype=complex)
        signs[0] = np.exp(1j*phase)
        return ((1-b)*(1-r)+b*r*(signs @ state @ signs.conj()).real/m)
    return b*state, np.array([c(x) for x in (0.,pi/2,pi)]), b, r


def measure(K, m, rho, T, g, boson, detune, imbalance, tol):
    center, a, u = direct(K,m,T,g,boson,detune,imbalance,tol)
    rem = np.trace(center @ rho @ center.conj().T).real
    reduced = np.array([[np.trace(x @ rho @ y.conj().T) for y in a] for x in a])
    normerr = max(abs(rem+np.trace(reduced)-1.), abs(1.-np.linalg.norm(u[0])**2))
    def c(phase):
        # Independent contraction of amplitudes after reset. Source levels are orthogonal.
        signs = np.ones(m, dtype=complex)
        signs[0] = np.exp(1j*phase)
        new = np.einsum("i,ijk->jk", u[0, 1:]*signs, a)
        return abs(u[0,0])**2*rem+np.trace(new @ rho @ new.conj().T).real
    D, hel = np.nan, np.nan
    if m == 2 and np.trace(reduced).real>1.e-10:
        # Use actual priors given transfer. At a balanced input they are equal.
        x, y = a
        diff = (x @ rho @ x.conj().T-y @ rho @ y.conj().T)/np.trace(reduced)
        D = sum(abs(diff.diagonal()))
        hel = sum(abs(np.linalg.eigvalsh(diff)))
    return reduced, np.array([c(x) for x in (0.,pi/2,pi)]), normerr, D, hel


def trial(label, K=1, m=2, T=32, g=1., prep="balanced", boson=True,
          detune=0., imbalance=1.):
    rho = prepare(K, m, prep)
    args = K, m, rho, T, g, boson
    w, C, normerr, D, hel = measure(*args, detune, imbalance, 2.e-12)
    wl, Cl, *_ = measure(*args, detune, imbalance, 2.e-8)
    ref, returns, b_expected, r = predict(*args)
    error = max(np.max(abs(ref-w)), np.max(abs(returns-C)))
    refinement = max(np.max(abs(wl-w)), np.max(abs(Cl-C)))
    b = np.trace(w).real
    z = v = np.nan
    if m == 2 and b>1.e-10:
        z = (w[0,0]-w[1,1]).real/b
        v = 2.*abs(w[0,1])/b
        if boson and detune == 0. and imbalance == 1.:
            assert z*z+v*v <= (K/(K+2))**2+1.e-8
            if prep != "mixed":
                assert abs(z*z+v*v-(K/(K+2))**2)<1.e-8
    assert normerr<1.e-8
    if detune or imbalance != 1.:
        assert error>1.e-4
    else:
        assert error<1.e-8
    return dict(label=label, K=K, m=m, T=T, link=g, prep=prep, detune=detune, ratio=imbalance,
                coupling="oscillator" if boson else "shift", b=b, b_reset=r,
                b_reference=b_expected, q0=1-b, q1=w[0,0].real, q2=w[1,1].real,
                q3=w[2,2].real if m==3 else np.nan, z=z, v=v, C0=C[0], C90=C[1], Cpi=C[2],
                delta=C[0]-C[2], D_count=D, D_quantum=hel, norm_error=normerr,
                tie_prediction_error=error, refinement=refinement)


def run():
    data = [trial("original"), trial("identity", T=0), trial("off", g=0.),
            trial("detuned", detune=.1),trial("unequal", imbalance=.8)]
    with (ROOT/"sweep.csv").open() as src:
        row = next(r for r in csv.DictReader(src) if r["case"]=="bosonic")
    for key in ("q0","q1","q2","C0","Cpi"):
        assert abs(float(row[key])-data[0][key])<1.e-8
    assert abs(data[0]["D_count"]-2/3)<1.e-8 and abs(data[0]["D_quantum"]-sqrt(8/9))<1.e-8
    for T in (8,32,128):
        data.append(trial("target", boson=False, T=T))
        for K in (0,1,2,3,6):
            fit = trial("fixed", K=K, T=T, g=sqrt(2/3))
            if K==1:
                assert abs(fit["b"]-fit["b_reset"])<1.e-8
            data.append(fit)
    for m in (2,3):
        for K in (1,2,3):
            for prep in ("phase","tilt","left","mixed"):
                data.append(trial("input", K=K, m=m, g=sqrt(m/(K+m)), prep=prep))
    save("bright-data", data)
    nominal = [d for d in data if d["label"] not in ("detuned","unequal")]
    print(len(data), "rows", max(d["tie_prediction_error"] for d in nominal),
          max(d["norm_error"] for d in data), max(d["refinement"] for d in data))
    target = next(d for d in data if d["label"]=="target" and d["T"]==128)
    eta = .92*.96
    diff = eta*(target["delta"]-1/3)-.02
    n = ceil(((sqrt(log(100))+sqrt(log(20)))/diff)**2)
    print("n per setting", n, "threshold", eta/3+.01+sqrt(log(100)/n),
          "expected", eta*target["delta"])


if __name__ == "__main__":
    run()
