"""Two independent sign questions across the cut of 54B."""
import numpy as np
from scipy.linalg import block_diag
from common import save
from tworeadings import extra,delta,phi

I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
signs=np.array([[1,1],[-1,-1],[1,-1],[-1,1]])
B2=1/np.sqrt(2)
B3=(1+np.sqrt(5))/4
F=np.cos(np.pi/12)


def optimal(op):
    """Optimize the four density matrices exactly at fixed reader observables."""
    states=[]
    for a,b in signs:
        _,vec=np.linalg.eigh(a*op[0]+b*op[1])
        v=vec[:,-1]
        states.append(np.outer(v,v.conj()))
    return states


def values(op,rho):
    table=np.array([[np.trace(x@o).real for o in op] for x in rho])
    diff=(rho[0]+rho[1]-rho[2]-rho[3])/2
    D=np.abs(np.linalg.eigvalsh(diff)).sum()/2
    score=np.mean(signs*table)
    assert score<=B2+(1-B2)*D+1e-10
    return score,D


def random_observable(d,rng,sharp):
    Q=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
    l=rng.choice([-1.,1.],d) if sharp else rng.uniform(-1,1,d)
    return (Q*l)@Q.conj().T


def U(j):
    x=j*delta/2
    return np.cos(x)*I+np.sin(x)*X@Z


def simulate(u,a,b,v):
    # A real two-component amplitude encodes the two-dimensional Bloch circle.
    psi=U(a)@U(u)@np.array([1.,0.])
    marked=np.zeros(4)
    k=2*int(a!=0)
    marked[k:k+2]=psi
    ctrl=block_diag(I,X if b else I)
    Y=(U(v-phi/delta)@U(b)).T@Z@(U(v-phi/delta)@U(b))
    return marked@ctrl.T@block_diag(Y,Y)@ctrl@marked


def main():
    seed=np.random.default_rng(54004)
    records=[]
    A,B=Z,X
    rho=optimal([A,B])
    assert np.allclose(values([A,B],rho),[B2,0],atol=1e-12,rtol=0)
    c,s=1/np.sqrt(5),2/np.sqrt(5)
    op=[block_diag(c*Z+s*X,1.),block_diag(c*Z-s*X,1.)]
    assert abs(values(op,optimal(op))[0]-B3)<1e-12
    for d in (2,3,4,6):
        for sharp in (True,False):
            results=[]
            for j in range(240):
                op=[random_observable(d,seed,sharp) for _ in range(2)]
                results.append(values(op,optimal(op)))
            best=max(v[0] for v in results)
            assert best<={2:B2,3:B3}.get(d,1)+1e-10
            records.append(dict(d=d,projective=int(sharp),cases=len(results),largest=best,
                                worst_excess=max(y-B2-(1-B2)*D for y,D in results)))
    save("paritymark-random",records)
    t=np.linspace(0,np.pi/2,2001)
    two=(np.cos(t)+np.sin(t))/2
    three=(1+np.cos(t)+2*np.sin(t))/4
    assert abs(two.max()-B2)<1e-6 and abs(three.max()-B3)<1e-6
    rows=[]
    ops=[block_diag(Q,np.diag(signs[:,i])) for i,Q in enumerate([Z,X])]
    for leak in np.linspace(0,1,201):
        states=[block_diag((1-leak)*q,leak*np.diag(np.eye(4)[i])) for i,q in enumerate(rho)]
        score,D=values(ops,states)
        assert abs(score-(B2+(1-B2)*leak))+abs(D-leak)<1e-10
        rows.append(dict(distance=D,bias=score,success=(1+score)/2,parity_success=(1+D)/2))
    save("paritymark-data",rows)
    selected=[]
    A=np.array([[0,0],[6,0],[11,1],[5,1]])
    B=np.array([[0,0],[1,11]])
    for i,(u,a) in enumerate(A):
        for j,(b,v) in enumerate(B):
            y=simulate(u,a,b,v)
            assert abs(y-signs[i,j]*F)<1e-12
            selected.append(dict(initial=u,first=a,second=b,final=v,question=j,
                                 desired=signs[i,j],wave=np.cos(delta*(u+a+b+v)-phi),marked=y))
    save("paritymark-eight",selected)
    err=0.
    for u,a,b,v in np.ndindex(12,12,12,12):
        y=simulate(u,a,b,v)
        d=(u,a,b,0,0,0,0,0,0,v)
        err=max(err,abs(y-extra(d)))
    assert err<1e-10
    h=np.sqrt(2*np.log(100)/4096)+.005
    budget=[]
    for eta in (1.,.98,.95,.90):
        floor=eta*F-2*h
        budget.append(dict(transmission=eta,bias=eta*F,protected_lower=floor,
                           excludes_three=int(floor>B3),distance_floor=max(0,(floor-B2)/(1-B2))))
    save("paritymark-power",budget)
    print("full-grid error, bias, qutrit, ideal leakage, radius",err,F,B3,(F-B2)/(1-B2),h)
    print("wave score",np.mean([p["desired"]*p["wave"] for p in selected]))


if __name__=="__main__":
    main()
