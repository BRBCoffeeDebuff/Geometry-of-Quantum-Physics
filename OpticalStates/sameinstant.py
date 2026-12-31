"""Contact and complete gate for a two-input four-output analyzer."""
from itertools import combinations
import numpy as np
from common import save

rng = np.random.default_rng(5805)
signs = np.array([[1,1,1], [1,-1,-1], [-1,1,-1], [-1,-1,1]])
x,y,z = signs.T / np.sqrt(3.)
U = np.column_stack((1+z,x-1j*y)) / (2*np.sqrt(1+z[:,None]))
R = np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
broken = np.eye(2)[[0,0,1,1]] / np.sqrt(2.)
targets = np.array([np.eye(4)[i]+np.eye(4)[j] for i,j in combinations(range(4),2)])
tol = 1e-10


def test(A,n,case,angle):
    t = (np.arange(n)+.5)/n
    f = np.ones(n,complex)
    g = np.exp(1j*angle*(t>.5))
    if case == "separate":
        f,g = np.sqrt(2.)*(t<.5),np.sqrt(2.)*(t>.5)
    if case == "winding":
        g = np.exp(2j*np.pi*t)
    # Columns are actual fields at the output. Integrate the two times separately.
    u = A[:,0,None]*f
    v = A[:,1,None]*g
    power = np.abs(u+v)**2
    deposit = power.mean(axis=1)
    cost = np.sum(power**2)/n
    near = np.min(np.linalg.norm(deposit-targets,axis=1))
    rt = np.vstack((f,g))
    M = rt@rt.conj().T/n
    pred = np.diag(A@M@A.conj().T).real
    assert np.max(abs(pred-deposit)) < tol
    full = []
    contact = []
    for s in (1,-1):
        gate = diag = norm = 0.
        for i in range(4):
            for j in range(4):
                pair = np.outer(u[i],v[j])+s*np.outer(v[i],u[j])
                w = np.abs(pair)**2
                norm += w.mean()/2
                if i==j:
                    gate += w.mean()/2
                    diag += np.diag(w).mean()
        ref = np.prod(abs(A)**2,axis=1).sum()*(1+s*abs(M[0,1])**2)
        assert max(abs(gate-ref),abs(norm-1)) < tol
        full.append(gate)
        contact.append(diag)
    # Exactly two counts on separate ports, using independent Poisson records.
    coherent = sum(np.exp(-deposit.sum())*deposit[i]*deposit[j]
                   for i,j in combinations(range(4),2))
    if A is not broken:
        assert max(abs(cost-np.mean((abs(f)**2+abs(g)**2)**2)/3),
                   abs(deposit@deposit-(4+np.trace(M@M).real)/6),
                   abs(contact[0]-2*np.mean(abs(f*g)**2)/3),abs(contact[1])) < tol
        assert near >= 1-1/np.sqrt(3.)-tol
        assert coherent <= 1.5*np.exp(-2)+tol
    return np.array([*deposit, cost, near, coherent, *contact, *full])


rows = []
maxerr = 0.
for mixer,A in (("tetra",U),("rotated",U@R),("parallel",broken)):
    assert np.linalg.norm(A.conj().T@A-np.eye(2)) < tol
    for case,phases in (("step",np.linspace(0,np.pi,33)),("separate",[0.]),("winding",[0.])):
        for angle in phases:
            a,b = (test(A,n,case,angle) for n in (32,64))
            maxerr = max(maxerr, abs(a-b).max())
            rows.append(dict(mixer=mixer,case=case,angle=angle,**dict(zip(
                "q1 q2 q3 q4 cost distance coherent_distinct plus_contact minus_contact plus_same minus_same".split(), b))))
assert maxerr < tol and min(r["distance"] for r in rows if r["mixer"]=="tetra") < 1-1/np.sqrt(3)+tol
assert rows[-1]["plus_same"] < tol and rows[-1]["cost"] < 1.01
save("sameinstant-data",rows)
print(len(rows),"rows. Maximum refinement",maxerr,rows[0],rows[33])
