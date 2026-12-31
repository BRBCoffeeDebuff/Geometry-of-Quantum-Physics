"""Calibrated two-way response, positive-on-products example and energy restriction tests."""
import numpy as np
from scipy.linalg import expm
from contact import (write, basis, kron, TOL, SEED, haar, adj, parts, dj, projector,
                     transpose_on, coords)


def bench():
    X,Z=parts(2)
    B=basis(2)
    BB=np.stack([kron(a,b) for a in B for b in B])
    d,j=dj(B,Z)
    zero=np.diag([1.,0.])
    plus,minus=(np.eye(2)+X)/2,(np.eye(2)-X)/2
    rows=[]
    for g in [1.,.7,-1.,3.]:
        for t in [np.pi/4, np.pi/2, 10*np.pi]:
            O=expm(t*(kron(d,j)+g*kron(j,d)))
            def prob(r,e):
                return coords(BB,e)@O@coords(BB,r)
            first=prob(kron(plus,zero),kron(minus,np.eye(2)))
            second=prob(kron(zero,plus),kron(np.eye(2),minus))
            assert max(abs(first-np.sin(t)**2),abs(second-np.sin(g*t)**2))<TOL
            both=prob(kron(plus,plus),kron(plus,minus))
            assert abs(first-second+2*both)<TOL
            rows.append([g,t,first,second,first-second,both])
    write('response.csv','beta pulse first second contrast impossible_if_negative',rows)


def counterexamples():
    rng=np.random.default_rng(SEED+3)
    F=np.eye(4).reshape(2,2,2,2).transpose(1,0,2,3).reshape(4,4)
    W=F/2
    err=[]
    for _ in range(512):
        x,y=haar(2,rng)[:,0],haar(2,rng)[:,0]
        value=np.trace(W@kron(projector(x),projector(y)))
        err.append(abs(value-.5*abs(np.vdot(x,y))**2))
    assert max(err)<TOL and abs(np.linalg.eigvalsh(W)[0]+.5)<TOL
    # Partial transposition, legal on all separable inputs, fails on an entangled one.
    bell=projector(np.array([1.,0.,0.,1.])/np.sqrt(2))
    assert np.max(abs(transpose_on(bell,[2,2],[0])-W))<TOL
    # Insufficient local control. Convex hull of local products and all computational
    # diagonal-phase images. Extend by arbitrary diagonal phases locally. Adding
    # local X flips keeps the family invariant but does not generate all pure states.
    p=np.array([1.,1.])/np.sqrt(2)
    g=np.diag([1.,1.,1.,-1.])
    flat=g@kron(p,p)
    assert abs(np.linalg.det(flat.reshape(2,2)))>.49
    assert abs(np.linalg.det(np.diag(bell).reshape(2,2))-.25)<TOL
    assert abs(np.linalg.det(abs(flat.reshape(2,2))**2))<TOL
    # Irreversible common-random-bit reset. Sends all normalized inputs to
    # a correlated classical mixture, annihilates every difference of inputs.
    mix=np.diag([.5,0.,0.,.5])
    reset=lambda x:np.trace(x)*mix
    assert np.max(abs(reset(projector(flat))-reset(np.eye(4)/4)))<TOL
    assert np.linalg.det(np.diag(mix).reshape(2,2))>.24
    print('Product test max error',max(err))


def energy():
    # Two isolated unit frequency gaps, tested on product eigenstates. A
    # transpose at B reverses its angular generator but keeps its energy readings.
    A,B=np.diag([0.,1.]),np.diag([0.,1.,2.])
    rows=[]
    rng=np.random.default_rng(SEED+4)
    for sense in (1,-1):
        K=kron(A,np.eye(3))+sense*kron(np.eye(2),B.T)
        for local_b in [1.,1.25]:
            reference=kron(A,np.eye(3))+local_b*kron(np.eye(2),B.T)
            for joint in [1.,1.25,-1.25]:
                H=joint*K
                r=H-reference
                da=r[3,3]-r[0,0]
                db=r[1,1]-r[0,0]
                assert max(abs(da-(joint-1)),abs(db-(sense*joint-local_b)))<TOL
                # Context-dependent assignment conserves the proposed energy on
                # the uncoupled system. It cannot be carried over unchanged to a generic contact.
                assert np.linalg.norm(K@reference-reference@K)<TOL
                G=haar(6,rng)
                Kint=G@np.diag(np.arange(6))@adj(G)
                noncommuting=np.linalg.norm(Kint@reference-reference@Kint)
                assert noncommuting>.1
                rows.append([sense,local_b,joint,da,db,noncommuting])
    write('energy-restriction.csv','sense_B local_B joint delta_A delta_B '
          'commutator_fixed_free_energy_random_generator',rows)


if __name__=='__main__':
    bench()
    counterexamples()
    energy()
