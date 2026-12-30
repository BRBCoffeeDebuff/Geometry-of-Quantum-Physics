"""52Z. Phase-blind path identification in small and large sectors."""
from functools import cache
from itertools import product
from math import pi, sqrt
import numpy as np
from scipy.stats import binom
from common import save


@cache
def counts(row):
    if len(row)==1:
        return 1,int(row[0]==0)
    d=z=0
    for sub in product(*(range(b,a+1) for a,b in zip(row,row[1:]))):
        size,zero=counts(sub)
        d+=size
        if sum(row)==sum(sub):
            z+=zero
    return d,z


def roots():
    rows=[]
    for m in [3,4,5,7]:
        for item in product(range(3),repeat=m-1):
            if not any(item):
                continue
            top=np.r_[np.cumsum(item[::-1])[::-1],0]
            if sum(top)%m:
                continue
            row=tuple(int(u) for u in top-top.sum()//m)
            d,z=counts(row)
            assert (m+1)*z<=d
            rows.append(dict(m=m,highest=" ".join(map(str,row)),dim=d,zero=z,
                             fraction=z/d,bound=1/(m+1)))
    return rows


def experiment(m,rng):
    # Literal permutation mark without phase robustness, with vacuum basis vector first.
    code=np.vstack((np.full((1,m),1/sqrt(m)),np.eye(m)-np.ones((m,m))/m))
    assert np.linalg.norm(code.T@code-np.eye(m))<1e-9
    minus=code.copy()
    minus[1:]*=-1
    P=abs(code.T@minus)**2
    assert np.max(abs(np.diag(P)-(1-2/m)**2))<1e-9
    M=25000
    z=rng.normal(size=(M,m))+1j*rng.normal(size=(M,m))
    z/=np.linalg.norm(z,axis=1)[:,None]
    # Forward tensor reverse. Evaluate the absolute cost on actual output terms.
    h=np.zeros(M)
    for i in range(m):
        for j in range(m):
            if i!=j:
                h+=2*abs(z[:,i]*z[:,j].conj())**2
    assert np.max(abs(h-2*(1-(abs(z)**4).sum(axis=1))))<1e-9
    se=h.std(ddof=1)/sqrt(M)
    return dict(m=m,code_cost=1-1/m,half_turn_success=P[0,0],
                tensor_cost=2*(1-1/m),haar=2*(m-1)/(m+1),observed=h.mean(),
                se=se,z=(h.mean()-2*(m-1)/(m+1))/se)


def mixer(m,rng):
    z=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
    V=np.linalg.qr(z)[0]
    x=np.exp(2j*pi*np.outer(np.arange(m),np.arange(m))/m)/sqrt(m)
    rows=[]
    for label,W in [("random",V),("balanced",x),("identity",np.eye(m))]:
        # Independent sectors. Deliberately maintain coherent cross terms.
        U=np.kron(np.diag([1,0]),W)+np.kron(np.diag([0,1]),W.conj())
        for w in [0,.37,1]:
            a=np.kron(np.array([sqrt(w),1j*sqrt(1-w)]),np.eye(m)[0])
            y=U@a
            P=np.array([np.vdot(y,np.kron(np.eye(2),np.outer(col,col))@y).real for col in np.eye(m)])
            err=max(abs(P-abs(W[:,0])**2))
            assert err<1e-9 and abs(sum(P)-1)<1e-9
            phase=np.diag(np.r_[np.full(m,1j),np.full(m,-1j)])
            bright=np.linalg.norm((y-1j*phase@y)/2)**2
            assert abs(bright-w)<1e-9
            rows.append(dict(m=m,setting=label,forward=w,first=P[0],max_error=err,bright=bright))
    return rows


def main():
    rng=np.random.default_rng(5226)
    r=roots()
    save("pathmark-roots",r)
    tests=[experiment(m,rng) for m in [3,4,7,12]]
    save("pathmark-data",tests)
    results=[x for m in [3,4,7,12] for x in mixer(m,rng)]
    save("pathmark-mixers",results)
    alt=[]
    for m in [3,4,7,12]:
        for f in [-1.,-.05,-1.e-6,0,1.e-6,.03]:
            B=abs(1+f)+(m-1)*abs(f)
            alt.append(dict(m=m,shift=f,cost=B,whole_amount=int(f==0),path_success=1.,
                            bright=(1+np.cos(m*f*pi/2))/2))
    save("pathmark-shifts",alt)
    print(len(r),max(x["dim"] for x in r),max(abs(x["z"]) for x in tests),
          max(x["max_error"] for x in results),binom.sf(9,20,.01))


if __name__=="__main__":
    main()
