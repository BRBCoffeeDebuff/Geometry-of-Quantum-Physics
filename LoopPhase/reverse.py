"""29K. Forward use, retained phase groups and weighted Kraus transposition."""
from math import pi
import numpy as np
from scipy.linalg import block_diag
from scipy.stats import unitary_group
from common import save
from exchange import block, E, TAG, BETA, PAY, distribution
from memory import PAIR, flag, ROWS
from null_cost import gate

SEED, TOL = 2912111, 1e-9
GROUPS = ((6,),(3,3),(3,2,1),(2,2,2),(1,1,1,1,1,1))


def outer(v):
    return np.outer(v,np.conj(v))


def norm(H):
    return np.linalg.eigvalsh(H)[-1]


def ket(n,rng):
    a = rng.normal(size=n)+1j*rng.normal(size=n)
    return a/np.linalg.norm(a)


def choi_outputs(kraus):
    """Feed half an entangled pair through each forward operation, keep the other half."""
    n = kraus.shape[-1]
    pair = np.eye(n).ravel()/np.sqrt(n)
    return [sum(outer(np.kron(np.eye(n),K)@pair) for K in Ks) for Ks in kraus]


def test(kraus,w,sizes,rho,thermal=None):
    n = kraus.shape[-1]
    assert sum(sizes)==n
    I = np.eye(n)
    ends = np.cumsum([0,*sizes])
    ps = [np.diag((np.arange(n)>=l)&(np.arange(n)<r)).astype(float)
          for l,r in zip(ends,ends[1:])]
    h = sum(a*K@K.conj().T for a,Ks in zip(w,kraus) for K in Ks)
    comp = sum(K.conj().T@K for Ks in kraus for K in Ks)
    assert np.max(abs(comp-I))<TOL
    known = max(norm(P@h@P) for P in ps)
    target = [a*sum(K.T@rho@K.conj() for K in Ks) for a,Ks in zip(w,kraus)]
    # Explicit POVM on forward output and unknown reverse input.
    m = max(sizes)
    measure = sum(outer(P.ravel()) for P in ps)/m
    assert abs(norm(measure)-1)<TOL
    C = n*m*max(w)
    actual = []
    for a,omega in zip(w,choi_outputs(kraus)):
        joint = np.kron(omega,rho)
        effect = np.kron(I,measure*a/max(w))
        after = (effect@joint).reshape(n,n*n,n,n*n)
        actual.append(np.trace(after,axis1=1,axis2=3))
    change = np.max(abs(np.array(actual)*C-target))
    p = np.trace(sum(actual)).real
    assert p>=-TOL and p<=1+TOL
    # A separate circuit, given the classical description of the whole input.
    state = rho if thermal is None else thermal
    fixed = n*norm(state)*max(w)
    direct = 0.
    for a,omega,Ks in zip(w,choi_outputs(kraus),kraus):
        proj = np.kron(I,state.T*a/(norm(state)*max(w)))
        answer = np.trace((proj@omega).reshape(n,n,n,n),axis1=1,axis2=3)
        expected = a*sum(K.T@state@K.conj() for K in Ks)
        assert np.max(abs(fixed*answer-expected))<TOL
        direct += np.trace(answer).real
    return dict(c=known,all_known=norm(h),one_use=C,success=p,fixed=fixed,
                fixed_success=direct,error=change)


def devices():
    rng = np.random.default_rng(SEED)
    n = 6
    flat = np.exp(1j*np.arange(n)*.4)/np.sqrt(n)
    states = {"flat":flat,"point":np.eye(n)[0]}
    regular = {"wire":np.eye(n)[None,None]}
    for name,v in states.items():
        regular[name] = np.stack([np.outer(v,x) for x in np.eye(n)])[None]
    rows,check,broken = [],[],[]
    for i in range(25):
        name = list(regular)[i] if i<3 else "random"+str(i)
        if i<3:
            K,w = regular[name],np.ones(1)
        else:
            K = unitary_group.rvs(n*6,random_state=rng)[:,:n].reshape(3,2,n,n)
            w = np.array([.3,1.,2.2])
        for sizes in GROUPS:
            group = "+".join(map(str,sizes))
            rho = block_diag(*(outer(ket(size,rng)) for size in sizes))/len(sizes)
            out = test(K,w,sizes,rho,np.eye(n)/n)
            assert out["error"]<TOL
            if name=="wire":
                assert abs(out["success"]*n*max(sizes)-1)<TOL
                assert abs(out["c"]-1)<TOL
            if name in states:
                assert abs(out["c"]-(n if name=="point" else max(sizes)))<TOL
            rows.append(dict(device=name,blocks=group,**out))
            if name=="wire":
                v = (np.eye(n)[0]+1j*np.eye(n)[-1])/np.sqrt(2)
                missed = test(K,w,sizes,outer(v))
                assert abs(missed["error"]-(.5 if len(sizes)>1 else 0.))<TOL
                broken.append(dict(blocks=group,**missed))
        if i>=3:
            # Change the unobserved Kraus basis independently inside every label.
            rotated = np.array([np.einsum("ab,bij->aij",unitary_group.rvs(2,random_state=rng),ks)
                                for ks in K])
            info = test(rotated,w,sizes,rho,np.eye(n)/n)
            check.append(dict(case=name,max_difference=max(abs(info[t]-out[t]) for t in out)))
            assert check[-1]["max_difference"]<TOL
    save("reverse-data",rows)
    save("reverse-hidden",check)
    save("reverse-broken",broken)


