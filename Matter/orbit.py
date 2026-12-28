"""Note 25B. Pure probe tests, one-orbit comparisons and spectral checks."""
from math import exp, pi
import numpy as np
from scipy.linalg import expm, eigh
from scipy.special import roots_legendre
from scipy.stats import poisson, unitary_group
from free import save

TOL = 1e-9
SEED = 250002


def weights(lam, dim):
    p = poisson.pmf(np.arange(dim), lam)
    return p / p.sum()


def coefficient(p, step=1):
    x, y = p[:-step], p[step:]
    return np.sum(2*x*y/(x+y))


def probes(V, p, points):
    z = np.arange(len(p))
    inputs = np.sqrt(p)[:,None]*np.exp(-2j*pi*np.outer(z, np.arange(points))/points)
    amplitudes = (inputs.conj()*(V@inputs)).sum(axis=0)
    return 1-np.mean(abs(amplitudes)**2)


def diagonal(V, p):
    M = np.sqrt(p[:,None]*p[None,:])*V
    spectrum = np.array([np.trace(M, offset=j) for j in range(1-len(p),len(p))])
    return 1-np.sum(abs(spectrum)**2), 1-abs(np.trace(M))**2


def extremal(p):
    a, b = p[:-1], p[1:]
    r = 2*np.sqrt(a*b)/(a+b)
    return np.diag(r, 1)+np.diag(r, -1)


def circle():
    rng = np.random.default_rng(SEED)
    tests, samples, refine, broken = [], [], [], []
    for lam in (.5, 2., 8.):
        for dim in (8, 16, 32, 64, 96):
            p = weights(lam, dim)
            n = np.arange(dim)
            C = np.array([coefficient(p,j) for j in range(1,dim)])
            gap = 1-C[0]
            assert max(np.diff(C)) < TOL and gap > 0
            for eps in (.2,.02,.002):
                V = expm(-1j*eps*extremal(p))
                d, f = diagonal(V,p)
                ratio = f/d
                tests.append(dict(mean=lam,dim=dim,angle=eps,poisson_tail=poisson.sf(dim-1,lam),
                                  gap=gap,constant=1/gap,mean_error=d,weighted_error=f,
                                  ratio=ratio,relative_deficit=1-gap*ratio))
                assert f <= d/gap+TOL and abs(probes(V,p,256)-d) < TOL
                if eps == .002:
                    assert abs(1-gap*ratio) < 1e-4
            if dim in (8,16,32):
                for sample in range(24):
                    v = unitary_group.rvs(dim, random_state=rng)
                    d, f = diagonal(v,p)
                    err = abs(probes(v,p,256)-d)
                    samples.append(dict(mean=lam,dim=dim,trial=sample,mean_error=d,
                                        weighted_error=f,bound=d/gap,quadrature_error=err))
                    assert err < TOL and f <= d/gap+TOL
            cases = {"kerr":np.diag(np.exp(-.2j*n*(n-1))),
                     "near_sharp":expm(-.2j*extremal(p)),
                     "swap_ends":np.eye(dim)[::-1]}
            if dim>12:
                cases["flip12"] = np.diag(np.where(n==12,-1.,1.))
            for label, v in cases.items():
                d, f = diagonal(v,p)
                assert f <= d/gap+TOL
                for count in (4,8,16,32,64,128,256):
                    estimate = probes(v,p,count)
                    refine.append(dict(mean=lam,dim=dim,variant=label,angles=count,estimate=estimate,
                                       exact=d,weighted_error=f,error=abs(estimate-d)))
                    if count==256:
                        assert abs(estimate-d)<TOL
        for eta in (.9,.99,.999):
            z = 1-np.sqrt(eta)
            d = -np.expm1(-lam*z*z)
            f = -np.expm1(-2*lam*z)
            broken.append(dict(mean=lam,transmission=eta,probe_error=d,weighted_error=f,
                               invalid_bound=d/gap,violates=int(f>d/gap)))
            if eta==.999:
                assert f > d/gap
    save("orbit-sharp",tests)
    save("orbit-random",samples)
    save("orbit-grid",refine)
    save("orbit-loss",broken)


def hamiltonian(variant, n):
    H = np.diag(n.astype(float))
    if variant == "half":
        H += np.eye(len(n))*.5
    elif variant == "kerr":
        H += np.diag(.002*n*(n-1))
    elif variant == "high":
        H[12,12] += .5
    elif variant == "mix":
        H[1,3] = H[3,1] = .03
    elif variant == "alias":
        H[2,2] += 16.
    else:
        raise ValueError(variant)
    return H


def modes(H, p):
    """Frequencies in the echo of the one input and the trace of the relative unitary."""
    E,Y = eigh(H)
    delta = E[None,:] - np.arange(len(p))[:,None]
    trace = p[:,None]*abs(Y)**2
    amp = np.sqrt(p)[:,None]*Y*(Y.conj().T@np.sqrt(p))[None,:]
    keep = (trace>0) | (abs(amp)>0)
    return delta[keep], trace[keep], amp[keep], E, Y


