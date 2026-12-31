"""31H. Stationary readout of a work shift. No imported clock predictions."""
import numpy as np
from scipy.stats import binom
from common import save

D = 200
PI = np.pi
TICKS = np.arange(1, 100)


def exchange(n):
    # Arrangement A has zero excess lab energy in this sector, B has n.
    # Energies in units epsilon E_*/200. n can be fractional.
    a, b = np.indices((2, D+1)).reshape(2, -1)
    energy = a*n+b
    perm = np.arange(len(b))
    if n > 0:
        for z in range(D+1):
            dest = np.where((a == 1) & (energy == z))[0]
            if len(dest):
                perm[z], perm[dest[0]] = dest[0], z
    assert np.array_equal(perm[perm], np.arange(len(b)))
    assert np.array_equal(energy[perm], energy)
    return energy, b, perm


def propagate(n, start=D, variant="linear", wait=0., ticks=TICKS):
    energy, work, p = exchange(n)
    seed = np.eye(len(p))[start]
    left, right = seed, seed[p]
    free = np.exp(-1j*wait*PI*energy/D)
    slope = PI*ticks/D
    angle = work-D
    if variant == "blank":
        angle = np.zeros(len(p))
    if variant == "curved":
        angle = angle + .001*angle**2
    reader = np.exp(1j*np.outer(slope, angle))
    arm0 = reader*(free*left)
    arm1 = (reader*(free*right))[:, p]
    # An environment copies the store index before undo for 'mark'.
    distinct = variant == "mark" and work[p[start]] != work[start]
    inner = np.sum(arm0.conj()*arm1, axis=1)
    minus = np.sum(abs(arm0-arm1)**2, axis=1)/4
    if distinct:
        inner, minus = np.zeros_like(inner), np.full_like(minus, .5)
    restored = np.max(np.sum(abs(arm1[:, work != start])**2, axis=1))
    assert restored < 1e-9
    return minus, inner, int(work[p[start]])


def grid():
    rows, timings = [], []
    weights = np.sin(TICKS*PI/100)
    weights /= weights.sum()
    for n in range(D+1):
        x, w, level = propagate(n)
        theory = np.exp(-1j*PI*TICKS*n/D)
        err = max(np.max(abs(w-theory)), np.max(abs(x-(1-theory.real)/2)))
        assert err < 1e-9
        rows.append(dict(n=n, relative_energy=1-n/D, level=level, error=err,
                         p67=x[66], mean_alarm=weights@x))
    save("plate-data", rows)
    for n in (0, 1, 3, 97, 199, 200):
        x, w, _ = propagate(n)
        # Independent energy-tag calculation: the readout is diagonal.
        energy, work, perm = exchange(n)
        a, b = D, perm[D]
        lam = PI*np.arange(100)/D
        free = np.exp(-1j*np.outer(lam, energy[[a, b]]))
        out = np.exp(1j*PI*np.outer(TICKS, work[[a,b]])/D)
        diff = free[:,0,None]*out[None,:,0]-free[:,1,None]*out[None,:,1]
        assert np.max(abs(abs(diff/2)**2-x)) < 1e-9
        for t in range(100):
            z, y, _ = propagate(n, wait=t, ticks=np.array([67]))
            assert abs(y[0]-w[66]) < 1e-9
            if n == 3:
                ext = np.diag(np.exp(-1j*lam[t]*np.array([0,n])))
                v = np.array([1,0])
                swap = np.array([[0,1],[1,0]])
                external = np.linalg.norm(ext@v-swap@ext@swap@v)**2/4
                timings.append(dict(wait=t, stationary=z[0], external=external,
                                    matched_label=x[t-1] if t else 0.))
    save("plate-time", timings)
    tests = []
    for n in (0, 1, 3, 3.5, 97, 199, 200):
        for variant, start in (("linear",D), ("blank",D), ("mark",D),
                               ("curved",D), ("linear",D-2), ("linear",2)):
            z, w, level = propagate(n, start, variant)
            tests.append(dict(n=n, variant=variant, start=start, during=level,
                              p67=z[66], real67=w[66].real, imag67=w[66].imag,
                              mean_alarm=weights@z, max_diff=np.max(abs(
                                  w-np.exp(-1j*PI*TICKS*n/D)))))
    save("plate-controls", tests)