def reference_test():
    # Retain a two-state reference entangled with a reverse input.
    rng = np.random.default_rng(SEED+1)
    rows = []
    for n in (2,3,4,5,6):
        K = unitary_group.rvs(n*4,random_state=rng)[:,:n].reshape(2,2,n,n)
        w = [.7,1.6]
        for m in range(2,n+1):
            state = np.zeros((n,2),complex)
            state[:m] = ket(m*2,rng).reshape(m,2)
            rho = outer(state.ravel())
            P = np.diag((np.arange(n)<m).astype(float))
            F = outer(P.ravel())/m
            for b,omega in enumerate(choi_outputs(K)):
                joint = np.kron(omega,rho)
                E = np.kron(np.kron(np.eye(n),F*w[b]/max(w)),np.eye(2))
                state6 = (E@joint).reshape(n,n*n,2,n,n*n,2)
                out = np.trace(state6,axis1=1,axis2=4).reshape(n*2,n*2)
                expected = w[b]*sum(np.kron(k.T,np.eye(2))@rho@np.kron(k.conj(),np.eye(2))
                                    for k in K[b])
                delta = np.max(abs(out*n*m*max(w)-expected))
                assert delta<TOL
                rows.append(dict(n=n,m=m,b=b,probability=np.trace(out).real,error=delta))
    save("reverse-reference",rows)


def readout(law,e,beta,r):
    # law[x,y,b] uses forward launches, normalized for each initial x.
    n = len(e)
    assert np.max(abs(law.sum(axis=(1,2))-1.))<TOL
    p = distribution(e,beta)
    z = e[None,:,None,:]-e[:,None,None,:]-r
    s = z@beta
    joint = law.mean(axis=0)
    x = n*p[:,None]*np.exp(r@beta)[None,:]
    gamma = (joint*x).sum()
    thermal = p[:,None,None]*law
    forward = (thermal*s).sum()
    gap = gamma-1+forward
    exact = np.sum(thermal*(np.expm1(-s)+s))
    assert abs(exact-gap)<TOL
    # A report is impossible if the inferred input is absent from the spectrum.
    forbidden = np.min(np.max(abs(z),axis=3),axis=0)>TOL
    return dict(gamma=gamma,lo=x.min(),hi=x.max(),var=np.sum(joint*(x-gamma)**2),
                gap=gap,impossible=joint[forbidden].sum(),wrong=np.sum(law[np.max(abs(z),axis=3)>TOL])/n)


def thermal():
    rows, rates = [],[]
    for split in (False,True):
        u,_ = block(split,pi/2)
        law = abs(u.T[:,:,None])**2*np.eye(5)[TAG]
        y,b = np.indices((48,5))
        observed = ((b==1)&(E[y,1]<1)) | ((b==2)&(E[y,2]<1))
        rate = np.sum(law.mean(0)*observed)
        rates.append(rate)
        assert abs(rate-split/24)<TOL
        for label,beta in BETA.items():
            result = readout(law,E,beta,PAY)
            assert abs(result["impossible"]-rate)<TOL
            rows.append(dict(setup="quarter" if split else "whole",row=label,**result))
    for moves in (False,True):
        u,_ = flag(moves,pi/2)
        law = abs(u[:,::2].T.reshape(9,9,2))**2
        for label,beta in ROWS.items():
            result = readout(law,PAIR,beta,np.zeros((2,2)))
            assert abs(result["impossible"])<TOL
            assert abs(result["wrong"]-moves/9)<TOL
            rows.append(dict(setup="moves" if moves else "still",row=label,**result))
    save("reverse-thermal",rows)
    save("reverse-cost",[gate("underpaid",rates[0]+.001,rates[1]-.001,.01,.95,.001)])


if __name__=="__main__":
    devices()
    reference_test()
    thermal()
