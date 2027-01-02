"""Adaptive geometric reweighting. No record is sampled to generate a trajectory."""
from itertools import combinations
import numpy as np
from common import save

rng = np.random.default_rng(5809)
tol = 1.e-9
ns = 8192
signs = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
x,y,z = signs.T/np.sqrt(3.)
tetra = np.column_stack((1+z,x-1j*y))/(2*np.sqrt(1+z[:,None]))


def random_plane(m,r):
    return np.linalg.qr(rng.normal(size=(m,r))+1j*rng.normal(size=(m,r)))[0]


def power(V):
    return np.sum(abs(V)**2,axis=-1)


def step(V,i,gain):
    Y = V.copy()
    Y[:,i] *= np.asarray(gain).reshape(-1,1)
    return np.linalg.qr(Y)[0]


def minors(V):
    m,r = V.shape[-2:]
    return np.stack([abs(np.linalg.det(V[...,S,:]))**2
                     for S in combinations(range(m),r)],axis=-1)


def tree(A,name,mode):
    m,r = A.shape
    V = A[None]
    q0 = power(A)
    p0 = minors(A)
    p = p0[None]
    w = np.ones(1)
    subsets = np.array(list(combinations(range(m),r)))
    budget = worst = 0.
    for t in range(min(2*m,10)):
        i = t%m
        a = power(V)[...,i]
        prob = (1+3*a)/5 if mode=="fair" else np.full(len(a),.5)
        U,W = step(V,i,2.),step(V,i,.5)
        drift = prob*power(U)[:,i]+(1-prob)*power(W)[:,i]-a
        budget += w@abs(drift)
        V = np.vstack((U,W))
        w = np.r_[w*prob,w*(1-prob)]
        contains = np.any(subsets==i,axis=1)
        p = np.vstack([p*np.where(contains,f,1.) for f in (4.,.25)])
        p /= p.sum(axis=1,keepdims=True)
        worst = max(worst,np.max(abs(minors(V)-p)))
    tv = .5*np.sum(abs(w@p-p0))
    assert tv<=budget+tol and worst<tol and abs(w.sum()-1)<tol
    if mode=="fair":
        assert budget < tol
    return dict(plane=name,rule=mode,leaves=len(w),qerror=max(abs(w@power(V)-q0)),
                steps=round(np.log2(len(w))),tv=tv,budget=budget,minor_error=worst)


def simulate(A,name,mode):
    m,r = A.shape
    V = np.broadcast_to(A,(ns,m,r)).copy()
    target = minors(A)
    initial = power(A)
    overlaps = (np.sqrt(initial*(1-initial))).sum()/2
    idx = np.array(list(combinations(range(m),r)))
    for n in range(17):
        q = np.clip(power(V),0,1)
        low = np.sort(q,axis=1)[:,:m-r].sum(axis=1)
        p = minors(V)
        estimate = p.mean(axis=0)
        nearest = q[:,idx].sum(axis=-1).argmax(axis=1)
        empirical = np.bincount(nearest,minlength=len(target))/ns
        assert np.max(abs(p.sum(axis=1)-1))<tol
        rows.append(dict(plane=name,rule=mode,round=n,spill=low.mean(),
                         fraction_above=np.mean(low>.05),certificate=overlaps*.8**n if mode=="fair" else "",
                         minor_drift=np.max(abs(estimate-target)),
                         rounded_tv=.5*np.sum(abs(empirical-target))))
        if n==16:
            for subset,a,b,c in zip(idx,target,estimate,empirical):
                terminal.append(dict(plane=name,rule=mode,subset="".join(map(str,subset+1)),
                                     start=a,mean_minor=b,rounded=c))
            break
        for i in range(m):
            if mode=="skip" and i!=0:
                continue
            a = power(V)[:,i]
            prob = (1+3*a)/5 if mode!="coin" else .5
            gain = np.where(rng.random(ns)<prob,2.,.5)
            V = step(V,i,gain)


rows,exact,terminal = [],[],[]
for name,A in (("tetra",tetra),("tilted",random_plane(4,2)),("rank3",random_plane(6,3))):
    assert np.max(abs(step(A[None],0,1.)[0]@step(A[None],0,1.)[0].conj().T-A@A.conj().T))<tol
    for mode in ("fair","coin"):
        exact.append(tree(A,name,mode))
    simulate(A,name,"fair")
    if name=="tetra":
        simulate(A,name,"skip")
    if name=="tilted":
        simulate(A,name,"coin")

g = np.array([2.,2.,.5,.5])[:,None]
V = np.linalg.qr(np.stack((g*tetra,tetra/g)))[0]
assert np.max(abs(power(V).mean(axis=0)-.5))<tol
contrast = minors(V).mean(axis=0)[[0,-1]].sum()
assert abs(contrast-257/321)<tol
print("Simultaneous gain control",contrast,"Monte Carlo largest",
      max(x["minor_drift"] for x in rows if x["rule"]=="fair"))
save("fairplane-data",rows)
save("fairplane-tree",exact)
save("fairplane-records",terminal)
