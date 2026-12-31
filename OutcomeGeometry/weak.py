"""Passive two-mode weak dilution. What is in the tap, and what stayed behind?"""
from math import pi,sqrt,ceil,log
import numpy as np
from scipy.special import ndtr, gammaln
from scipy.integrate import quad
from common import save
from silence import labels,overlap,number_vectors,witness_wave


def modes(z,L):
    return np.stack([np.sqrt(np.maximum(0.,1-abs(z)**2/L)),z/sqrt(L)])


def packets(V,n):
    # Apply the normalized output creation operator n times; basis labels count tapped photons.
    out = np.ones((1,V.shape[1]),complex)
    for k in range(1,n+1):
        tmp = np.zeros((k+1,V.shape[1]),complex)
        tmp[:-1] = out*V[0]*np.sqrt(np.arange(k,0,-1)[:,None]/k)
        tmp[1:] += out*V[1]*np.sqrt(np.arange(1,k+1)[:,None]/k)
        out = tmp
    return out


def score(G):
    return .5+(G[0,1].real+G[1,2].imag)/4


def compare(A,L):
    z = labels(A)
    v = modes(z,L)
    r = v.conj().T@v
    U = packets(v,L)
    F = U.conj().T@U
    C = np.exp(L*(r-1))
    H = overlap(z)
    assert np.max(abs(F-r**L))<1e-10
    assert abs(score(F)-witness_wave(U))<1e-10
    assert np.max(abs(F.diagonal()-1))<1e-10
    # Independently propagate the coherent through and side fields, keeping both.
    W = number_vectors(sqrt(L)*v[0],int(3*L+128))
    T = number_vectors(sqrt(L)*v[1],80)
    assert np.max(abs(C-(W.conj().T@W)*(T.conj().T@T)))<1e-10
    assert np.max(abs(H-T.conj().T@T))<1e-10
    # The orthogonal retained occupations make the side diagonal on number input.
    P = abs(U[:,1])**2
    assert np.max(abs(P-abs(U[:,2])**2))<1e-10
    n = np.arange(max(L+1,80))
    ref = np.exp(-A+n*np.log(A)-gammaln(n+1))
    tv = .5*np.sum(abs(np.pad(P,(0,len(n)-len(P)))-ref))
    assert abs(P@np.arange(L+1)-A)<1e-10
    iid = ((1+r**2)/2)**L
    tied = (1+r**(2*L))/2
    rho = np.outer(T[:,1],T[:,1].conj())-np.outer(T[:,2],T[:,2].conj())
    distance = .5*np.sum(abs(np.linalg.eigvalsh(rho)))
    assert abs(distance-sqrt(1-np.exp(-3*A)))<1e-10
    return dict(A=A,L=L,side_mean=P@np.arange(L+1),tap_count_tv=tv,
                fock_error=np.max(abs(F-H)),coherent_error=np.max(abs(C-H)),
                independent_error=np.max(abs(iid-H)),shared_error=np.max(abs(tied-H)),
                fock_plus=score(F),coherent_plus=score(C),shared_plus=score(tied),
                limit_plus=score(H),fock_side_best=.5,
                coherent_side_best=.5+.5*distance,coherent_sign=ndtr(sqrt(3*A)),
                fock_full_best=.5+.5*sqrt(max(0,1-abs(F[1,2])**2)))


def wavefunctions(x,n):
    v = np.empty(n)
    v[0] = np.exp(-.5*x*x)*pi**(-.25)
    v[1] = sqrt(2)*x*v[0]
    for k in range(2,n):
        v[k] = sqrt(2/k)*x*v[k-1]-sqrt((k-1)/k)*v[k-2]
    return v


def homodyne(A,L):
    z = labels(A)
    v = modes(z,L)
    P = abs(packets(v,L))**2
    # Choose the phase of the local oscillator along the outer pair difference.
    T = number_vectors(z*np.exp(-1j*np.angle(z[1]-z[2])),L+1)
    def density(x,source,j):
        u = wavefunctions(x,L+1)
        if source=="number":
            return P[:,j]@u**2
        if source=="forgotten":
            return abs(T[:,j])**2@u**2
        return abs(T[:,j]@u)**2
    rows = []
    for source in ("number","coherent","forgotten"):
        q = [quad(lambda x:density(s*x,source,j),0,14,epsabs=1e-13,
                  epsrel=1e-13)[0] for j,s in [(1,1),(2,-1)]]
        score = sum(q)/2
        assert abs(score-(ndtr(sqrt(3*A)) if source=="coherent" else .5))<1e-11
        rows.append(dict(source=source,first_correct=q[0],second_correct=q[1],score=score))
    save("weak-homodyne",rows)
    save("weak-curve",[dict(x=x,number=density(x,"number",1),
                            coherent1=density(x,"coherent",1),
                            coherent2=density(x,"coherent",2),forgotten=density(x,"forgotten",1))
                       for x in np.linspace(-4,4,401)])
    gap = rows[1]["score"]-rows[0]["score"]
    save("weak-test",[dict(A=A,L=L,contrast=gap,midpoint=gap/2,bias=.01,risk=.01,
                           per_source=ceil(log(100)/(gap/2-.01)**2))])


if __name__=="__main__":
    save("weak-data",[compare(A,2**k) for A in (.1,.25,.5,.6,1.) for k in range(9)])
    homodyne(.25,64)
