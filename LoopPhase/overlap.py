"""29L. Overlapping time pairs, exact scaling, bounded error and a two-wave readout."""
from math import pi
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from common import save
from null_cost import gate
from reverse import outer, ket
from scipy.stats import unitary_group

TOL,SEED = 1.e-9,2912121
SIZES = (3,4,5,6,8,12,16,32)


def spectrum(n):
    # Equal values for plus/minus frequency partners.
    j = np.arange(n)
    return np.cos(2*pi*np.minimum(j,n-j)/n)


def fill(n,total):
    vals = spectrum(n)
    p = np.zeros(n)
    for x in np.unique(vals)[::-1]:
        indices = (vals==x)
        p[indices] = np.clip(total/indices.sum(),0.,1.)
        total -= p[indices].sum()
    basis = np.fft.fft(np.eye(n),norm="ortho")
    B = (basis*p)@basis.conj().T
    assert np.max(abs(B.imag))<TOL
    return B.real


def top(n,eps):
    # Explicit fractional filling of cosine modes at a required contrast.
    goal = 1-2*eps
    surplus = 0.
    for k,x in enumerate(sorted(spectrum(n),reverse=True)):
        if x<goal and surplus<goal-x:
            return k+surplus/(goal-x)
        surplus += x-goal
    return float(n)


