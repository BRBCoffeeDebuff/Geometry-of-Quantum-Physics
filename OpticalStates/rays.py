"""Conditional direction tests. Propagate distinct occupation paths through passive matrices."""
from itertools import product
from math import factorial,sqrt,exp,pi,ceil,log,prod
import numpy as np
from scipy.linalg import null_space
from common import save


def extend(B):
    # Extend the desired transfer block by vacuum inputs and guarded outputs.
    lam,V = np.linalg.eigh(np.eye(B.shape[1])-B.conj().T@B)
    assert min(lam)>-1e-12
    support = lam>1e-12
    C = np.sqrt(lam[support,None])*V[:,support].conj().T
    T = np.vstack([B,C])
    U = np.column_stack([T,null_space(T.conj().T)])
    assert np.linalg.norm(U.conj().T@U-np.eye(len(U)))<1e-12
    return U


def propagate(U,occ,rows):
    # Track each way of assigning an incoming excitation to a still empty output.
    # Double occupancy and excess ports cannot lead to the selected event.
    if sum(occ)!=rows:
        return 0j
    wave = {0:1.+0j}
    for j,num in enumerate(occ):
        for s in range(num):
            tmp = {}
            for mask,a in wave.items():
                for k in range(rows):
                    if mask & (1<<k):
                        continue
                    new = mask | (1<<k)
                    tmp[new] = tmp.get(new,0)+a*U[k,j]/sqrt(s+1)
            wave = tmp
    return wave.get((1<<rows)-1,0.)


def amplitudes(B,q,degree):
    U = extend(B)
    D = B.shape[1]-2  # signal, coherent reference, numeral auxiliary
    out = {}
    for occ in product(range(degree+1),repeat=D):
        remaining = degree-sum(occ)
        if remaining>=0:
            out[occ] = propagate(U,occ+(remaining,q),len(B))*exp(-.5)/sqrt(factorial(remaining))
    return out


def wave(A,z,cap=10,dephase=False):
    total = 0
    for occ,a in A.items():
        if sum(occ)>=cap:
            continue
        v = a*prod(x**n/sqrt(factorial(n)) for x,n in zip(z,occ))
        total += abs(v)**2 if dephase else v
    return exp(-np.vdot(z,z).real)*(total if dephase else abs(total)**2)


def special():
    B = np.zeros((6,4),complex)
    B[:,-1] = 1/sqrt(6)
    for j in range(3):
        B[2*j:2*j+2,j] = np.array([1j,-1j])/sqrt(2)
    return B


def general(forms,d):
    # Rows for the Waring identity of Aralov et al., Lemma 1.
    raw = np.array([list(-np.exp((2*h+1)*1j*pi/d)*form)+[1]
                    for form in forms for h in range(d)])
    scale = .92/np.linalg.norm(raw,2)
    return scale*raw,scale


def main():
    B = special()
    assert len(extend(B))==6
    A = amplitudes(B,4,2)
    S = sum(abs(v)**2 for v in A.values())
    assert abs(S-5/(216*exp(1)))<1e-12
    data = []
    for z in [(0,0),(1,0),(1j,0),(1,1j),(.37+.25j,-.81j)]:
        p = wave(A,z)
        target = exp(-1-np.vdot(z,z).real)*abs(1+z[0]**2+z[1]**2)**2/216
        assert abs(p-target)<1e-9
        data.append(dict(x_real=z[0].real,x_imag=z[0].imag,y_real=z[1].real,
                         y_imag=z[1].imag,paths=p,formula=target,
                         dephased=wave(A,z,dephase=True),projection_scale=S))
    save("rays-data",data)
    # Both altered blocks are physical. The first changes a signal phase.
    wrong = B.copy()
    wrong[:,0] *= 1j
    missing = B.copy()
    missing[:,0] = 0
    controls = dict(aligned=A,sign=amplitudes(wrong,4,2),blocked=amplitudes(missing,4,2))
    phase = []
    for t in np.linspace(0,1,121):
        z = [np.exp(1j*pi*t),0]
        phase.append(dict(phase_pi=t,**{k:wave(v,z) for k,v in controls.items()},
                          dephased=wave(A,z,dephase=True)))
    save("rays-phase",phase)
    refine = []
    for cap in (1,2,3,4):
        for m in (1,2,3,4,8,32):
            avg = np.mean([wave(A,[np.exp(2j*pi*j/m),0],cap) for j in range(m)])
            exact = wave(A,[1,0],dephase=True)
            refine.append(dict(cap=cap,phases=m,average=avg,exact=exact,error=abs(avg-exact)))
            if cap>=3 and m>=3:
                assert abs(avg-exact)<1e-12
    save("rays-refine",refine)
    other = []
    roots = [.3+.7j,-1.2j,.62]
    direct = np.array([[1,-a,0] for a in roots])
    lam = .9/np.linalg.norm(direct,2)
    C = amplitudes(lam*direct,0,3)
    for z in [0,1,1j,.37+.81j,roots[0]]:
        exact = exp(-1-abs(z)**2)*lam**6*abs(prod(z-a for a in roots))**2
        p = wave(C,[z])
        other.append(dict(case="one",probe=str(z),paths=p,formula=exact,error=abs(p-exact)))
    # Held-out three signal modes with complex coefficients and mixed total numbers.
    F = np.array([[1,1j,.6,.3],[-.3j,1,.7j,1],[.4j,0,.75,-.5j]],complex)
    H,c = general(F,2)
    V = amplitudes(H,4,2)
    for z in [[0,0,0],[1,-.2j,.8],[.12j,.35-.42j,-.9j]]:
        poly = sum((F@np.array(z+[1]))**2)
        exact = exp(-1-np.vdot(z,z).real)*factorial(4)*c**12*abs(poly)**2
        p = wave(V,z)
        other.append(dict(case="three",probe=str(z),paths=p,formula=exact,error=abs(p-exact)))
    assert max(r["error"] for r in other)<1e-9
    save("rays-extra",other)
    # Qubit swap restricted to occupations 0 and 1 per mode.
    W = np.eye(4)[[0,2,1,3]]/2
    u = np.array([0,1,-1,0])/sqrt(2)
    assert abs(np.trace(W)-1)<1e-12 and abs(np.trace(W@W)-1)<1e-12
    assert abs(u@W@u+.5)<1e-12
    block = []
    for z in [0,1,.37+.81j]:
        for w in [0,1,-.27j]:
            y = np.kron([1,z],[1,w])*exp(-.5*(abs(z)**2+abs(w)**2))
            p = np.vdot(y,W@y).real
            assert p>=-1e-12
            block.append(dict(z=str(z),w=str(w),wave=p,antisymmetric=u@W@u))
    save("rays-swap",block)
    delta = data[1]['paths']-data[2]['paths']
    bias = .0001
    L = ceil(log(100)/(delta/2-2*bias)**2)
    save("rays-test",[dict(in_phase=data[1]['paths'],quarter_turn=data[2]['paths'],
                           equal_rate=data[1]['dephased'],mid_difference=delta/2,
                           bias=bias,per_setting=L,tail=exp(-L*(delta/2-2*bias)**2))])


if __name__=="__main__":
    main()
