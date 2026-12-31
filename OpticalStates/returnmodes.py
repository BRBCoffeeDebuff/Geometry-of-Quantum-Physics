"""Four unresolved groups. Return the field with phase masks and project back."""
import numpy as np
from itertools import combinations
from scipy.linalg import block_diag
from common import save

rng = np.random.default_rng(5806)
sgn = np.array([[1,1,1], [1,-1,-1], [-1,1,-1], [-1,-1,1]])
pauli = np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
I = np.eye(2)
tol = 1e-10


def haar(n,m):
    return np.linalg.qr(rng.normal(size=(n,m))+1j*rng.normal(size=(n,m)))[0]


def model(r,capped):
    if capped:
        B = np.array([r, np.sqrt((1-r*r)/2), np.sqrt((1-r*r)/2)])[:,None,None]*pauli
    else:
        B = np.array([r*I,pauli[2]/np.sqrt(3.),pauli[2]/np.sqrt(3.)])
    return np.array([(I+np.einsum("i,ijk->jk",s,B))/4 for s in sgn])


def sorter(E):
    blocks = []
    for M in E:
        a,V = np.linalg.eigh(M)
        assert a.min() > -tol
        blocks.append(np.sqrt(np.maximum(0,a))[:,None]*V.conj().T)
    return np.vstack(blocks)


def run(U,v):
    n = len(v)
    assert np.linalg.norm(U.conj().T@U-np.eye(n)) < tol
    E = np.array([m.conj().T@m for m in np.split(U,4)])
    y = U@v
    q = 2*np.sum(abs(y.reshape(4,-1))**2,axis=1)
    B = np.einsum("ij,ikl->jkl",sgn,E)
    C = B@B - np.eye(n)/3
    D = once = 0.
    for mask in sgn.T:
        def bounce(x):
            return U.conj().T@(np.repeat(mask,len(y)//4)*(U@x))
        w = bounce(v)
        once += np.linalg.norm(w)**2
        D += np.linalg.norm(bounce(w)-v/3)**2
    assert abs(D-np.vdot(v,(C@C).sum(axis=0)@v)) < tol
    low = np.sort(q)[:2].sum()
    cap = np.linalg.eigvalsh(E).max()
    return low,D,once,cap,q,E


r0 = 1/np.sqrt(3.)
rows = []
def add(label,U,v,r=None):
    low,D,once,cap,q,E = run(U,v)
    k = 1.5 if cap <= .5+tol else 1.
    needed = k*max(0.,(1-low)**2-1/3)**2
    assert D+tol >= needed
    if r is not None:
        assert max(abs(1-low-r),abs(D-needed)) < tol
    gram = np.einsum("ijk,lkj->il",E,E).real/len(v)
    gerr = np.max(abs(gram-(np.ones((4,4))+2*np.eye(4))/24))
    rows.append(dict(kind=label,low=low,score=D,needed=needed,once=once,cap=cap,
                     gram_error=gerr,overlap=gram[0,1]/gram[0,0],**dict(zip(("q1","q2","q3","q4"),q))))
    return rows[-1]


for tag,capped in (("bounded",True),("general",False)):
    for r in np.linspace(r0,1,51):
        V = haar(2,2)
        add(tag,sorter(model(r,capped))@V,V.conj().T@np.ones(2)/np.sqrt(2.),r)
ideal = np.array([block_diag(a,a,a) for a in model(r0,True)])
labels = list(combinations(range(4),2))
fake = np.array([np.diag([.5*(i in S) for S in labels]) for i in range(4)])
for tag,E in (("ideal",ideal),("routing",fake)):
    V = haar(6,6)
    U = sorter(E)@V
    for i,v in enumerate(V.conj()):
        a = add(tag,U,v)
        assert a["gram_error"] < tol and abs(a["once"]-1)<tol
        if tag=="routing":
            assert a["low"] < tol and abs(a["score"]-2/3)<tol
            assert all(abs(a["q"+str(j+1)]-1)<tol for j in labels[i])
        else:
            assert a["score"] < tol and a["low"] > .42
both = sorter(np.array([block_diag(x,y) for x,y in zip(ideal,fake)]))
a,b = (add("calibration" if i==0 else "signal",both,np.eye(12)[i]) for i in (0,6))
assert a["score"]<tol and b["low"]<tol
for j in range(100):
    n = int(rng.integers(2,10))
    add("arbitrary",haar(4*n,n),haar(n,1)[:,0])
save("returnmodes-data",rows)
print(len(rows), max(r["gram_error"] for r in rows if r["kind"] in ("ideal","routing")),
      max(abs(r["score"]-r["needed"]) for r in rows[:102]))
