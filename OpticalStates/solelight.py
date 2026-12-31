"""Energy-resolved emission, explicit reference-state propagation and decoding."""
import math
import numpy as np
from scipy.optimize import minimize
from common import save


def ceiling(d,p):
    return ((d-1)**2+1+2*(d-1)*np.sqrt(max(0,1-d*p)))/d**2


def isom(rng,m,d):
    return np.linalg.qr(rng.normal(size=(m,d))+1j*rng.normal(size=(m,d)))[0]


def emitted(A):
    # Each block has a distinct battery reading. Trace over the battery.
    d=A[0].shape[1]
    blocks=[]
    for mat in A:
        v=mat.T.ravel()/np.sqrt(d)
        blocks.append(np.outer(v,v.conj()))
    # Keep the reference as the first tensor index in each number sector.
    assert np.max(abs(sum(M.conj().T@M for M in A)-np.eye(d)))<1e-9
    return blocks


def direct(A,rng=None):
    d=A[0].shape[1]
    bell=np.eye(d).ravel()/np.sqrt(d)
    recovered=np.zeros((d*d,d*d),complex)
    probs=[]
    for M,b in zip(A,emitted(A)):
        t=len(M)
        probs.append(np.trace(b).real)
        if rng is None:
            u,s,vh=np.linalg.svd(M,full_matrices=True)
            k=min(d,t)
            rec=[vh[:k].conj().T@u[:,:k].conj().T]
            for j in range(k,t):
                rec.append(np.outer(np.eye(d)[0],u[:,j].conj()))
        else:
            count=1+(t+d-1)//d
            rec=isom(rng,d*count,t).reshape(count,d,t)
        for R in rec:
            H=np.kron(np.eye(d),R)
            recovered+=H@b@H.conj().T
    assert abs(np.trace(recovered)-1)<1e-9
    q=np.array(probs)
    n=np.arange(len(q))
    assert abs(q@n+q@(n[-1]-n)-n[-1])<1e-9
    return (bell@recovered@bell).real,q


def scan_qubit(p):
    # Vacuum maps to a guessed pure state. Optimize real rotations within
    # the two-dimensional populated block, independently of the polar rule.
    a=2*p
    r=np.array([[np.sqrt(a),0.]])
    m=np.diag([np.sqrt(1-a),1.])
    def neg(z):
        c,s=np.cos(z),np.sin(z)
        R=np.array([[c[0]], [s[0]]])
        T=np.array([[c[1],-s[1]],[s[1],c[1]]])
        return -((np.trace(R@r))**2+(np.trace(T@m))**2)/4
    return -minimize(neg,[.41,-.73],method="BFGS",tol=1e-11).fun


def main():
    rng=np.random.default_rng(54007)
    rows=[]
    for d in (2,3,4):
        for p in np.linspace(0,1/d,81):
            a=min(1,d*p)
            vac=np.eye(d)[:1]*np.sqrt(a)
            A=[vac,np.diag([np.sqrt(1-a)]+[1.]*(d-1))]
            F,q=direct(A)
            assert abs(F-ceiling(d,p))<1e-9
            best=scan_qubit(p) if d==2 else ""
            if d==2:
                assert abs(best-F)<1e-9
            rows.append(dict(d=d,vacuum=q[0],number=q[1],energy_debit=q[1],
                             fidelity=F,ceiling=ceiling(d,p),scan=best,nonvacuum_contribution=F-a/d**2))
    save("solelight-data",rows)
    stress=[]
    for d,m,L in [(2,1,3),(2,2,2),(2,3,3),(3,2,2),(3,3,2),(4,3,2),(4,4,2)]:
        dims=[math.comb(n+m-1,n) for n in range(L+1)]
        for i in range(36):
            V=isom(rng,sum(dims),d)
            A=np.split(V,np.cumsum(dims)[:-1])
            F,q=direct(A)
            worst,_=direct(A,rng)
            analytic=sum(sum(np.linalg.svd(M,compute_uv=False))**2 for M in A)/d**2
            assert abs(F-analytic)<1e-9 and worst<=F+1e-9 and F<=ceiling(d,q[0])+1e-9
            if m==1:
                assert abs(F-1/d)<1e-9
            stress.append(dict(d=d,modes=m,L=L,case=i,vacuum=q[0],number=q@np.arange(L+1),
                               direct=F,analytic=analytic,random_decoder=worst,cap=ceiling(d,q[0])))
    save("solelight-random",stress)
    examples=[]
    for name,A in [("one",[np.zeros((1,2)),np.eye(2),np.zeros((3,2))]),
                   ("one_or_two",[np.zeros((1,2)),np.eye(2)/np.sqrt(2),np.eye(3,2)/np.sqrt(2)]),
                   ("mean_one",[np.array([[1.,0.]]),np.zeros((2,2)),np.array([[0.,1.],[0.,0.],[0.,0.]])]),
                   ("sign",[np.array([[1.,0.]]),np.array([[0.,1.],[0.,0.]]),np.zeros((3,2))])]:
        F,q=direct(A)
        examples.append(dict(code=name,no=q[0],one=q[1],two=q[2],mean=q@[0,1,2],Bell=F))
    # Broken control. A uniform superposition of battery levels 1..J
    # emits vacuum for zero and a photon for one. Trace over the shifted battery.
    escaped=[]
    for J in (1,2,4,8,16,32):
        r=np.r_[0.,np.ones(J)/np.sqrt(J)]
        s=np.roll(r,-1)
        A=[np.diag([x,y]) for x,y in zip(r,s)]
        v=sum(emitted(A))
        u=np.eye(2).ravel()/np.sqrt(2)
        f=(u@v@u).real
        assert abs(f-(1-1/(2*J)))<1e-10
        escaped.append(dict(levels=J,vacuum=.5,F=f,cap_if_sharp=.5))
    # If only visible classical signs are retained, the remaining label is
    # always right, though half the inputs vanished and Bell fidelity is 1/2.
    P=np.array([[1.,0.],[0.,1.]])  # rows inputs, columns vacuum and bright
    assert P[1,1]/P[:,1].sum()==1 and P[:,1].mean()==.5
    assert abs(examples[-1]["Bell"]-.5)<1e-10
    save("solelight-coherence",escaped)
    save("solelight-examples",examples)
    print("angle check",max(abs(t['fidelity']-t['scan']) for t in rows if t["d"]==2))
    print("sector error",max(abs(t["direct"]-t["analytic"]) for t in stress))
    print("radius for 8192 each",np.sqrt(np.log(200)/(2*8192)))


if __name__=="__main__":
    main()
