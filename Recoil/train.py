"""28E. Check the full three-launch state, marginals and witness with unresolved labels."""
from itertools import product
from math import pi, sqrt, log, ceil
from functools import lru_cache
import numpy as np
from check import save, ROOT
from bright import prepare
from when import launch, scalar, direction, separable, lift

BITS = tuple(product(range(2),repeat=3))
PAIRS = ((0,1),(0,2),(1,2))


def temporal(m,k,areas,mode="resonant",recorded=False):
    amp = []
    for s in BITS:
        p = 1.+0j
        for t,y in enumerate(s):
            p *= scalar(m,k+sum(s[:t]),areas[t],mode)[y]
        amp.append(p)
    amp = np.array(amp)
    weight = np.array(list(map(sum,BITS)))
    tau = np.outer(amp,amp.conj()) * np.equal.outer(weight,weight)
    if recorded:
        tau = np.diag(tau.diagonal())
    return tau,amp


def marginal(r,d,keep):
    discard = next(i for i in range(3) if i not in keep)
    return np.trace(r.reshape([d]*6),axis1=discard,axis2=discard+3).reshape(d*d,d*d)


def pt(r,d,site=0):
    return np.swapaxes(r.reshape([d]*6),site,site+3).reshape(r.shape)


@lru_cache(None)
def space(m):
    d = m+1
    u = np.zeros((d**3,3),complex)
    u[0,0] = 1.
    for x in range(1,d):
        u[x*d*d+x*d,1] = u[x*d*d+x,2] = 1/sqrt(m)
    return u


def compress(tau,m):
    # A principal compression in the partially transposed state of the launches.
    ids = [0,6,5]
    b = pt(tau,2)[np.ix_(ids,ids)]
    scale = np.array([1.,1/sqrt(m),1/sqrt(m)])
    return b*np.outer(scale,scale)


def check_pairs(tau):
    out = []
    for keep in PAIRS:
        r = marginal(tau,2,keep)
        out.append(r[0,0].real*r[3,3].real-abs(r[1,2])**2)
    return out


def inspect(m,k,areas,mode="resonant",recorded=False):
    tau, amp = temporal(m,k,areas,mode,recorded)
    h = compress(tau,m)
    ev, vectors = np.linalg.eigh(h)
    margins = check_pairs(tau)
    # Optimize the eigenvector only on theoretical design candidates.
    gram = vectors[:,0]
    sv = np.array([abs(gram[0]),np.linalg.norm(gram[1:])/sqrt(m)])
    radius = max(sv**2)
    w = ev[0]/radius
    if not recorded:
        determinant = -abs(amp[4])**2*abs(amp[2]*amp[5]-amp[1]*amp[6])**2/m**2
        assert abs(np.linalg.det(h)-determinant)<1.e-10
    return dict(A=areas[0],B=areas[1],C=areas[2],margin12=margins[0],margin13=margins[1],
                margin23=margins[2],min_margin=min(margins),PT_sub=ev[0],
                determinant=np.linalg.det(h).real,normalized=w,eligible=int(
                min(margins)>1.e-8 and w < -1.e-8)),tau,gram,radius


def scan():
    out,chosen = [], {}
    for name, grid in (("same", ((j*pi/64,)*3 for j in range(1,129))),
                       ("variable",product(np.arange(1,17)*pi/8,repeat=3))):
        tests = [dict(family=name,**inspect(2,0,p)[0]) for p in grid]
        out.extend(tests)
        active = [r for r in tests if r["eligible"]]
        print(name,"eligible",len(active))
        if active:
            winner = min(active,key=lambda r:r["normalized"])
            print(winner)
            chosen[name] = tuple(winner[x] for x in ("A","B","C"))
    save("train-scan",out)
    return chosen

def full(m,k,areas,rho,mode,recorded):
    register = tuple(product(range(m+1),repeat=3))
    histories = []
    for path in register:
        op = np.eye(len(rho))
        flag = tuple(int(x!=0) for x in path)
        for t,x in enumerate(path):
            op = launch(m,k+sum(flag[:t]),areas[t],mode,1.)[x] @ op
        histories.append((flag,op))
    r = np.zeros((len(register),)*2,complex)
    for i,(s,a) in enumerate(histories):
        for j,(t,b) in enumerate(histories):
            if sum(s)==sum(t) and (not recorded or s==t):
                r[i,j] = np.trace(a @ rho @ b.conj().T)
    return r