def reuse_and_coherence():
    # Keep the work register as a tensor axis throughout the repeated readout.
    gaps = [0,1,3,97,199]
    pm = np.array([exchange(n)[2] for n in gaps])
    k = len(gaps)
    work = np.tile(np.arange(D+1), 2)
    norm = np.array([1+1j, -1j, -2, 1, -1-2j])
    norm = norm/np.linalg.norm(norm)
    rows = []
    for j in (1, 17, 50, 67, 99):
        arr = norm[:,None]*np.eye(len(work))[D]
        ref = arr.copy()
        # Consecutive + port records on one coherent input. Preserve the
        # unnormalized state to keep the absolute path probability.
        for count in range(1, 4):
            shifted = np.take_along_axis(arr, pm, axis=1)
            phase = np.exp(1j*PI*j*(work-D)/D)
            plus = (phase*arr+np.take_along_axis(phase*shifted, pm, axis=1))/2
            precision = np.linalg.norm(plus[:,work != D])
            ref = ref*((1+np.exp(-1j*PI*j*np.array(gaps)/D))/2)[:,None]
            err = np.linalg.norm(plus-ref)
            assert max(precision, err) < 1e-9
            rows.append(dict(tick=j, consecutive_plus=count, probability=np.linalg.norm(plus)**2,
                             store_leakage_norm=precision, vector_error=err))
            arr = plus
    save("plate-reuse", rows)


def dephasing():
    # Density operator on two arrangement tags and two occupied work levels
    # just before joint readout. Trace out each side, then undo and analyze.
    a, b = np.eye(4)[[0,3]]
    v = (a+b)/np.sqrt(2)
    rho, mix = np.outer(v,v), (np.outer(a,a)+np.outer(b,b))/2
    diff = (rho-mix).reshape(2,2,2,2)
    assert np.linalg.norm(np.trace(diff,axis1=0,axis2=2)) < 1e-9
    assert np.linalg.norm(np.trace(diff,axis1=1,axis2=3)) < 1e-9
    port = (a-b)/np.sqrt(2)
    rows = []
    for visibility in (0., .2, .5, .8, 1.):
        state = (1-visibility)*mix+visibility*rho
        y = []
        for j in range(401):
            phase = np.kron(np.eye(2),np.diag([1,np.exp(-1j*j*3*PI/D)]))
            y.append((port@phase@state@phase.conj().T@port).real)
        assert abs(max(y)-min(y)-visibility) < 1e-9
        rows.append(dict(visibility=visibility, p67=y[67], minimum=min(y), maximum=max(y)))
    save("plate-visibility", rows)


def refinement():
    # Compose midpoint (Cayley) phase updates, independent of the exponential.
    angles = -PI*np.outer(TICKS, np.arange(D+1))/D
    rows = []
    for steps in (2**14, 2**18, 2**22):
        a = .5j*angles/steps
        z = (1+a)/(1-a)
        for _ in range(steps.bit_length()-1):
            z = z*z
        error = np.max(abs(z-np.exp(1j*angles)))
        rows.append(dict(steps=steps, max_error=error))
    assert error < 1e-6
    save("plate-refine", rows)


def trials():
    reader = propagate(3)[0][66]
    rows = []
    for n, seed in ((128,3108001), (512,3108002)):
        rng = np.random.default_rng(seed)
        for case, a, b in (("zero_wait", reader, 0.), ("adverse", reader-.05, .05),
                           ("null_example", .55, .45)):
            x, y = rng.binomial(n, [a, b])
            bound = np.exp(-n*(a-b-.5)**2)
            assert bound < .01
            for u, p in ((x,a), (y,b)):
                assert min(binom.cdf(u,n,p),binom.sf(u-1,n,p)) >= .01/24
            rows.append(dict(n=n,seed=seed,case=case,reader=a,external=b,
                             reader_alarms=int(x),external_alarms=int(y),
                             contrast=(x-y)/n,error_bound=bound))
    save("plate-test", rows)


if __name__ == "__main__":
    grid()
    reuse_and_coherence()
    dephasing()
    refinement()
    trials()
