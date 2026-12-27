"""Note 23B. Calibrate overlapping rotations, enumerate orientation obstructions."""
import csv
from itertools import combinations, product
from math import comb
from pathlib import Path

import numpy as np
from scipy.linalg import expm

ROOT = Path(__file__).resolve().parent
SEED = 230024
TOL = 1e-10
J = np.array([[0., -1.], [1., 0.]])


def write(name, headings, rows):
    with (ROOT/name).open("w") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(headings.split())
        w.writerows(rows)


def rot(t):
    return np.cos(t)*np.eye(2) + np.sin(t)*J


def bracket(a, b):
    return a@b - b@a


def plane(n, i, j):
    axes = list(combinations(range(n), 2))
    start = n + 2*axes.index(tuple(sorted((i, j))))
    return slice(start, start+2)


def vec(a):
    n = len(a)
    v = np.zeros(n*n)
    v[:n] = a.diagonal().real
    for i,j in combinations(range(n), 2):
        v[plane(n,i,j)] = a[i,j].real, a[i,j].imag
    return v


def mat(v):
    n = round(np.sqrt(len(v)))
    a = np.diag(v[:n]).astype(complex)
    for i,j in combinations(range(n), 2):
        x, y = v[plane(n,i,j)]
        a[i,j], a[j,i] = x + 1j*y, x - 1j*y
    return a


def superop(h):
    # Ground truth calibration instrument, on the real vector space of Hermitian matrices.
    return np.stack([vec(bracket(h, mat(x))) for x in np.eye(len(h)**2)], axis=1)


def pair(n, i, g):
    h = np.zeros((n,n), dtype=complex)
    h[0,i], h[i,0] = g, -np.conjugate(g)
    return h


def reference(n, rng):
    # Each edge has its own independent choice of origin and sense.
    Q = np.eye(n*n)
    for i,j in combinations(range(n), 2):
        s = plane(n,i,j)
        Q[s,s] = rot(rng.uniform(-np.pi, np.pi)) @ np.diag([1, rng.choice([-1,1])])
    raw, unobserved = {}, {}
    for i in range(1, n):
        a = rng.uniform(-np.pi,np.pi)
        raw[i], unobserved[i] = [], []
        for g in (np.exp(1j*a), 1j*np.exp(1j*a)):
            # Deliberately add independent diagonal phase drift to the two lifts.
            h = pair(n,i,g) + 1j*np.diag(rng.normal(size=n))
            unobserved[i].append(h)
            raw[i].append(Q @ superop(h) @ Q.T)
    return raw, Q, unobserved


def infer(raw, incomplete=False):
    # Only raw real generators enter. No reference basis, complex state or hidden h.
    n = len(raw)+1
    P, signs, operators = np.eye(n*n), {}, {}
    for i, (a,b) in raw.items():
        edge = plane(n,0,i)
        lifts = (a,b,bracket(a,b))
        def face(v):
            return [*(v[0,edge]/2), v[edge,edge][1,0]]
        G = np.stack([face(v) for v in lifts], axis=1)
        if incomplete:  # Failed variant retained as a regression test
            lifts, G = lifts[:2], G[:2,:2]
        C = np.linalg.inv(G)
        # Match all three coefficients on the face, including ZERO phase drift.
        x,y = [sum(C[l,k]*v for l,v in enumerate(lifts)) for k in range(2)]
        operators[i] = x,y
        for j in raw:
            if i==j:
                continue
            out, col = plane(n,0,j), plane(n,i,j).start
            signs[i,j] = np.sign(np.linalg.det(np.stack([x[out,col],y[out,col]],axis=1)))
    senses = {i: (1 if i==1 else signs[1,i]) for i in raw}
    for i in raw:
        edge = plane(n,0,i)
        P[edge,edge] = np.diag([1., senses[i]])
    for i,j in combinations(raw,2):
        v, z = plane(n,0,j), plane(n,i,j)
        P[z,z] = P[v,v] @ operators[i][0][v,z]
    pure = {}
    for i,(a,b) in operators.items():
        b = b*senses[i]
        h = bracket(a,b)/2
        pure[i] = [-bracket(h,b)/2, bracket(h,a)/2]
    return P, pure


def predict_generator(transformed, i, n):
    # Reconstruct arbitrary lifted drifts using only the population and pivot rows.
    g = transformed[0,plane(n,0,i)] @ np.array([1.,1j])/2
    h = pair(n,i,g)
    for k in range(1,n):
        v = plane(n,0,k)
        h[k,k] = -1j*transformed[v,v][1,0]
    return h


