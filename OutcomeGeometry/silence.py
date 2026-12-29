"""Three phase-shifted coherent records and vacuum. Equal-efficiency selection and recovery."""
from itertools import combinations
from math import ceil, cos, exp, log, pi, sin, sqrt
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_hermitenorm
from common import save


def labels(A):
    return np.r_[0j,sqrt(A)*np.exp(2j*pi*np.arange(3)/3)]


def number_vectors(z, N):
    # Columns are the actual photon amplitudes of four coherent pointers.
    v = np.empty((N,len(z)),complex)
    v[0] = np.exp(-abs(z)**2/2)
    for n in range(1,N):
        v[n] = v[n-1]*z/sqrt(n)
    return v


def overlap(z):
    return np.exp(z.conj()[:,None]*z-(abs(z[:,None])**2+abs(z)**2)/2)


def angles(A):
    return exp(-A/2),exp(-1.5*A)*cos(sqrt(3)*A/2),exp(-1.5*A)*sin(sqrt(3)*A/2)


def limits(a,x,y):
    d = a-x
    c0 = max(sqrt(x*x+3*a*a)-x, x+sqrt(3)*abs(y))
    c1 = a+(d*d+y*y)/(2*d) if d else a
    return c0,c1,max(c0,c1)


def phase_rows(a,x,y,c):
    # Each row encodes one fine-grained field measurement and its diagonal phase action.
    if a==x:
        return np.ones((1,4),complex)
    k = np.clip((a-x)/(c-a)-1,-.5,1)
    theta = np.arccos(k)
    r = (1+2*k)/3
    q = (c-a)/(1-r)
    s = (1-r)*sin(theta)
    f = (1+y/(q*s))/2
    assert -1e-10<=f<=1+1e-10 and q<=c+1e-10
    rows = [sqrt(max(0,c-q))*np.ones(4,complex)]
    for sign,weight in ((1,f),(-1,1-f)):
        w = q*max(0,weight)/3
        z = np.exp(1j*sign*theta*np.arange(-1,2))
        for i in range(3):
            rows.append(sqrt(w)*np.r_[1,np.roll(z,i)])
    return np.array(rows)


def witness_wave(V):
    # Actual propagation through a two-port analyzer, no extracted Gram entries.
    return np.mean([.25*np.sum(abs(V[:,j]+phase*V[:,k])**2)
                    for j,k,phase in [(0,1,1),(0,2,1),(0,3,1),
                                      (1,2,-1j),(2,3,-1j),(3,1,-1j)]])


def independent(C):
    # McBee, Hexagon Eq. 2, interior points only. Return signed slack.
    sub = np.array([np.delete(np.delete(C,k,0),k,1) for k in range(4)])
    d = np.linalg.det(sub).real
    assert min(d)>0
    O = sum((-1)**k*(M[0,1]*M[1,2]*M[2,0]).imag for k,M in enumerate(sub))
    return d.sum()**2-2*(d@d)+8*sqrt(d.prod())-4*O*O


def row(A):
    a,x,y = angles(A)
    c0,c1,c = limits(a,x,y)
    K = overlap(labels(A))
    assert abs(1-c0-np.linalg.eigvalsh(K)[0])<1e-12
    P = phase_rows(a,x,y,c)
    assert np.max(abs(P.conj().T@P-(K+(c-1)*np.eye(4))))<1e-10
    return dict(A=A,spoke=a,ring_real=x,ring_imag=y,ordinary_failure=c0,phase_bound=c1,
                required_silent=c,report_only=max(0.,1-c0),recoverable=int(c<=1+1e-13),
                report_and_recover=max(0.,1-c) if c<=1+1e-13 else "",
                old_cut=a+y,plus_rate=.5+(a+y)/4)


def check(A,rng):
    a,x,y = angles(A)
    c0,c1,c = limits(a,x,y)
    z = labels(A)
    V = number_vectors(z,96)
    K = V.conj().T@V
    assert abs(witness_wave(V)-(.5+(a+y)/4))<1e-12
    csolve = 1-np.linalg.svd(V,compute_uv=False)[-1]**2
    assert abs(csolve-c0)<1e-12
    # Change the origin in the wave plane. Undo the resulting input phases.
    shift = .5+.7j
    S = number_vectors(z+shift,96)
    h = np.exp(1j*(shift.conjugate()*z).imag)
    assert np.max(abs((h[:,None]*(S.conj().T@S))*h.conj()-K))<1e-10
    if c>1:
        return []
    P = phase_rows(a,x,y,c)
    B = np.vstack([sqrt(max(0,1-c))*np.eye(4),P])
    # Physical readout on the field's occupied subspace via a numerical isometry.
    Q,D,U = np.linalg.svd(V,full_matrices=False)
    rank = int(sum(D>1e-12))
    Q,T = Q[:,:rank],D[:rank,None]*U[:rank]
    R = B@np.linalg.pinv(T)
    assert np.max(abs(R.conj().T@R-np.eye(rank)))<1e-10
    M = R@Q.conj().T@V
    assert np.max(abs(B-M))<1e-10
    for _ in range(32):
        psi = rng.standard_normal(4)+1j*rng.standard_normal(4)
        psi /= np.linalg.norm(psi)
        v = M*psi
        restored = v[4:]*np.exp(-1j*np.angle(M[4:]))
        assert abs(np.sum(abs(restored@psi.conj())**2)-c)<1e-10
        assert np.max(abs(abs(v[:4])**2-(1-c)*np.diag(abs(psi)**2)))<1e-10
    return [dict(A=A,flag=i,mass=float(abs(u[0])**2),
                 **{f"phase{j}":float(np.angle(v)) for j,v in enumerate(u)})
            for i,u in enumerate(P) if abs(u[0])>1e-7]


