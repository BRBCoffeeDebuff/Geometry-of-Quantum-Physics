"""28D. Two coherent launch registers, full evolution versus a scalar lift."""
from functools import lru_cache
from itertools import product
from math import pi, sin, cos, sqrt, factorial, comb, prod, log, ceil
import numpy as np
from scipy.linalg import expm
from check import save, evolve
from bright import sector, addition, prepare
from urn import amplitudes


@lru_cache(None)
def launch(m, n, area, mode, ratio):
    if ratio==1:
        a, b = amplitudes(m,n,area,mode=="chirp",mode=="shift")
    else:
        assert mode=="resonant"
        x = addition(n,m)
        x[-1] *= ratio
        d = x.shape[2]
        h = np.zeros((d+m*x.shape[1],)*2)
        h[d:,:d] = x.reshape(-1,d)/sqrt(m)
        u = expm(-1j*area*(h+h.T))[:,:d]
        a, b = u[:d],u[d:].reshape(m,-1,d)
    return (a,*b)


def propagate(m, k, rho, first, second, mode, ratio, gamma):
    # All ordered outcomes retained as amplitudes until the final trace.
    paths = []
    for x, a in enumerate(launch(m,k,first,mode,ratio)):
        for y, b in enumerate(launch(m,k+int(x!=0),second,mode,ratio)):
            paths.append(((x!=0)+(y!=0), x!=0, b @ a))
    r = np.zeros((len(paths),)*2, complex)
    for i,(s, early, left) in enumerate(paths):
        for j,(t, other, right) in enumerate(paths):
            if s==t:
                z = 1. if early==other else gamma if early else np.conj(gamma)
                r[i,j] = z*np.trace(left @ rho @ right.conj().T)
    return r


@lru_cache(None)
def scalar(m, n, area, mode):
    scale = sqrt((n+m)/m)
    if mode!="chirp":
        return cos(scale*area), -1j*sin(scale*area)
    def reduced(s):
        link = .4*scale*sin(pi*s)**2
        return np.array([[1.4*(3*s*s-2*s**3)-.7,link],[link,0.]])
    return evolve(reduced, np.array([1.,0.]), area, "RK45", 1.e-12)


def scalar_state(m,k,first,second,mode,gamma):
    f, g = scalar(m,k,first,mode)
    h, j = scalar(m,k,second,mode)
    u, v = scalar(m,k+1,second,mode)
    amp = np.array([f*h, f*j, g*u, g*v])
    tau = np.diag(abs(amp)**2).astype(complex)
    tau[2,1] = gamma*amp[2]*amp[1].conj()
    tau[1,2] = tau[2,1].conj()
    return tau


def direction(m, k, rho, s):
    # Integrate Q(z) |z*><z*|^tensor s independently using Haar moments.
    terms = list(product(range(m),repeat=s))
    out = np.zeros((len(terms),)*2,complex)
    for i, a in enumerate(terms):
        for j, b in enumerate(terms):
            for r, n in enumerate(sector(k,m)):
                left = tuple(u+a.count(h) for h,u in enumerate(n))
                for t, w in enumerate(sector(k,m)):
                    right = tuple(u+b.count(h) for h,u in enumerate(w))
                    if left==right:
                        multi = factorial(k)/sqrt(prod(factorial(x) for x in n+w))
                        moment = factorial(m-1)*prod(factorial(x) for x in left)/factorial(m+k+s-1)
                        out[i,j] += rho[r,t]*multi*moment
    return comb(k+m-1,k)*out


def lift(m, tau, mats):
    d = m+1
    r = np.zeros((d*d,)*2,complex)
    ids = [[0], list(range(1,d)),list(range(d,d*d,d)),
           [i*d+j for i in range(1,d) for j in range(1,d)]]
    for i,j in ((0,0),(1,1),(2,2),(3,3),(2,1),(1,2)):
        r[np.ix_(ids[i],ids[j])] = tau[i,j]*mats[i.bit_count()]
    return r


def separable(tau):
    # Explicit separable scalar decomposition, using a three-phase twirl.
    z = tau[2,1]
    if abs(z)<1.e-12:
        return np.diag(tau.diagonal())
    p,q,_,_ = tau.diagonal().real
    assert p>0 and q>0
    a = np.array([sqrt(p), z/sqrt(q)])
    b = np.array([1.,sqrt(q/p)])
    total = np.zeros((4,4),complex)
    for t in range(3):
        rot = np.array([1.,np.exp(2j*pi*t/3)])
        v = np.kron(a*rot,b*rot)
        total += np.outer(v,v.conj())/3.
    residual = np.diag(tau-total).real
    assert min(residual)>-1.e-8
    return total+np.diag(residual.clip(min=0))