def check_recovery():
    rng = np.random.default_rng(SEED)
    rows = []
    for n in (3,4,5):
        for trial in range(48):
            raw, Q, hidden = reference(n,rng)
            P, pure = infer(raw)
            orth = np.max(abs(P@P.T-np.eye(n*n)))
            pure_error = max(np.max(abs(P@pure[i][j]@P.T-superop(pair(n,i,g))))
                             for i in raw for j,g in enumerate((1,1j)))
            # Hold out a linear combination and times, and do not use the reference in prediction.
            combined = np.zeros_like(Q)
            predicted = np.zeros((n,n), complex)
            actual = np.zeros_like(predicted)
            for i in raw:
                for j in range(2):
                    coeff = rng.normal()
                    combined += coeff * raw[i][j]
                    actual += coeff * hidden[i][j]
                    predicted += coeff * predict_generator(P@raw[i][j]@P.T,i,n)
            operator_error = np.max(abs(P@combined@P.T-superop(predicted)))
            v = rng.normal(size=(n,3))+1j*rng.normal(size=(n,3))
            rho = v@v.conj().T
            rho /= np.trace(rho)
            t = rng.uniform(-3.,3.)
            evol = expm(t*predicted)
            out = evol@mat(P@Q@vec(rho))@evol.conj().T
            actual_evol = expm(t*actual)
            direct = actual_evol@rho@actual_evol.conj().T
            odds = np.max(abs(np.diag(out)-np.diag(direct)))
            real_out = expm(t*combined) @ (Q@vec(rho))
            error = np.max(abs(vec(out)-P@real_out))
            spectrum = np.max(abs(np.linalg.eigvalsh(rho)-np.linalg.eigvalsh(out)))
            errors = [orth,pure_error,operator_error,odds,error,spectrum]
            assert max(errors)<TOL, (n, trial, errors)
            rows.append([n, trial, *errors])
    write("frames.csv", "paths trial orthogonality pure_generators combined_generator "
          "port_error evolution_error eigenvalue_error", rows)
    print("Max recovery errors:", np.max(np.array(rows)[:,2:],axis=0))


def block(s,e):
    # Raw transfer B(1), B(i) between two real planes, not assumed compatible across edges.
    b = np.diag([1., e])
    c = s*J@b
    zero = np.zeros((2,2))
    def skew(x):
        return np.block([[zero,x],[-x.T,zero]])
    d = bracket(skew(b),skew(c))/2
    assert np.array_equal(d[:2,:2],s*J) and np.array_equal(d[2:,2:],-s*e*J)
    return b,c,d[:2,:2],d[2:,2:]


def test_all_signs():
    # For each plane ij use one raw coordinate system for BOTH ordered controls.
    # All constraints are local in a pair of directed incidence signs, or in a triangle.
    options = list(product((-1,1),repeat=2))
    blocks = {k:block(*k) for k in options}
    good = {}
    for u,v in product(options, repeat=2):
        b,c,_,_ = blocks[u]
        _,_,on_i,on_ij = blocks[v]
        # [H_j, K_i(1)] must have the same transfer as K_i(i * rate_on_i).
        direct = 2*J@b - b@on_ij - on_i[1,0]*c
        # Before aligning the pivot planes the determinant relation depends on s.
        good[u,v] = np.max(abs(direct))==0
        assert good[u,v] == (u[0]==v[0] and u[1]*v[1]==-v[0])
    rows = []
    for n in (3,4,5):
        leaves = range(1,n)
        edges = list(combinations(leaves,2))
        valid_pair = [(u,v) for u,v in product(options, repeat=2)
                      if good[u,v] and good[v,u]]
        passed = 0
        for labels in product(valid_pair, repeat=len(edges)):
            key = {}
            for (i,j),(u,v) in zip(edges, labels):
                key[i,j], key[j,i] = u,v
            ok = True
            for i,j in edges:
                b,c,_,_ = blocks[key[i,j]]
                for k in leaves:
                    if k==i or k==j:
                        continue
                    dest = blocks[key[k,j]][2]
                    src = blocks[key[k,i]][2]
                    direct = dest@b - src[1,0]*c
                    if np.max(abs(direct))>0:
                        ok = False
            # Independent solvability check over all choices of orientation at the pivot.
            lift = any(all(key[i,j][0] == a[i-1]*a[j-1] for i,j in edges)
                       for a in product((-1,1),repeat=n-1))
            assert ok == lift
            passed += ok
        full = 16**len(edges)
        assert passed == 2**(n-2+comb(n-1,2))
        rows.append([n, full, len(valid_pair)**len(edges), passed, full-passed])
    write("orientations.csv","paths candidate_assignments after_pair_test after_triangle_test rejected",rows)
    print("Sign checks",rows)


