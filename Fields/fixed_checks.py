"""Two thermal pairs, phase controls, finite basis failure and prospective error budget."""
import numpy as np
from scipy.special import gammaln
from scipy.stats import beta,binom
from fixed import inputs
from fixed_read import solve, number, reduced
from regions import save


def direction(r,u,v):
    # L = g a^dagger + h a acting on the accessible modes.
    x = -np.log(r)
    g,h = u*np.sqrt((1-r)/r),v*np.sqrt(1-r)
    q = np.r_[(g+h)/np.sqrt(x),1j*(h-g)/np.sqrt(x)]
    M = np.array([q.real,q.imag])
    U,S,V = np.linalg.svd(M,full_matrices=False)
    z = (V[0,:len(r)]+1j*V[0,len(r):])/np.sqrt(x)
    assert abs(np.dot(x,abs(z)**2)-1) < 1e-12
    # Equivalent scalar formula from the larger eigenvalue of a 2 by 2 matrix.
    exact = np.sum((abs(g)**2+abs(h)**2)/x)+2*abs(np.sum(g*h/x))
    assert abs(exact-S[0]**2) < 1e-12
    return exact,z,g,h


def amplitudes(z, n):
    m = np.arange(n)
    return np.exp(-abs(z)**2/2 + m*np.log(complex(z))-gammaln(m+1)/2)


def test_two():
    u,v = np.array([.43,.38j]),np.array([.4,.3])
    U = np.array([[1,1j],[1j,1]])/np.sqrt(2)
    r = np.array([.1,.1])
    assert abs(direction(r,u,v)[0]-direction(r,U@u,U.conj()@v)[0]) < 1.e-13
    rows = []
    for r in [r, np.array([.1,.32])]:
        x = -np.log(r)
        C = np.sum(np.log1p(-r))
        rest = 1-np.sum(abs(u)**2+abs(v)**2)
        K,z,g,h = direction(r,u,v)
        # The two modes need not permit simultaneous alignment of all phases.
        separate = np.sum((abs(g)+abs(h))**2/x)
        assert separate > K
        for L in [20.,80.,320.,1280.]:
            shape = (np.ceil(L/x)+2).astype(int)
            i,j = np.ogrid[:shape[0],:shape[1]]
            H = x[0]*i+x[1]*j
            a,b = z*np.sqrt(L-2*np.sqrt(L))
            wave = np.outer(amplitudes(a,shape[0]),amplitudes(b,shape[1]))
            wave[H > L+C] = 0
            wave /= np.linalg.norm(wave)
            # d*<wave|rho^-1|wave> <= 1 makes the rank-one effect feasible.
            cost = np.sum(np.exp(np.minimum(H-L-C,0))*abs(wave)**2)
            assert cost <= 1+1e-10
            y = np.zeros_like(wave)
            y[:-1] += g[0].conjugate()*np.sqrt(i[1:])*wave[1:]
            y[1:] += h[0].conjugate()*np.sqrt(i[1:])*wave[:-1]
            y[:,:-1] += g[1].conjugate()*np.sqrt(j[:,1:])*wave[:,1:]
            y[:,1:] += h[1].conjugate()*np.sqrt(j[:,1:])*wave[:,:-1]
            lower = (rest+np.linalg.norm(y)**2)/L
            t = 1-2/L
            logM = C-np.sum(np.log(-np.expm1(-(1-t)*x)))
            energy = (L+logM+1)/t
            offset = rest+(K*x.sum()+np.sum(abs(h)**2-abs(g)**2))/2
            upper = (K*energy+offset)/L
            assert lower <= upper
            rows.append(dict(r1=r[0],r2=r[1], log_inverse_dark=L, effect_norm=cost,
                             coherent_lower=lower, energy_upper=upper,
                             limit=K, incompatible_sum=separate))
    save("fixed-two",rows)


def controls():
    r,u,v = inputs(3)
    rows = []
    for j in (4,8,12):
        d = 10.**-j
        result,E = solve(r,u,v,d,40)
        # Number projection, fully erased cross term, and no accessible signal.
        p = number(r,u,v,d)
        one = solve(r,u,0.,d,40)[0]["hit"]
        assert abs(one-number(r,u,0.,d)) < 1e-11
        vac,sig = reduced(r,u,v,8)
        ratio = sig/np.sqrt(np.outer(vac,vac))
        cap = np.linalg.eigvalsh(ratio)[-1]
        bounded = d*max(1.,cap)
        # The truncated detector below ignores all levels >= 8.
        trunc = solve(r,u,v,d,8)[0]["hit"]
        assert trunc <= bounded+1e-13
        assert abs(solve(r,0.,0.,d,40)[0]["hit"]-d)<1e-12
        rows.append(dict(decades=j,hit=result["hit"],only_number=p,
                         phase_erased_fixed_rule=(result["hit"]+result["reverse"])/2,
                         eight_levels=trunc, eight_level_cap=bounded, global_zero_dark=1.,
                         invisible=d))
    save("fixed-controls",rows)


def planning():
    r,u,v = inputs(3)
    d,bias = 1.e-4,1.e-5
    p = solve(r,u,v,d,40)[0]["hit"]
    results = []
    for n in (10_000_000,20_000_000,50_000_000):
        k = int(binom.ppf(.95,n,d))
        j = int(binom.ppf(.05,n,p))
        vac = beta.ppf(.975,k+1,n-k)+bias
        hit = beta.ppf(.025,j,n-j+1)-bias
        cap = number(r,u,v,vac)
        results.append(dict(per_arm=n,vacuum_at_most=k,signal_at_least=j,
                            vacuum_upper=vac,signal_lower=hit,number_upper=cap,
                            margin=hit-cap,probability_at_nominal=binom.cdf(k,n,d)*binom.sf(j-1,n,p)))
    assert results[-1]["margin"] > 0 and results[0]["margin"] < 0
    save("fixed-gates",results)


if __name__ == "__main__":
    test_two()
    controls()
    planning()
