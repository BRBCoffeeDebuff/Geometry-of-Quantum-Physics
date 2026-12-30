"""Random active triples. Direct output counting independent of the polynomial proof."""
from itertools import combinations,product
from math import comb,sqrt
from functools import lru_cache
import numpy as np
from scipy.stats import binom
from common import save


def check(x,y):
    assert np.max(abs(np.asarray(x)-y))<1e-9,(x,y)


@lru_cache(None)
def counts(n):
    # Apply the normalized creation operator n times to vacuum.
    state={(0,0,0):1.}
    for j in range(1,n+1):
        z={}
        for key,x in state.items():
            for i in range(3):
                v=list(key)
                v[i]+=1
                v=tuple(v)
                z[v]=z.get(v,0.)+x*sqrt(v[i]/(3*j))
        state=z
    prob=np.array([x*x for x in state.values()])
    check(prob.sum(),1.)
    return np.array(list(state)),prob


def polynomial(n):
    # Sum centered indicator products over subsets of the trial slots.
    k,w=counts(n)
    M=np.zeros((n+1,n+1))
    for i in range(n+1):
        a=np.array([1.])
        for j in range(n):
            a=np.convolve(a,[1.,sqrt(2) if j<i else -1/sqrt(2)])
        M[i]=a/np.sqrt([float(comb(n,r)) for r in range(n+1)])
    check((M[k[:,0]].T*w)@M[k[:,1]],np.diag((-.5)**np.arange(n+1)))
    check((M[k[:,0]].T*w)@M[k[:,0]],np.eye(n+1))


def independent(k,w,sites,e):
    # Local effects e[i,k] need not be monotone or identical.
    p=np.stack([e[i,k[:,j]] for j,i in enumerate(sites)])
    a=np.prod(1-p,axis=0)@w
    b=np.prod(p,axis=0)@w
    single=sum((p[i]*(1-p[(i+1)%3])*(1-p[(i+2)%3]))@w for i in range(3))
    return np.array([a,single,1-a-b-single,b])


def entangled(k,w,sites,gates):
    # Reduced state of selected local qubits. The shared memory is independent
    # of the optical occupations, the site bases can depend arbitrarily on them.
    U,rho=gates
    R=rho[sites]
    result=np.zeros(4)
    for key,weight in zip(k,w):
        V=np.ones((1,1))
        for i,t in zip(sites,key):
            V=np.kron(V,U[i,t])
        prob=np.diag(V@R@V.conj().T).real
        for t,p in enumerate(prob):
            result[t.bit_count()]+=weight*p
    return result


def gates(rng,m,n):
    U=rng.normal(size=(m,n+1,2,2))+1j*rng.normal(size=(m,n+1,2,2))
    U=np.linalg.qr(U)[0]
    x=rng.normal(size=2**m)+1j*rng.normal(size=2**m)
    x=(x/np.linalg.norm(x)).reshape((2,)*m)
    reduced={}
    for sites in combinations(range(m),3):
        y=np.moveaxis(x,sites,(0,1,2)).reshape(8,-1)
        reduced[sites]=y@y.conj().T
    return U,reduced


def row(m,n,model,prob,valid=True):
    check(prob.sum(),1.)
    assert min(prob)>-1e-10
    lam=min(.75,(m-3)/(m-1))
    x=np.arange(4)-1
    score=prob@(x*x-lam*x/3)
    floor=2*lam/27 if n!=1 else 0.
    if valid:
        assert score>=floor-1e-9,(model,m,n,score)
    return dict(sites=m,n=n,rule=model,none=prob[0],single=prob[1],double=prob[2],
                triple=prob[3],score=score,floor=floor,within_model=int(valid))


def main():
    rng=np.random.default_rng(55001)
    data=[]
    for n in range(16):
        polynomial(n)
    for m in (4,6,9):
        G=gates(rng,m,10)
        triples=list(combinations(range(m),3))
        for n in (0,1,2,3,4,5,7,10,19,36,60):
            k,w=counts(n)
            x=np.arange(n+1)
            masks=[("ideal",x>0),("loss",1-(1-.82)**x),
                   ("near",1-(1-1e-5)*(1-.997)**x),("parity",x%2),
                   ("majority",(2*x>n)),("one_enabled",np.outer(np.arange(m)==0,x>0)),
                   ("random",rng.integers(2,size=(m,n+1)))]
            for name,e in masks:
                e=np.broadcast_to(e,(m,n+1)).astype(float)
                prob=np.mean([independent(k,w,T,e) for T in triples],axis=0)
                if name=="ideal":
                    check(prob[1],3.**(1-n) if n>0 else 0.)
                data.append(row(m,n,name,prob))
            if n<=10:
                prob=np.mean([entangled(k,w,T,G) for T in triples],axis=0)
                data.append(row(m,n,"shared_qubits",prob))
            # First active station always answers when occupied. The label
            # leak (or a fixed triple) makes the cut-off-independent gap fail.
            h=independent(k,w,(0,1,2),np.outer(np.arange(m)==0,x>0).astype(float))
            check(h[0],(2/3)**n)
            data.append(row(m,n,"fixed_triple",h,False))
        # Fixed local field at every selected site, arbitrary common instructions.
        for t in range(m+1):
            h=np.array([comb(t,r)*comb(m-t,3-r)/comb(m,3) for r in range(4)])
            z=row(m,-1,"field_"+str(t),h)
            assert z["score"]>=2*min(.75,(m-3)/(m-1))/3-1e-9
            data.append(z)
    for n in range(2,2001):
        x=np.arange(n+1)
        d=binom.pmf(x,n,1/3)@np.abs(x-n/3)/sqrt(2*n/9)
        check(d,2*sqrt(2*n/9)*binom.pmf(n//3,n-1,1/3))
        assert d<=8/9+1e-9
    for n in range(1,18,2):
        check(binom.sf(n//2,n,.5),.5)
    save("blindtriple-data",data)
    print(len(data),[z for z in data if z["sites"]==9 and z["n"]==1 and z["rule"]=="near"])


if __name__=="__main__":
    main()
