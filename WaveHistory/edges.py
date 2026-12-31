"""27X. One missing boundary edge. Full tensor propagation vs conditional weights."""
from itertools import combinations
from math import ceil, log, sqrt
import numpy as np
from join import save

TOL = 1.e-10
CASES = {"three": (1/3,)*3, "flat": (.25,)*4,
         "tilt": (.75, 1/12, 1/12, 1/12), "limit": (1., 0., 0., 0.),
         "asymmetric": (.45, .32, .2, .03),
         "aligned": (.4, .4, .1, .1), "turned": (.4, .1, .4, .1)}


def array(d):
    if d == 3:
        return [(s, j, (j+s)%3, (j+2*s)%3) for s in range(d) for j in range(d)]
    assert d == 4
    cycle = [0, 2, 3, 1]
    return [(s, j, j^s, j^cycle[s], j^cycle[cycle[s]]) for s in range(d) for j in range(d)]


def design(d):
    a = np.asarray(array(d))
    for i, j in combinations(range(a.shape[1]), 2):
        assert len(set(zip(a[:, i], a[:, j]))) == d*d
    rows = np.stack([(a[:, j] == k).astype(int) for j in range(4) for k in range(d)])
    rank = np.linalg.matrix_rank(rows)
    free = d*d-rank
    assert free == (d-1)*(d-3)
    if d == 4:
        basis = np.stack([(a[:, 4] == k)*1-(a[:, 4] == 0)*1 for k in range(1, 4)]).T
        assert not (rows @ basis).any() and np.linalg.matrix_rank(basis) == free
    return dict(d=d, rows=d*d, constraints=len(rows), rank=rank, free=free)


def encode(r, tagged):
    d = len(r)
    v = np.zeros((d,)*4, complex)
    phase = np.zeros_like(v)
    for row in array(d):
        s, j, b, c = row[:4]
        power = 1/d if d == 3 else r[row[4]]
        factor = np.exp(1j*(s+j+1)*(s+2*j+3)*.37) if tagged else 1.
        v[s, j, b, c] = sqrt(power)*factor
        phase[s, j, b, c] = factor
    flat = v.reshape(d, -1)
    assert np.linalg.norm(flat @ flat.conj().T-np.eye(d)) < TOL
    return v, phase


def marginal(pure, keep):
    perm = list(keep)+[j for j in range(pure.ndim) if j not in keep]
    mat = pure.transpose(perm).reshape(pure.shape[0]**len(keep), -1)
    return mat @ mat.conj().T


def decoder(leg, phase, correct=True):
    d = len(phase)
    u = np.zeros((d, d, d, d), complex)
    for row in array(d):
        s, z = row[0], row[leg]
        a, b = [row[i] for i in (1, 2, 3) if i != leg]
        u[s, z, a, b] = phase[tuple(row[:4])].conj() if correct else 1.
    u = u.reshape(d*d, d*d)
    assert np.linalg.norm(u @ u.conj().T-np.eye(d*d)) < TOL
    return u


def recover(v, leg, u, ket=None):
    d = len(v)
    if ket is None:
        # A maximally entangled input with an untouched reference.
        rho = marginal(v/sqrt(d), [i for i in range(4) if i != leg])
        lift = np.kron(np.eye(d), u)
        out = (lift @ rho @ lift.conj().T).reshape((d,)*6)
        return np.trace(out, axis1=2, axis2=5).reshape(d*d, d*d)
    full = np.tensordot(ket, v, axes=1)
    rho = marginal(full, [i for i in range(3) if i != leg-1])
    out = (u @ rho @ u.conj().T).reshape((d,)*4)
    return np.trace(out, axis1=1, axis2=3)


def predict(r, leg):
    # Conditional law in the erased leg, computed without encoding.
    d = len(r)
    if d == 3:
        return np.ones((d, d))/d
    shift = {1: [0, 3, 1, 2], 2: [0, 2, 3, 1], 3: [0, 1, 2, 3]}[leg]
    return np.array([[r[z ^ shift[s]] for z in range(d)] for s in range(d)])