def controls(rng):
    G = np.exp(2j*pi*np.outer(np.arange(3),np.arange(3))/3)
    compare = []
    for A in (.1,.25,.5,.6,1.,2.,4.):
        # Ring alone. Read a Fourier message on failures.
        ring = overlap(labels(A)[1:])
        lam = np.diag(G.conj().T@ring@G).real/3
        L = lam.min()*np.eye(3)+(G*((lam-lam.min())/3))@G.conj().T
        # Pointer points on one straight line. Blind recovery via a common Gaussian phase.
        z = np.linspace(-sqrt(A),sqrt(A),4)
        nodes,w = roots_hermitenorm(96)
        V = np.exp(1j*np.outer(nodes,z))
        err = np.max(abs(V.conj().T@(V*w[:,None])/sqrt(2*pi)-overlap(z)))
        assert max(err,np.max(abs(L-ring)))<1e-10
        compare.append(dict(A=A,triangle_common_success=lam.min(),ring_error=np.max(abs(L-ring)),
                            line_blind_error=err))
    save("silence-controls",compare)
    hunt = []
    # Branch-free search over independent phases and all three cyclic differences.
    V = np.exp(2j*pi*rng.uniform(size=(100000,3)))
    a = V.mean(axis=1).real
    b = (V.conj()*np.roll(V,-1,axis=1)).mean(axis=1)
    for t in (-sqrt(3),-1.,-.3,0.,.3,1.,sqrt(3),angles(.5)[2]/(angles(.5)[0]-angles(.5)[1])):
        value = (3-t*t)*a/2+(t*t-1)*b.real/2+t*b.imag
        theta = 2*np.arctan(t)
        v = np.exp(1j*theta*np.arange(-1,2))
        mu = np.mean(v.conj()*np.roll(v,-1))
        contact = (3-t*t)*v.mean().real/2+(t*t-1)*mu.real/2+t*mu.imag
        assert max(value)<1+1e-12 and abs(contact-1)<1e-12
        hunt.append(dict(t=t,sampled=len(a),largest=max(value),equality=contact))
    save("silence-search",hunt)


def main():
    rng = np.random.default_rng(350011)
    chosen = (0,.1,.25,.5,.55,.6,.75,1.,2.,4.,8.)
    data = [row(A) for A in chosen]
    save("silence-data",data)
    save("silence-curve",[row(float(A)) for A in np.arange(0,2401)/1000])
    save("silence-reader",[r for A in chosen for r in check(A,rng)])
    conv = []
    for A in (.25,.5,.6,1,4,8):
        z = labels(A)
        for N in (4,8,12,24,48,96):
            V = number_vectors(z,N)
            gram = V.conj().T@V
            conv.append(dict(A=A,levels=N,max_entry_error=np.max(abs(gram-overlap(z))),
                             least_eigenvalue=np.linalg.eigvalsh(gram)[0],
                             plus=witness_wave(V)))
    save("silence-grid",conv)
    save("silence-crossings",[dict(condition=name,low=lo,high=hi,root=brentq(f,lo,hi)) for name,lo,hi,f in [
        ("old_cut_one",.25,.5,lambda A: row(A)['old_cut']-1),
        ("recoverable",.5,.6,lambda A: row(A)['required_silent']-1),
        ("meet_reporting_limit",.6,.75,lambda A: row(A)['phase_bound']-row(A)['ordinary_failure'])]])
    compare = []
    for A in (.05,.1,.25,.5,.55,.6,.65,.75,1.,2.,4.):
        end = row(A)
        K = overlap(labels(A))
        c0 = end['ordinary_failure']
        for f in (.01,.1,.25,.5,.75,.9,.99,1.):
            c = c0+(1-c0)*f
            slack = independent(np.eye(4)+(K-np.eye(4))/c)
            assert (slack>=0)==(c>=end['required_silent'])
            compare.append(dict(A=A,silence=c,construction_margin=c-end['required_silent'],
                                minor_slack=slack))
    save("silence-independent",compare)
    controls(rng)
    gap = row(.25)['plus_rate']-.75
    save("silence-test",[dict(A=.25,ceiling=.75,expected=.75+gap,gap=gap,midpoint=.75+gap/2,
                              risk=.01,bias=.001,trials=ceil(log(100)/(2*(gap/2-.001)**2)))])


if __name__=="__main__":
    main()
