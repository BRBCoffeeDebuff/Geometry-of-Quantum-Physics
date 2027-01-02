"""Sequential gain reports on an actual orthonormal frame."""
import numpy as np
from common import save

rng = np.random.default_rng(5811)
tol = 1.e-9
g = np.array([.25,1.,4.])
rules = ("probe","coin","biased","blend")


def kernel(q,kind):
    a = np.array([.8-.6*q,0.,.2+.6*q])
    if kind=="coin":
        return np.array([.5,0.,.5])
    if kind=="biased":
        return np.array([.45-.4*q,0.,.55+.4*q])
    if kind=="blend":
        w = 3*q*(1-q)
        return (1-w)*a + w*np.array([0.,1.,0.])
    return a


def response(V,i,j,kind):
    p = np.linalg.norm(V[i])**2
    joint = []
    after = []
    for rate,prob in zip(g,kernel(p,kind)):
        Y = V.copy()
        Y[i] *= np.sqrt(rate)
        W = np.linalg.qr(Y)[0]
        u,v = (np.linalg.norm(W[r])**2 for r in (i,j))
        after.append((u,v))
        joint.append(prob*kernel(v,kind))
    return np.array(joint),np.array(after)


def evaluate(V,label,num):
    P = V@V.conj().T
    p,q = np.diag(P).real[:2]
    h = abs(P[0,1])**2/(p*(1-p))
    post = g*p/(1-p+g*p)
    for name in rules:
        M,U = response(V,0,1,name)
        N,_ = response(V,1,0,name)
        pi = kernel(p,name)
        shift = M.sum(axis=0)-kernel(q,name)
        bias = pi@U[:,0]-p
        err = np.max(abs(M-N.T))
        assert max(abs(post-U[:,0]))<tol
        assert max(abs(q-h*(post-p)-U[:,1]))<tol
        assert M.min()>=-tol and abs(M.sum()-1)<tol
        if name in ("probe","coin"):
            assert max(np.max(abs(shift)),err)<tol
        if name in ("probe","blend"):
            assert abs(bias)<tol
        if name=="biased":
            assert abs(shift[2]+.4*h*bias)<tol
        if name=="blend":
            assert abs(shift[1]+3*h*h*(pi@(post-p)**2))<tol
        rows.append(dict(case=label,idx=num,rule=name,p=p,q=q,h=h,drift=bias,
                         low=shift[0],neutral=shift[1],high=shift[2],order_error=err))


def plane(p,q,h):
    z = np.sqrt(h*p*(1-p))
    C = np.array([[p,z],[z,q]])
    def root(H):
        a,W = np.linalg.eigh(H)
        assert a.min()>-tol
        return (W*np.sqrt(np.maximum(a,0)))@W.T
    return np.vstack((root(C),root(np.eye(2)-C)))


rows = []
for i,h in enumerate(np.linspace(0,1,41)):
    evaluate(plane(.5,.5,h),"balanced",i)
    evaluate(plane(.2,.8,h),"tilted",i)
for j in range(100):
    V = np.linalg.qr(rng.normal(size=(4,2))+1j*rng.normal(size=(4,2)))[0]
    evaluate(V,"random",j)
for j,p in enumerate([1.e-6,1.e-4,.9999,.999999]):
    evaluate(plane(p,1-p,.8),"edge",j)
save("quietneighbor-data",rows)
for name in rules:
    T = [r for r in rows if r["rule"]==name]
    print(name,max(abs(r["drift"]) for r in T),
          max(max(abs(r[k]) for k in ("low","neutral","high")) for r in T),
          max(r["order_error"] for r in T))
print(len(rows))
