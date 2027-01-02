"""Interacting simultaneous controls and a price on all states."""
from itertools import product
import numpy as np
from scipy.linalg import expm, null_space
from common import save

eye=np.eye(3)
P=np.array([np.outer(v,v) for v in eye])
alpha=2*np.pi/3
F=np.exp(1j*alpha*np.outer(np.arange(3),np.arange(3)))/np.sqrt(3)
phi=np.ones(3)/np.sqrt(3)
R=np.outer(phi,phi)
bits=np.array(list(product([0,1],repeat=3)))
W=(-1.)**(bits@bits.T)/np.sqrt(8)
angles=np.array([-.71,1.31,.47])


def close(a,b):
    assert np.max(np.abs(np.asarray(a)-b))<1e-8,(a,b)


def absolute(M):
    d,U=np.linalg.eigh(M)
    return (U*abs(d))@U.conj().T


def val(v,A):
    return np.vdot(v,A@v).real


def case(name,t,A,psi,read):
    Q=np.array(list(map(absolute,A)))
    S=sum(Q)
    B=np.linalg.eigvalsh(S)[-1]
    blank=1-val(psi,S)
    M=sum(val(psi,q-q@q) for q in Q)
    I=np.eye(len(psi))
    def go(theta):
        K=np.einsum("i,ijk->jk",theta,A)
        a=expm(1j*K)@psi
        d,U=np.linalg.eigh(K)
        close(a,U@(np.exp(1j*d)*(U.conj().T@psi)))
        return a
    prices=[]
    hits=[]
    for h,b in product(range(3),repeat=2):
        v=go(alpha*((b+h*np.arange(3)+1)%3-1))
        prices.append(val(v,S))
        hits.append(val(v,read[h]))
    p=max(0.,1-np.mean(hits))
    out=go(angles)
    fresh=np.array([val(out,q) for q in read])
    close(sum(fresh),1.)
    target=abs(F.conj().T@(np.exp(1j*angles)*phi))**2
    amps=W@np.array([go(np.pi*b) for b in bits])/np.sqrt(8)
    probs=(abs(amps)**2).sum(axis=1)
    close(sum(probs),1.)
    wrong=sum(probs[bits.sum(axis=1)!=1])
    delta=2-sum(np.linalg.norm((A[i]-A[i-1])@psi)**2 for i in range(3))
    if B<=1+1e-9:
        assert min(blank,M,delta)>-1.e-8
        cap=np.sqrt(88*p)
        assert delta<=cap+1e-8
        assert M<=52*np.sqrt(p)+1e-8
        bound=(np.sqrt(max(0.,blank))+np.pi/2*np.sqrt(max(0.,M+blank))
               +2*np.sqrt(max(0.,M)))**2
        assert wrong<=bound+1e-8
        # Positive coordinates with two signs and an unused slot in a larger space.
        pieces=[I-S]+[(q+s*a)/2 for q,a in zip(Q,A) for s in [-1,1]]
        def root(q):
            z,V=np.linalg.eigh(q)
            return (V*np.sqrt(np.clip(z,0,None)))@V.conj().T
        J=np.vstack([root(E) for E in pieces])
        close(J.conj().T@J,I)
        dirs=np.vstack([np.zeros(3)]+[s*u for u in eye for s in [-1,1]])
        for i in range(3):
            G=np.repeat(dirs[:,i],len(psi))
            close(J.conj().T@(G[:,None]*J),A[i])
            close(J.conj().T@((G*G)[:,None]*J),Q[i])
        if p<1e-14:
            close(fresh,target)
            close(wrong,0.)
    else:
        bound=""
    if name=="compressed":
        close(B,np.sqrt(1.5))
        close(prices[0],np.sqrt(2/3))
        close(p,0.)
        assert max(prices)>1.02 and wrong>.01
    return dict(case=name,control=t,uniform=B,initial=1-blank,
                max_word=max(prices),average_word=np.mean(prices),word_error=p,
                wrong_count=wrong,direct_bound=bound,defect=M,delta=delta,
                new_error=.5*abs(fresh-target).sum(),
                commutator=np.linalg.norm(A[0]@A[1]-A[1]@A[0]))


def main():
    read=[np.outer(v,v.conj()) for v in F.T]
    rows=[case("standard",0,P,phi,read)]
    for seed in range(55540,55544):
        rng=np.random.default_rng(seed)
        V=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
        Y=np.array([s*(V@a@V.conj().T) for s,a in zip([1,-1,1],P)])
        for t in np.geomspace(1.e-5,1.,24):
            A=P*(1-t)+t*Y
            price=np.linalg.eigvalsh(sum(map(absolute,A)))[-1]
            rows.append(case("signed_"+str(seed),t,A/price,phi,read))
    for k in [.5,1,4,16]:
        A=P+(2/(9*k+6)-1/3)*R+k*(eye-R)
        rows.append(case("coupled",k,A,phi,read))
    # Both senses of turning. Transform from orientation basis into sum/difference.
    psi=np.r_[phi,np.zeros(3)]
    Z=np.array([np.kron(np.array([[0,1],[1,0]]),a) for a in P])
    T=np.kron(np.array([[1.,1.],[1.,-1.]])/np.sqrt(2),eye)
    read6=[T@np.block([[a,np.zeros((3,3))],[np.zeros((3,3)),a.conj()]])@T for a in read]
    rows.append(case("two_signs",0.,Z,psi,read6))
    # Drop one unobserved direction. Distinct words still have disjoint labels.
    dark=np.r_[np.zeros(3),phi]
    J=null_space(dark[None,:])
    A=J.T@Z@J
    rows.append(case("compressed",0.,A,J.T@psi,[J.T@a@J for a in read6]))
    rows.append(case("rescaled",0.,np.sqrt(2/3)*A,J.T@psi,[J.T@a@J for a in read6]))
    print(len(rows),rows[-2],rows[-1])
    save("allstates-data",rows)


if __name__=="__main__":
    main()