def inspect(name, r, tagged, spectra, stats, tests):
    v, phase = encode(r, tagged)
    d = len(r)
    eye = np.eye(d)
    bell = eye.reshape(-1)/sqrt(d)
    states = [(v/sqrt(d), "reference"), (v.sum(axis=0)/sqrt(d), "flat_ket")]
    for state, label in states:
        for size in range(1, state.ndim):
            for part in combinations(range(state.ndim), size):
                rho = marginal(state, part)
                if size == 1:
                    assert np.linalg.norm(rho-eye/d) < TOL
                eig = np.linalg.eigvalsh(rho)[::-1]
                pos = eig[eig > TOL]
                if label == "reference":
                    expected = np.tile(np.asarray(r)/d, d) if size == 2 else np.ones(d)/d
                    assert np.allclose(pos, sorted(expected[expected > 0], reverse=True), atol=TOL, rtol=0)
                names = "RABC" if label == "reference" else "ABC"
                spectra.append(dict(case=name, phase=int(tagged), input=label,
                                    part="".join(names[i] for i in part), rank=len(pos),
                                    bits=-np.sum(pos*np.log2(pos)),
                                    eigenvalues=" ".join(format(x, ".12g") for x in pos)))
    for leg in (1, 2, 3):
        u = decoder(leg, phase)
        bad = decoder(leg, phase, False)
        p = predict(r, leg)
        bc = np.sqrt(p) @ np.sqrt(p).T
        ref = recover(v, leg, u)
        fidelity = (bell @ ref @ bell).real
        broken = (bell @ recover(v, leg, bad) @ bell).real
        ideal = np.zeros_like(ref)
        idx = np.arange(d)*(d+1)
        ideal[np.ix_(idx, idx)] = bc/d
        err = np.linalg.norm(ref-ideal)
        assert err < TOL and abs(fidelity-bc.mean()) < TOL
        label_err, leak_err = 0., 0.
        for s in range(d):
            out = recover(v, leg, u, eye[s])
            label_err = max(label_err, np.linalg.norm(out-np.outer(eye[s], eye[s])))
            leak_err = max(leak_err, np.linalg.norm(marginal(v[s], [leg-1])-np.diag(p[s])))
        assert max(label_err, leak_err) < TOL
        stats.append(dict(case=name, phase=int(tagged), erased="RABC"[leg],
                          fidelity=fidelity, formula=bc.mean(), uncorrected=broken,
                          reference_error=err, label_error=label_err, conditional_error=leak_err))
        for s, t in combinations(range(d), 2):
            probe = (eye[s]+eye[t])/sqrt(2)
            for angle in (0, .5, 1.):
                ket = (eye[s]+np.exp(1j*np.pi*angle)*eye[t])/sqrt(2)
                out = recover(v, leg, u, ket)
                plus = (probe @ out @ probe).real
                wrong = (probe @ recover(v, leg, bad, ket) @ probe).real
                expected = .5*(1+bc[s,t]*np.cos(np.pi*angle))
                assert abs(plus-expected) < TOL
                for j in range(1, 4):
                    single = marginal(np.tensordot(ket, v, axes=1), [j-1])
                    law = predict(r, j)
                    assert np.linalg.norm(single-np.diag(.5*(law[s]+law[t]))) < TOL
                tests.append(dict(case=name, phase=int(tagged), erased="RABC"[leg], s=s, t=t,
                                  angle_pi=angle, visibility=bc[s,t], plus=plus,
                                  uncorrected_plus=wrong, plus_error=abs(plus-expected)))

def instrument(tests):
    cells = []
    for row in tests:
        if (row["case"] not in ("flat", "tilt") or row["phase"] or row["erased"] != "C"
                or row["s"] or row["t"] != 1 or row["angle_pi"] != 0):
            continue
        plus = .9*(.02+.96*row["plus"])
        cells.append(dict(case=row["case"], plus=plus, minus=.9-plus, fail=.1, score=2*plus-.9))
    gap = cells[0]["score"]-cells[1]["score"]
    n = ceil(4*(sqrt(log(100))+sqrt(log(20)))**2/(gap-.04)**2)
    print("Scores", cells, "gap", gap, "n", n, "critical", .02+2*sqrt(log(100)/n))
    save("edges-readout", cells)


def main():
    save("edges-rank", [design(d) for d in (3, 4)])
    spectra, stats, tests = [], [], []
    for name, weights in CASES.items():
        for tagged in (False, True):
            inspect(name, weights, tagged, spectra, stats, tests)
    assert any(s["case"] == "flat" and s["uncorrected"] < .8 for s in stats)
    for first, second in zip([s for s in spectra if s["case"] == "aligned"],
                             [s for s in spectra if s["case"] == "turned"]):
        assert first["part"] == second["part"] and abs(first["bits"]-second["bits"]) < TOL
        assert first["eigenvalues"] == second["eigenvalues"]
    save("edges-spectra", spectra)
    save("edges-recovery", stats)
    save("edges-fringes", tests)
    instrument(tests)
    print(len(spectra), len(stats), len(tests),
          max(t["plus_error"] for t in tests),
          max(s["reference_error"] for s in stats),
          max(s["label_error"] for s in stats),
          max(s["conditional_error"] for s in stats))


if __name__ == "__main__":
    main()
