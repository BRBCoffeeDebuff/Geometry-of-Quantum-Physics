"""24B. Generate pairs from opposite spin inputs, then compare the full circuit to contraction."""
import csv
from math import fsum
from pathlib import Path
from itertools import product
import numpy as np
from scipy.linalg import expm

ROOT=Path(__file__).resolve().parent
SEED=240002
TOL=1.e-10
I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
H=(X+Z)/np.sqrt(2.)
K=np.kron
EX=sum(K(t,t) for t in [X,Y,Z])/2
CNOT=np.eye(4)[[0,1,3,2]]
ANALYZER=K(H,I)@CNOT
ETA=.95
BIT=(0,1)


def write(name,header,rows):
    with (ROOT/name).open('w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)


def source(angle,phase=True):
    # H_ex = (XX+YY+ZZ)/2. Neither a Bell vector nor conditional amplitudes are supplied.
    input_pair=K(I[0],I[1])
    wave=expm(-1j*angle*EX)@input_pair
    if phase:
        wave=K(np.diag([1.,-1j]),I)@wave
    return wave


def axis(u):
    return sum(r*op for r,op in zip(u,[X,Y,Z]))


def expectation(state,obs):
    return np.vdot(state,obs@state).real


def chsh(psi,c):
    left=[Z,X]
    right=[-(Z+(-1)**s*c*X)/np.sqrt(1+c*c) for s in BIT]
    return sum((-1)**(s*t)*expectation(psi,K(left[s],right[t])) for s,t in product(BIT,repeat=2))


def pairs():
    rng=np.random.default_rng(SEED)
    rows=[]
    for i in range(130):
        t=([0.,np.pi/4][i] if i<2 else rng.uniform(0.,np.pi/2))
        psi=source(t)
        a,b=rng.normal(size=(2,3))
        a/=np.linalg.norm(a)
        b/=np.linalg.norm(b)
        c=np.sin(2*t)
        corr=expectation(psi,K(axis(a),axis(b)))
        predicted=-a[2]*b[2]-c*(a[:2]@b[:2])
        A=expectation(psi,K(axis(a),I))
        B=expectation(psi,K(I,axis(b)))
        s=chsh(psi,c)
        joint=[expectation(psi,K((I+u*axis(a))/2,(I+v*axis(b))/2))
               for u,v in product([1.,-1.],repeat=2)]
        assert min(joint)>-TOL and abs(sum(joint)-1.)<TOL
        err=max(abs(corr-predicted),abs(A-a[2]*np.cos(2*t)),abs(B+b[2]*np.cos(2*t)),
                abs(s-2*np.sqrt(1+c*c)))
        assert err<TOL
        rows.append([i,t,*a,*b,A,B,corr,*joint,s,err])
    broken=source(np.pi/4,False)
    assert abs(expectation(broken,K(X,X)))<TOL
    assert abs(expectation(broken,K(Z,Z))+1)<TOL
    write('pairs.csv','id angle ax ay az bx by bz A B AB pp pm mp mm CHSH max_error',rows)
    print('Pair maximum error',max(r[-1] for r in rows))


def square():
    obs=[[K(X,I),K(I,X),K(X,X)],[K(I,Y),K(Y,I),K(Y,Y)],[K(X,Y),K(Y,X),K(Z,Z)]]
    contexts=obs+list(zip(*obs))
    signs=[1]*5+[-1]
    for triple,s in zip(contexts,signs):
        a,b,c=triple
        assert all(np.max(abs(x@y-y@x))<TOL for x in triple for y in triple)
        assert np.max(abs(a@b@c-s*np.eye(4)))<TOL
    vals=[]
    for bits in product([-1,1],repeat=9):
        a=np.array(bits).reshape(3,3)
        vals.append(sum(np.prod(a,axis=1))+np.prod(a,axis=0)@np.array([1,1,-1]))
    assert max(vals)==4
    write('square.csv','deterministic_score assignments',[[v,vals.count(v)] for v in sorted(set(vals))])


def records(prob,shift=0.):
    # Nine records: two signed early/late times x two calibrated energy bins plus a miss.
    result=[1-ETA]
    for j,p in enumerate(prob):
        early=[.7,.3][j]+shift
        low=[.8,.25][j]
        result.extend(ETA*p*np.outer([early,1-early],[low,1-low]).ravel())
    assert abs(sum(result)-1)<TOL and min(result)>-TOL
    return np.array(result)


def test_network():
    bias=np.arctan(.5)
    cases=[('full',np.pi/4,np.pi/4),('biased',bias,bias),('unequal',.22,.67),
           ('weak',.0005,.71),('absent',0.,.4)]
    branches,network,loc,dist=[],[],[],[]
    for name,t,r in cases:
        c,q=np.sin(2*t),np.sin(2*r)
        psi,phi=source(t),source(r)
        # Unitary analyzer on BC; indices in wire order A B C D.
        arrived=(K(K(I,ANALYZER),I)@K(psi,phi)).reshape(2,2,2,2)
        # Independent two-index contraction using the two source matrices.
        A=np.array([[0.,np.cos(t)],[-np.sin(t),0.]])
        D=np.array([[0.,np.cos(r)],[-np.sin(r),0.]])
        mixture=np.zeros((4,4),complex)
        avg=0.
        for u,v in product(BIT,repeat=2):
            block=arrived[:,u,v,:]
            amp=block.ravel()
            actual=np.outer(amp,amp.conj())
            B=np.array([[(-1)**(u*i)*int((i^j)==v) for j in BIT] for i in BIT])/np.sqrt(2)
            target=(A@B@D).ravel()
            err=np.max(abs(actual-np.outer(target,target)))
            prob=np.trace(actual).real
            conc=2*abs(np.linalg.det(block))/prob
            assert err<TOL and abs(prob*conc-c*q/4)<TOL
            avg+=prob*conc
            mixture+=actual
            branches.append([name,t,r,u,v,prob,conc,prob*conc,err])
        assert abs(avg-c*q)<TOL
        assert np.max(abs(mixture-K(A@A.T,D.T@D)))<TOL
        ang=np.arctan(np.sqrt(c*q))
        axes=[np.cos(ang)*Z+(-1)**j*np.sin(ang)*X for j in BIT]
        # Each row of R is the eigenbra of the requested observable, + then -.
        R=[np.linalg.eigh(M)[1][:,::-1].conj().T for M in axes]
        iterms,jterms=[],[]
        tensor=np.zeros((2,2,2,2,2,2))
        for x,z in product(BIT,repeat=2):
            U=K(K(R[x],np.eye(4)),R[z])
            raw=(abs(U@arrived.ravel())**2).reshape(2,2,2,2)
            assert abs(raw.sum()-1)<TOL
            tensor[x,z]=raw
            for a,u,v,d in product(BIT,repeat=4):
                pr=raw[a,u,v,d]
                iterms.append(pr*(-1)**(a+v+d)/4)
                jterms.append(pr*(-1)**(x+z+a+u+d)/4)
                dist.append([name,x,z,a,u,v,d,pr])
        Istat,Jstat=fsum(iterms),fsum(jterms)
        # Keep the naive value to expose ill-conditioning of sqrt at zero.
        naive=np.sqrt(abs(sum(iterms)))+np.sqrt(abs(sum(jterms)))
        score=np.sqrt(abs(Istat))+np.sqrt(abs(Jstat))
        assert abs(score-np.sqrt(1+c*q))<TOL,(name,Istat,Jstat,score,c,q)
        network.append([name,c,q,avg,ang,Istat,Jstat,score,score*ETA**1.5,naive])
        # Include the station's entire 4-outcome marginal and both individual wings.
        middle=tensor.sum(axis=(2,5))
        assert np.max(abs(middle-middle[0,0]))<TOL
        for side in ['A','D']:
            for own in BIT:
                marg=[]
                for other in BIT:
                    if side=='A':
                        p=tensor[own,other].sum(axis=(1,2,3))
                    else:
                        p=tensor[other,own].sum(axis=(0,1,2))
                    rec=records(p)
                    bad=records(p,.1*other)
                    early=sum(rec[[1,2,5,6]])
                    bad_early=sum(bad[[1,2,5,6]])
                    marg.append(rec)
                    loc.append([name,side,own,other,*rec,1-early,1-bad_early])
                assert np.max(abs(marg[0]-marg[1]))<TOL
                assert abs(loc[-1][-1]-loc[-2][-1]+.095)<TOL
    write('branches.csv','case theta phi u v probability concurrence weighted state_error',branches)
    write('network.csv','case C1 C2 swapped_mean angle I J ideal all_trials_95pct naive_sum',network)
    write('local.csv','case wing own remote miss plus_early_low plus_early_high plus_late_low '
          'plus_late_high minus_early_low minus_early_high minus_late_low minus_late_high '
          'gate_miss bad_gate_miss',loc)
    write('joint.csv','case x z a u v d probability',dist)
    print('Network checks',[(r[0],r[-3],r[-2]) for r in network])


if __name__=='__main__':
    pairs()
    square()
    test_network()