def lift_three(tau,m,mats):
    positions = [[] for _ in BITS]
    for j,row in enumerate(product(range(m+1),repeat=3)):
        positions[BITS.index(tuple(int(x!=0) for x in row))].append(j)
    result = np.zeros(((m+1)**3,)*2,complex)
    for i,a in enumerate(positions):
        for j,b in enumerate(positions):
            if sum(BITS[i])==sum(BITS[j]):
                result[np.ix_(a,b)] = tau[i,j]*mats[sum(BITS[i])]
    return result


def test(label,areas,m=2,k=0,prep="balanced",mode="resonant",recorded=False):
    row,tau,v,radius = inspect(m,k,areas,mode,recorded)
    d = m+1
    rho = prepare(k,m,prep)
    mats = [direction(m,k,rho,n) for n in range(4)]
    r = full(m,k,areas,rho,mode,recorded)
    predicted = lift_three(tau,m,mats)
    u = space(m)
    compressed = u.conj().T @ pt(r,d) @ u
    err = max(np.max(abs(r-predicted)),np.max(abs(compressed-compress(tau,m))),
              abs(np.trace(r)-1.),abs(np.trace(tau)-1.))
    assert err<1.e-8 and np.linalg.eigvalsh(r)[0]>-1.e-8
    pte = [np.linalg.eigvalsh(pt(r,d,i))[0] for i in range(3)]
    vec = u @ v
    witness = pt(np.outer(vec,vec.conj()),d)/radius
    assert abs(np.max(abs(np.linalg.eigvalsh(witness)))-1)<1.e-8
    assert abs(np.trace(r @ witness)-row["normalized"])<1.e-8
    differences = []
    for p in PAIRS:
        t = marginal(tau,2,p)
        if t[0,0].real*t[3,3].real>=abs(t[2,1])**2-1.e-10:
            differences.append(np.max(abs(lift(m,separable(t),mats)-marginal(r,d,p))))
    if differences:
        assert max(differences)<1.e-8
    if row["eligible"]:
        assert len(differences)==3 and pte[0]<-1.e-8
    if recorded:
        assert min(pte)>-1.e-8 and np.max(abs(tau-np.diag(tau.diagonal())))<1.e-8
    if label=="primary":
        save("train-state",[dict(row="".join(map(str,BITS[i])),column="".join(map(str,BITS[j])),
              real=tau[i,j].real,imag=tau[i,j].imag) for i,j in product(range(8),repeat=2)])
        save("train-analyzer",[dict(index=i+1,real=a.real,imag=a.imag,
                                     radius=radius) for i,a in enumerate(v)])
    return dict(label=label,m=m,K=k,seed_state=prep,mode=mode,recorded=int(recorded),
                **row,PT1=pte[0],PT2=pte[1],PT3=pte[2],matrix_error=err,
                constructed_pairs=len(differences),max_pair_error=max(differences,default=np.nan))


def run():
    chosen = scan()
    p = chosen["variable"]
    rows = [test("primary",p),test("identical",chosen["same"]),
            test("logged",p,recorded=True),test("last_off",(p[0],p[1],0.)),
            test("off",(0.,0.,0.)),test("three",p,3,1,"phase"),
            test("other",(.37,2.,3.4),2,2,"mixed"),test("chirp",(3,8,5),mode="chirp"),
            test("slow",(8,8,8),m=3,mode="chirp")]
    _, base, v, radius = inspect(2,0,p)
    witness_rows = []
    for r in rows:
        if r["m"]!=2:
            continue
        a = tuple(r[k] for k in ("A","B","C"))
        tau,_ = temporal(2,r["K"],a,r["mode"],bool(r["recorded"]))
        value = -np.vdot(v, compress(tau,2) @ v).real/radius
        witness_rows.append(dict(case=r["label"],ideal=value,response=.92*.96*value))
    assert abs(witness_rows[0]["ideal"]+rows[0]["normalized"])<1.e-12
    assert witness_rows[2]["ideal"]<0
    save("train-fixed",witness_rows)
    save("train-data",rows)
    effect = -.92*.96*rows[0]["normalized"]
    n = ceil(2*((sqrt(log(100))+sqrt(log(20)))/(effect-.020))**2)
    print("predicted",effect,"n",n,"cutoff",.010+sqrt(2*log(100)/n))
    print("max errors",max(r["matrix_error"] for r in rows),
          np.nanmax([r["max_pair_error"] for r in rows]))


if __name__=="__main__":
    run()
