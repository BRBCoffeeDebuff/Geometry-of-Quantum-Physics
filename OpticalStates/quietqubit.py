"""Construct the full two-mode encoder and separately test the marginal criterion."""
from itertools import product
import numpy as np
from scipy.optimize import linprog
from common import save


def toy():
    # Site order record s, battery b, optical label n_1,n_2.
    basis=list(product(range(2),range(3),range(3),range(3)))
    n=len(basis)
    I=np.eye(n)
    U=I.copy()
    # Within fixed total energy, map two inputs to two targets.
    for u,v in [((0,1,0,0),(0,1,0,0)),((1,1,0,0),(0,0,1,0)),
                ((0,2,0,0),(0,0,2,0)),((1,2,0,0),(0,1,0,1))]:
        a,b=basis.index(u),basis.index(v)
        if a!=b:
            U[:,[a,b]]=U[:,[b,a]]
    energies=np.diag([b+r+s for _,b,r,s in basis])
    assert np.max(abs(U@energies-energies@U))==0
    assert np.max(abs(U.T@U-I))==0
    isom=[]
    for k in (1,2):
        inp=np.eye(n)[:,[basis.index((i,k,0,0)) for i in range(2)]]
        out=(U@inp).reshape(2,3,9,2)
        assert np.max(abs(out[1]))==0
        isom.append(out[0])
    return np.array(isom)


def observe(V,sigma,theta):
    # sigma on store levels one and two. First propagate half a Bell state.
    state=np.einsum("abcx,ad,defy->bxc eyf",V,sigma,V.conj(),optimize=True)/2
    light=np.einsum("bxcbyf->xcyf",state)
    comp=np.einsum("bxcdyc->bxdy",state)
    battery=np.trace(comp,axis1=1,axis2=3)
    mark=np.max(abs(comp-np.einsum("bd,xy->bxdy",battery,np.eye(2)/2)))
    # Decoder classes use only the optical indices, never a battery reading.
    rec=np.zeros((2,2,2,2),complex)
    for label in [(6,3),(0,1)]:
        D=np.eye(9)[list(label)].astype(complex)
        # The higher-energy component picks up a compensating phase.
        D[int(label==(0,1))]*=np.exp(-1j*theta)
        rec+=np.einsum("ic,xcyf,jf->xiyj",D,light,D.conj())
    F=np.einsum("xxyy->",rec).real/2
    total=np.diag(np.trace(light,axis1=0,axis2=2)).real
    q=np.bincount([r+s for r,s in product(range(3),repeat=2)],weights=total)
    assert np.sum(q[3:])<1e-12 and abs(q.sum()-1)<1e-10
    assert abs(np.trace(rec.reshape(4,4))-1)<1e-10
    return F,q[:3],mark,battery.real


def coupling(p,q):
    c=np.r_[0.,np.cumsum(p)]
    d=np.r_[0.,np.cumsum(q)]
    return np.maximum(0,np.minimum(c[1:,None],d[None,1:])-np.maximum(c[:-1,None],d[None,:-1]))


def feasible(p,q):
    m=len(p)
    pairs=[(a,b) for a,b in product(range(m),repeat=2) if a>b]
    A=np.array([np.eye(2*m)[a]+np.eye(2*m)[m+b] for a,b in pairs]).T
    sol=linprog(np.zeros(len(pairs)),A_eq=A,b_eq=np.r_[p,q],bounds=(0,None),method="highs")
    assert sol.status in (0,2)
    return sol.success


def encode(T,d):
    # For every positive number use the d optical basis states "all in mode i".
    L=len(T)-1
    R=np.zeros((L+1,1+d*L,d),complex)
    for a,b in zip(*np.where(T>1e-12)):
        assert a>b
        start=1+d*(a-b-1)
        R[b,start:start+d]+=np.sqrt(T[a,b])*np.exp(1j*.17*a)*np.eye(d)
    G=np.einsum("bri,crj->bcij",R.conj(),R)
    rho=np.trace(G,axis1=2,axis2=3)/d
    assert np.max(abs(G-np.einsum("bc,ij->bcij",rho,np.eye(d))))<1e-10
    assert np.max(abs(np.diag(rho)-T.sum(axis=0)))<1e-10
    assert np.max(abs(np.einsum("bbij->ij",G)-np.eye(d)))<1e-10


def main():
    V=toy()
    rows=[]
    for visibility in (0.,.4,1.):
        for theta in np.linspace(0,2*np.pi,65):
            sigma=np.array([[1,visibility],[visibility,1]])/2
            f,q,res,B=observe(V,sigma,theta)
            assert abs(f-(1+visibility*np.cos(theta))/2)<1e-10
            assert np.max(abs(q-[.25,.5,.25]))<1e-10
            if visibility==1:
                assert res<1e-10 and np.max(abs(B-np.diag([.5,.5,0.])))<1e-10
            rows.append(dict(visibility=visibility,phase=theta,Bell=f,zero=q[0],one=q[1],two=q[2],
                             mean=q@[0,1,2],store_reference_error=res))
    save("quietqubit-data",rows)
    # A mixed-state source cannot be certified by the battery marginal alone.
    assert abs(np.mean([z["Bell"] for z in rows[-65:-1]])-.5)<1e-10
    rng=np.random.default_rng(54008)
    tests=[]
    for L,d in ((2,2),(3,2),(5,3),(8,4)):
        m=L+1
        for case in range(90):
            r=np.tril(rng.integers(0,10,size=(m,m)),k=-1).astype(float)
            if case%3==1:
                r=r.T
            if case%3==2:
                r=rng.integers(0,10,size=(m,m)).astype(float)
                r[0]=0
                r[:,-1]=0
            if r.sum()==0:
                r[L,0]=1
            r/=r.sum()
            p=r.sum(axis=1)
            q=r.sum(axis=0)
            slack=np.r_[0.,np.cumsum(q)[:-1]]-np.cumsum(p)
            ok=feasible(p,q)
            assert ok==(slack.min()>=-1e-8)
            if ok:
                T=coupling(p,q)
                assert np.max(abs(T.sum(axis=1)-p))<1e-10
                encode(T,d)
            tests.append(dict(L=L,d=d,case=case,feasible=int(ok),min_slack=slack.min(),
                              mean_drop=(p-q)@np.arange(m)))
    save("quietqubit-order",tests)
    print("cases",len(tests),"feasible",sum(r["feasible"] for r in tests),
          "ideal",rows[-1])


if __name__=="__main__":
    main()
