"""31O. Independent Compton amplitudes, completion, dilation, and rank certification."""
import numpy as np
from numpy.linalg import eigh, eigvalsh, norm
from scipy.linalg import null_space
from scipy.stats import binom
from common import save
from cone import amplitudes

I = np.eye(2)
X = np.array([[0.,1.],[1.,0.]])
Y = np.array([[0.,-1j],[1j,0.]])
Z = np.diag([1.,-1.])
probes = [(I+u)/2 for u in (Z,-Z,X,Y)]
dual = [(I+Z-X-Y)/2, (I-Z-X-Y)/2, X, Y]
ids = "01PR"
labels = [j+i for j in ids for i in ids]
# Output first, then input. The reader sees unconditional probabilities.
effects = np.array([np.kron(f,e.T) for f in probes for e in probes])
inverses = np.array([np.kron(f,e.T) for f in dual for e in dual])


def reading(J):
    return np.einsum("kij,ji->k",effects,J).real


def recover(t):
    return np.einsum("k,kij->ij",t,inverses)


def law(x, degrees):
    z = np.cos(np.deg2rad(degrees))
    v = x*(1-z)
    h = v*v/(4*(1+v))
    return np.array([[1+h,0,0,z*(1+h)], [0,h,-z*h,0],
                     [0,-z*h,h,0], [z*(1+h),0,0,z*z+h]])


def spin(x, degrees):
    t = np.deg2rad(degrees)
    a,b = np.cos(t),np.sin(t)
    k = x*np.array([1,0,0,1])
    l = (x/(1+x*(1-a)))*np.array([1,b,0,a])
    s = np.array([0.,0.,1.,0.])
    v = np.array([0.,1.,0.,0.])
    w = np.array([0.,a,0.,-b])
    maps = np.array([[amplitudes(k,l,e,f)[0] for e in (s,v)] for f in (s,w)])
    F = maps.reshape(4,4)/np.sqrt(2)
    return F@F.conj().T


def pair_real(J):
    # The physical operation has two uncoupled real symmetric blocks.
    T = J.astype(complex)
    for i,j in ((0,3),(1,2)):
        y = np.sqrt(max(0.,J[i,i]*J[j,j]-J[i,j]**2))
        T[i,j] += 1j*y
        T[j,i] -= 1j*y
    return T


def compress_back(J):
    # Each block already has real rank one. Combine them into one complex amplitude.
    a = J[:,0]/np.sqrt(J[0,0])
    b = J[:,1]/np.sqrt(J[1,1])
    return np.outer(a+1j*b,a-1j*b)


def dilation(J):
    """Factor success into paths, add a failure port, complete to a unitary."""
    t, Q = eigh(J)
    assert min(t)>-1e-12
    ks = [(np.sqrt(max(0,w))*q).reshape(2,2) for w,q in zip(t,Q.T)]
    S = np.vstack(ks)
    a, B = eigh(I-S.conj().T@S)
    assert min(a) > 0
    F = (B*np.sqrt(a))@B.conj().T
    V = np.vstack([S,F])
    W = np.hstack([V,null_space(V.conj().T)])
    # Apply this device to half a Bell pair, retain the reference and discard path.
    psi = np.kron(W[:,:2],I)@np.eye(2).reshape(4)/np.sqrt(2)
    ok = psi[:-4].reshape(4,4)
    out = ok.T@ok.conj()
    return max(norm(out-J/2), norm(W.conj().T@W-np.eye(len(W))),
               abs(np.trace(J)/2+norm(psi[-4:])**2-1))


def scan():
    rows = []
    for x in (.35,1.,.61,0.):
        for deg in (0,30,90,120,180,73,179.9):
            J = law(x,deg)
            err = norm(spin(x,deg)-J) if x else norm(J-np.outer(J[:,0],J[:,0]))
            z = np.cos(np.deg2rad(deg))
            h = J[1,1]
            exact = h*(1-abs(z))
            full = 1 if h==0 else (2 if deg==180 else 4)
            low = 1 if full<4 else 2
            T = compress_back(J) if deg==180 and h>0 else pair_real(J)
            real_err = norm(T.real-J)
            delta = np.max(abs(reading(T-J)))
            actual = eigvalsh(J)
            scale = .2
            test = dilation(scale*J)
            assert max(err,real_err,test,norm(recover(reading(J))-J),abs(actual[0]-exact))<1e-9
            assert np.count_nonzero(eigvalsh(T)>1e-11)==low
            if full>1:
                assert delta>1e-9
            rows.append(dict(x=x,degrees=deg,held=int(x==.61 or deg in (73,179.9)),
                             full=full,linear=low,smallest=exact,angular_error=err,
                             real_error=real_err,probe_gap=delta,dilation_error=test,
                             **{f"e{i}":v for i,v in enumerate(actual)}))
    save("surface-data",rows)


def remove(J):
    rows = []
    base = reading(J)
    w,Q = eigh(J)
    root = (Q*np.sqrt(w))@Q.conj().T
    inv = (Q/np.sqrt(w))@Q.conj().T
    for j,H in enumerate(inverses):
        D = H if H.trace().real<=0 else -H
        m = min(eigvalsh(inv@D@inv))
        K = root@(np.eye(4)-inv@D@inv/m)@root
        u = eigvalsh(K)
        dif = reading(K)-base
        err = np.max(abs(np.delete(dif,j)))
        assert err<1e-9 and abs(dif[j])>1e-6 and abs(u[0])<1e-9
        assert K.trace().real<=1.
        rows.append(dict(removed=labels[j],original=base[j],other=reading(K)[j],
                         maximum_retained_error=err,other_rank=int(sum(u>1e-9)),
                         minimum=u[0],other_trace=K.trace().real))
    save("surface-remove",rows)


def sampling():
    J = .20*spin(1.,90)
    T = .20*pair_real(law(1.,90))
    factor = sum(norm(d,2) for d in inverses)
    radius = factor*.0005
    fail = 32*np.exp(-2*30_000_000*.0004**2)
    assert radius < .012 < min(eigvalsh(J))-radius and fail<.01
    save("surface-design",[dict(factor=factor,radius=radius,
                                target_min=min(eigvalsh(J)),tail=fail)])
    rows,stats = [],[]
    for seed,n in ((3115001,3_000_000),(3115002,30_000_000)):
        rng = np.random.default_rng(seed)
        for name,A in (("electron",J),("linear_fit",T)):
            p = reading(A)
            assert min(p)>=0 and max(p)<1
            k = rng.binomial(n,p)
            l,h = binom.interval(1-.01/64,n,p)
            assert np.all(l<=k) and np.all(k<=h)
            for lab,a,b,c,d in zip(labels,p,k,l,h):
                rows.append(dict(seed=seed,model=name,output_input=lab,n=n,probability=a,
                                 transmitted=b,other=n-b,low=int(c),high=int(d)))
            B = recover(k/n)
            stats.append(dict(seed=seed,n=n,model=name,error=norm(B-A,2),
                              smallest=min(eigvalsh(B)),largest=max(eigvalsh(B)),
                              reject=int(min(eigvalsh(B))>.012) if n==30_000_000 else ""))
    save("surface-count",rows)
    save("surface-test",stats)
    save("surface-probes",[dict(output_input=lab,electron=a,linear_fit=b,difference=b-a)
                          for lab,a,b in zip(labels,reading(J),reading(T))])
    remove(J)


if __name__=="__main__":
    scan()
    sampling()