def uniform_factor(delta, length):
    a = delta*length/2
    return np.sinc(a/pi)*np.exp(-1j*a)


def exact(delta, trace, amp):
    D = delta[:,None]-delta[None,:]
    phase, lag = uniform_factor(D,2*pi), uniform_factor(D,8*pi)
    q = 1-np.real(np.sum(np.outer(amp,amp.conj())*phase*(1+lag)/2))
    w = 1-np.real(np.sum(np.outer(trace,trace)*lag))
    far = np.sum(np.outer(trace,trace)[abs(D)>=.125])
    return q,w,far


def nodes(n, length):
    u,w = roots_legendre(n)
    return (u+1)*length/2,w/2


def integrate(H,p,steps):
    """Independent time quadrature of evolved packets and direct dense lag matrices."""
    n = np.arange(len(p))
    E,Y = eigh(H)
    base = np.sqrt(p)
    initial = Y.conj().T@base
    t,wt = nodes(steps,2*pi)
    lag,ws = nodes(4*steps,8*pi)

    def miss(x):
        psi = Y@(np.exp(-1j*np.outer(E,x))*initial[:,None])
        target = np.exp(-1j*np.outer(n,x))*base[:,None]
        return 1-abs(np.sum(target.conj()*psi,axis=0))**2
    q = .5*(wt@miss(t)+wt@miss((t[:,None]+lag).ravel()).reshape(steps,-1)@ws)
    trace, err = [], []
    for u in lag:
        V = np.exp(1j*n*u)[:,None]*((Y*np.exp(-1j*E*u))@Y.conj().T)
        trace.append(1-abs(p@np.diag(V))**2)
        err.append(np.max(abs(V.conj().T@V-np.eye(len(n)))))
    return q,ws@trace,max(err)


def trajectory(H, p, variant):
    """Direct matrix exponential, mode overlap and displaced number witness."""
    n = np.arange(len(p))
    a = np.diag(np.sqrt(n[1:]),1)
    rows = []
    for i,t in enumerate(np.arange(257)*(2*pi/256)):
        evolved = expm(-1j*H*t)@np.sqrt(p)
        target = np.exp(-1j*n*t)*np.sqrt(p)
        z = np.sqrt(2)*np.exp(-1j*t)
        miss = 1-abs(np.vdot(target,evolved))**2
        witness = np.linalg.norm(a@evolved-z*evolved)**2
        centroid = np.vdot(evolved,a@evolved)
        assert miss <= witness + TOL
        rows.append(dict(variant=variant,t=t,regular=int(i%16==0),
                         real=centroid.real,imag=centroid.imag,miss=miss,
                         witness=witness,power_error=abs(np.linalg.norm(evolved)**2-1)))
    return rows


def run():
    gap = 1-coefficient(weights(2,96))
    fac = 1-1/pi
    data, checks, images, bands = [], [], [], []
    for case in ("half","kerr","high","mix","alias"):
        for dim in (16,24,40):
            n = np.arange(dim)
            p = weights(2,dim)
            H = hamiltonian(case,n)
            delta,trace,amp,E,Y = modes(H,p)
            q,w,far = exact(delta,trace,amp)
            row = dict(variant=case,dim=dim,tail=poisson.sf(dim-1,2),q=q,
                       trace_error=w,trace_bound=4*q/(1-coefficient(p)),pair_tail=far,
                       tail_bound=4*q/((1-coefficient(p))*fac))
            data.append(row)
            assert w <= row["trace_bound"]+TOL and far <= w/fac+TOL
            if dim!=40:
                continue
            times = trajectory(H,p,case)
            images.extend(times)
            if case=="alias":
                assert max(r["miss"] for r in times if r["regular"]) < TOL
                assert max(r["miss"] for r in times) > .5
            for j in range(0,257,5):
                t=times[j]["t"]
                overlap = abs(amp@np.exp(-1j*t*delta))**2
                assert abs(overlap+times[j]["miss"]-1)<TOL
            for steps in (8,16,32,64,128):
                estimate,wt,norm = integrate(H,p,steps)
                checks.append(dict(variant=case,phase_nodes=steps,lag_nodes=4*steps,
                                   q=estimate,error=abs(q-estimate),trace_error=abs(w-wt),
                                   unitarity=norm))
            assert max(abs(q-estimate),abs(w-wt),norm) < TOL
    upper = -np.expm1(np.log(.05)/100000) + 1e-5
    budget = 4*upper/(gap*fac)
    for n,pn in enumerate(weights(2,96)[:16]):
        bands.append(dict(mode=n,weight=pn,gap=gap,q_upper=upper,total_outside=budget,
                          guaranteed=max(0,1-budget/pn)))
    save("orbit-time",data)
    save("orbit-accuracy",checks)
    save("orbit-path",images)
    save("orbit-bands",bands)
    print("Gap and conditional outside budget", gap,budget)
    print("Largest power error",max(r["power_error"] for r in images))


if __name__ == "__main__":
    circle()
    run()
