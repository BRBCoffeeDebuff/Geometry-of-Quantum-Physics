"""Check the small leakage exponent when one probe serves unequal inputs."""
import numpy as np
from common import save


def rows(t,C=.5):
    s = np.sqrt(C)
    a,b = s*np.exp(t),s*np.exp(-t)
    h = np.sqrt(1-b*b)
    g = C*(-np.expm1(-2*t))/h
    return np.array([[a,b,b],[np.sqrt(1-a*a),0.,0.],[0.,h,g],[0.,0.,np.sqrt(1-b*b-g*g)]])


def probe(p,L):
    m = len(p)
    V = L*np.sqrt(p)
    w = (V*V).sum(axis=1)
    x = V*V/w[:,None]
    unused = np.zeros(len(L))
    pair = np.zeros(len(L))
    for j in range(m):
        u = np.delete(np.sqrt(p),j)
        u = u/np.linalg.norm(u)
        u[0] += 1.
        M = np.eye(m-1)-2*np.outer(u,u)/(u@u)
        out = np.delete(V,j,axis=1)@M
        unused += x[:,j]*(out[:,1:]**2).sum(axis=1)
        for i in range(m):
            for k in range(i):
                if j in (i,k):
                    continue
                pair += x[:,j]*p[i]*p[k]*(L[:,i]-L[:,k])**2/(1-p[j])
    C = (L.T@L)[0,1]
    err = max(abs(unused-pair).max(),abs(L.T@L-(np.eye(m)*(1-C)+C)).max(),
              abs(w@x-p).max(),abs(w.sum()-1))
    assert err<1.e-9
    Q = w@np.sum((x-p)**2,axis=1)
    return (1-p@p)*(1-C)-Q,unused.sum(),err


data = []
for p in (np.ones(3)/3, np.array([.2,.75,.05]),np.array([.2,.7999,.0001]),
          np.array([.7,.2,.1])):
    for c in (.25,.5,.78):
        for t in np.geomspace(.1,1.e-7,49):
            L = rows(t,c)
            S,W,e = probe(p,L)
            _,W0,_ = probe(np.full(3,1/3),L)
            swapped = probe(p[::-1],L[:,::-1])
            assert max(abs(swapped[0]-S),abs(swapped[1]-W))<1.e-9
            coeff = 2*c*(2*p[0]*(1+p@p-2*p[0])-(1-p@p))
            assert S<=3*min(1.,np.sqrt(352*W0))+1.e-9
            data.append(dict(p0=p[0],p1=p[1],p2=p[2],C=c,t=t,price_saved=S,
                             pilot=W0,matched=W,ratio=S/W0,scaled=S/np.sqrt(W0),
                             slope=S/t,limit=coeff,pilot_scaled=W0/t**2,err=e))
            if t<=1.01e-7:
                assert abs(S/t-coeff)<2.e-6
# Higher-dimensional mixtures of a permutation orbit.
for m in (4,8):
    p = np.arange(1,m+1,dtype=float)
    p /= p.sum()
    for h in np.linspace(.03,.97,11):
        M = np.eye(m)+h
        L = M/np.linalg.norm(M[:,0])
        S,W,e = probe(p,L)
        _,W0,_ = probe(np.ones(m)/m,L)
        assert S<=m*np.sqrt(352*W0)
        data.append(dict(p0=p[0],p1=p[1],p2=p[2],C=(L.T@L)[0,1],t="",
                         price_saved=S,pilot=W0,matched=W,ratio=S/W0,scaled=S/np.sqrt(W0),
                         slope="",limit="",pilot_scaled="",err=e))
        data[-1]["m"] = m
for row in data:
    row.setdefault("m",3)
save("unequalport-data",data)
print(len(data),max(r["err"] for r in data))
for r in data:
    if r["C"]==.5 and r["p1"]==.75 and r["t"] in (.1,.01,1.e-7):
        print(r)