def failures():
    raw,_,_ = reference(3,np.random.default_rng(SEED))
    P,pure = infer(raw,incomplete=True)
    incomplete = max(np.max(abs(P@pure[i][j]@P.T-superop(pair(3,i,g))))
                     for i in raw for j,g in enumerate((1,1j)))
    assert incomplete > 1.
    b,c,on_i,on_ij = block(-1,-1)
    valid = np.max(abs(2*J@b - b@on_ij - on_i[1,0]*c))
    assert valid == 0  # Equal negative determinants, rejected by the first draft.
    # A free rotation of 12 through pi while keeping both other fringes fixed.
    a = np.ones((3,3))/3
    a[1,2] *= -1
    a[2,1] *= -1
    phase = np.linalg.eigvalsh(a)[0]
    assert abs(phase+1/3)<TOL
    # Max overlap across the convex hull of states using at most two of three blocks.
    target = np.array([1.,0.,1.,1.])/np.sqrt(3)
    disconnected = max(sum(target[k]**2 for k in range(4) if k not in blockset)
                       for blockset in [(0,1),(2,),(3,)])
    assert abs(disconnected-2/3)<TOL
    print("Failed variants: partial calibration, corrected bracket residual, "
          "free phase, disconnected overlap", incomplete,valid,phase,disconnected)


def phase_control():
    rows = []
    # The deliberately inconsistent gate has a correct action on the 01 face but
    # twists the transfer between the 02 and 12 fringe planes relative to the other mixer.
    q = np.ones((3,3),complex)/3
    axes = np.eye(3)
    singles = [np.outer(x,x) for x in axes]
    pairs = [np.outer(x+y,x+y)/2 for x,y in combinations(axes,2)]
    for angle in (0., np.pi/30, np.pi/3, np.pi/2, np.pi, -np.pi/3):
        g = superop(pair(3,1,-1.))
        j, k = plane(3,0,2), plane(3,1,2)
        g[j,k] = -rot(angle)
        g[k,j] = rot(angle).T
        L = expm(g*np.pi/4)
        output = mat(L@vec(q))
        h = output[np.ix_([0,2],[0,2])]
        values, directions = np.linalg.eigh(h)
        analyzer = directions[:,0]
        def measure(state):
            two = mat(L@vec(state))[np.ix_([0,2],[0,2])]
            return (analyzer.conj()@two@analyzer).real
        rates = np.array([measure(x) for x in pairs+singles])
        indirect = (2*rates[:3].sum()-rates[3:].sum())/3
        standard = expm(pair(3,1,-1.)*np.pi/4)
        ideal = (standard@q@standard.T.conj())[np.ix_([0,2],[0,2])]
        reference_rate = (analyzer.conj()@ideal@analyzer).real
        assert abs(reference_rate-(1-1/np.sqrt(1+8*np.sin(angle/2)**2))/6)<TOL
        predicted = (1-np.sqrt(1+8*np.sin(angle/2)**2))/6
        assert abs(predicted-values[0]) < TOL and abs(indirect-predicted)<TOL
        assert rates.min() > -TOL and rates.max() < 1+TOL
        if angle:
            assert values[0] < -1e-4
        rows.append([angle/np.pi,*rates,indirect,values[0],predicted,reference_rate])
    write("triangle.csv","phase_over_pi p01 p02 p12 p0 p1 p2 reconstructed direct formula standard_same_analyzer",rows)
    for n in (3,4,5):
        a = (2*np.eye(n)-np.ones((n,n)))/n
        assert min(np.linalg.eigvalsh(a[np.ix_(v,v)])[0] for v in combinations(range(n),2))>=-TOL
        assert abs(np.linalg.eigvalsh(a)[0]-(2/n-1))<TOL


if __name__ == "__main__":
    check_recovery()
    test_all_signs()
    phase_control()
    failures()