def observables(r, m):
    d = m+1
    p = r.diagonal().real.reshape(d,d)
    z = sum(r[i*d,i] for i in range(1,d))
    pt = r.reshape(d,d,d,d).transpose(0,3,2,1).reshape(d*d,d*d)
    return p[0,0], p[0,1:].sum(), p[1:,0].sum(), p[1:,1:].sum(), z, np.linalg.eigvalsh(pt)[0]


A, B = pi/4, 2*pi*sqrt(2/3)


def trial(label, m=2, k=0, prep="balanced", first=A, second=B, mode="resonant",
          ratio=1., gamma=1.):
    rho = prepare(k,m,prep)
    r = propagate(m,k,rho,first,second,mode,ratio,gamma)
    p,q,h,s,z,pt = observables(r,m)
    norm = abs(1-np.trace(r))
    assert norm<1.e-8 and np.linalg.eigvalsh(r)[0]>-1.e-8
    tau = scalar_state(m,k,first,second,mode,gamma)
    mats = [direction(m,k,rho,t) for t in range(3)]
    err = np.max(abs(r-lift(m,tau,mats)))
    gap = abs(z)**2-p*s
    sep_error = np.nan
    if mode!="shift" and ratio==1.:
        assert err<1.e-8
        if gap>1.e-9:
            assert pt < -1.e-10
        else:
            assert pt > -1.e-8
            sep_error = np.max(abs(r-lift(m,separable(tau),mats)))
            assert sep_error<1.e-8
    else:
        assert err>1.e-4
    # Spectrum of the matched two-time interferometer. Antisymmetric = +1.
    detected = np.zeros(2)
    for i in range(1,m+1):
        for j,sign in enumerate((-1,1)):
            w = np.zeros((m+1)**2)
            w[i*(m+1)], w[i] = 1/sqrt(2),sign/sqrt(2)
            detected[j] += (w @ r @ w).real
    score = 2*detected[0]-1
    assert abs(score-(-2*z.real-p-s))<1.e-8
    return dict(label=label,m=m,K=k,prep=prep,mode=mode,ratio=ratio,first=first,second=second,
                gamma_re=np.real(gamma),gamma_im=np.imag(gamma),none=p,late=q,early=h,both=s,
                Z_re=z.real,Z_im=z.imag,antisymmetric=detected[0],symmetric=detected[1],
                score=score,gap=gap,PT_min=pt,trace_error=norm,lift_error=err,
                separable_error=sep_error)


def run():
    rows = [trial("primary"),trial("time_record", gamma=0.),
            trial("phase",gamma=1j),trial("off",first=0.,second=0.),
            trial("one",first=pi/2),trial("shift",mode="shift"),
            trial("broken",ratio=.7),trial("heldout",m=4,k=1,prep="phase",first=.55,second=2.7)]
    for m,k in ((1,0),(2,0),(2,2),(3,1),(3,2)):
        for i,(f,h) in enumerate(((.41,.41),(1.2,2.5),(.7,4.3),(8,8),(3,7))):
            for gamma in (1., .3,0.):
                rows.append(trial("grid",m,k,"mixed" if i==2 else "phase",f,h,
                                  "chirp" if i>=3 else "resonant", gamma=gamma))
    # Explicit nontrivial separability boundary.
    v = 2.
    b,c = sin(v)**2,sin(v*sqrt(1.5))**2
    critical = sqrt((1-b)*c/(b*(1-c)))
    for f in (.999,1.,1.001):
        rows.append(trial("boundary",second=v,gamma=f*critical))
    save("when-data",rows)
    curve = [trial("scan",second=x) for x in np.linspace(0,6,301)]
    save("when-scan",curve)
    ref = rows[0]
    effect = .92*.96*ref["score"]
    n = ceil(2*((sqrt(log(100))+sqrt(log(20)))/(effect-.02))**2)
    print("primary",ref,"observed",effect,n,"cutoff",.010+sqrt(2*log(100)/n))
    cases = [r for r in rows+curve if r["label"] not in ("shift","broken")]
    print("tests",len(cases),"entangled",sum(r["gap"]>1.e-9 for r in cases),
          "worst direct error",max(r["lift_error"] for r in cases),
          "worst constructive error",np.nanmax([r["separable_error"] for r in cases]))


if __name__ == "__main__":
    run()