def trade():
    rows = []
    for n in (*SIZES,64,128):
        # Independent method uses the real-space cycle and an LP in its eigenbasis.
        shift = np.roll(np.eye(n),1,axis=0)
        A = (shift+shift.T)/2
        vals = np.linalg.eigvalsh(A)
        for eps in (0.,.0001,.001,.005,.01,.02,.05,.1,.125,.2,.25,.35,.5):
            total = top(n,eps)
            result = linprog(-np.ones(n),A_ub=[1-2*eps-vals],b_ub=[0.],
                             bounds=(0.,1.),method="highs",
                             options={"primal_feasibility_tolerance":1.e-10,
                                      "dual_feasibility_tolerance":1.e-10})
            assert result.success and abs(result.fun+total)<TOL
            B = fill(n,total)
            s = total/n
            assert np.max(abs(np.diag(B)-s))<TOL
            edge = B[np.arange(n),np.arange(n)-1]
            assert np.max(abs((1-edge/s)/2-eps))<TOL
            assert np.linalg.eigvalsh(B).min()>-TOL and np.linalg.eigvalsh(B).max()<=1+TOL
            rows.append(dict(n=n,tolerance=eps,basis=s,scale=n/s,
                             wire=s/n,unscaled_difference=edge.mean(),
                             opposite=B[0,n//2]/s,lp_error=abs(result.fun+total)))
    save("overlap-data",rows)


def matched(n):
    return np.arange(n)*(n+1)


def ensembles(n,phases,edges):
    # Two separately prepared waves. The second has the conjugate phase and a sign bit.
    sums = [np.zeros((n*n,n*n),complex) for _ in range(2)]
    I = np.eye(n)
    for i in edges:
        j = (i+1)%n
        for z in phases:
            v = (I[i]+z*I[j])/np.sqrt(2)
            for k,sign in enumerate((1,-1)):
                u = (I[i]+sign*np.conj(z)*I[j])/np.sqrt(2)
                sums[k] += outer(np.kron(v,u))/(len(phases)*len(edges))
    assert max(abs(np.trace(S)-1) for S in sums)<TOL
    return sums


def probes():
    rows = []
    phases = (1.,1j,-1.,-1j)
    for n in SIZES[:6]:
        for tag,phase,edges in (("unmarked",phases,range(n)),("marked",phases,[0]),
                                ("real_only",(1.,-1.),range(n)),("fixed",(1.,),range(n))):
            plus,minus = ensembles(n,phase,edges)
            D = plus-minus
            eigen = np.linalg.eigvalsh(D)
            p = .5+sum(abs(eigen))/4
            diagonal = .5+sum(abs(np.diag(D)))/4
            expected = .5+.5*np.maximum(spectrum(n),0.).mean()
            if tag=="unmarked":
                assert abs(p-expected)<TOL
            if tag=="marked":
                assert abs(p-.75)<TOL
            F = np.zeros_like(D)
            F[np.ix_(matched(n),matched(n))] = fill(n,float(np.count_nonzero(spectrum(n)>TOL)))
            prob = .5+.5*np.trace(F@D).real
            if tag=="unmarked":
                assert abs(prob-p)<TOL
            assert abs(diagonal-.5)<TOL
            F[np.ix_(matched(n),matched(n))] = fill(n,n/2)
            half = .5+.5*np.trace(F@D).real
            rows.append(dict(n=n,protocol=tag,best=p,cycle=prob,bin_only=diagonal,half=half))
    save("overlap-sign",rows)
    rates = [r["best"] for r in rows if r["n"]==8]
    g = gate("pair_known",rates[0]+.002,rates[1]-.002,.01,.95,.002)
    save("overlap-cost",[g])
    rng = np.random.default_rng(SEED+1)
    batches = []
    for model,p in zip(("unmarked","marked"),rates):
        samples = rng.binomial(g["launches"],p,20000)
        batches.append(dict(device=model,batches=len(samples),launches=g["launches"],
                            mean=np.mean(samples/g["launches"]),reject=np.mean(samples>=g["cutoff"])))
    save("overlap-trials",batches)


def controls():
    rows = []
    for n in SIZES:
        for topology,cuts in (("cycle",[]),("path",[n-1]),("two",[n-1,n//2-1]),
                              ("pairs",list(range(1,n,2))+[n-1])):
            A = np.roll(np.eye(n),1,axis=1)
            A[cuts,:] = 0
            num,parts = connected_components(csr_matrix(A),directed=False)
            X = (parts[:,None]==parts).astype(float)
            peak = np.linalg.eigvalsh(X)[-1]
            assert abs(peak-max(np.bincount(parts)))<TOL
            rows.append(dict(n=n,case=topology,components=num,scale=n*peak,
                             loss_at_wrap=(1-X[0,-1])/2))
    save("overlap-links",rows)


def distant():
    rows = []
    for n in (4,6,8,12,16,32,64,128):
        freq = np.arange(n)
        angular = 2*pi*freq/n
        limit = np.sin(pi/n)**2
        for eps in (0.,.0001,.001,.005,.01,.02,.05,.1,.25,.5,limit/2,limit):
            out = linprog((-1.)**freq,A_ub=[-np.cos(angular)],b_ub=[2*eps-1],
                          A_eq=[np.ones(n)],b_eq=[1],bounds=(0.,1.),method="highs")
            f = min(1.,eps/limit)
            vectors = np.c_[np.sqrt(1-f)*np.ones(n),np.sqrt(f)*np.cos(angular),
                            np.sqrt(f)*np.sin(angular)]
            G = vectors@vectors.T
            i = np.arange(n)
            near = (1-G[i,i-1])/2
            far = (1-G[i,i-n//2])/2
            assert out.success and abs(out.fun-(1-2*f))<TOL
            assert near.max()<=eps+TOL and max(abs(far-f))<TOL
            rows.append(dict(n=n,budget=eps,near=near.mean(),far=far.mean(),
                             opposite=out.fun,flip=limit))
    save("overlap-distant",rows)


def evolution():
    # Contract an actual joint state, with an unread degree of freedom.
    rng = np.random.default_rng(SEED)
    rows = []
    for n in (3,5,8):
        for eps in (0.,.001,.075,.25,.5):
            B = fill(n,top(n,eps))
            s = B[0,0]
            F = np.zeros((n*n,n*n),complex)
            F[np.ix_(matched(n),matched(n))] = B
            for case in range(6):
                K = unitary_group.rvs(2*n,random_state=rng)[:,:n].reshape(2,n,n)
                i = case%n
                v = np.zeros(n,complex)
                v[[i,i-1]] = ket(2,rng)
                rho = outer(v)
                omega = sum(outer(k.T.ravel()) for k in K)/n
                joint = np.kron(omega,rho)
                post = (np.kron(np.eye(n),F)@joint).reshape(n,n*n,n,n*n)
                output = np.trace(post,axis1=1,axis2=3)*n/s
                expected = sum(k.T@(rho*B/s)@k.conj() for k in K)
                difference = np.max(abs(output-expected))
                assert difference<TOL
                err = np.linalg.norm(rho*B/s-rho,ord="nuc")/2
                assert err<eps+TOL
                rows.append(dict(n=n,tolerance=eps,case=case,trace_distance=err,
                                 matrix_error=difference))
    save("overlap-gates",rows)


if __name__=="__main__":
    trade()
    probes()
    controls()
    distant()
    evolution()
