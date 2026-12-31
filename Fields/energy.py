"""Angular dynamics and independent response tests for Note 26M."""
from functools import lru_cache
from math import ceil, exp, log, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal, expm
from scipy.stats import binom, poisson
from regions import save

N, ALPHA, BIAS, ETA_MIN = 200000, .01, .001, .45
SEED = 261300
TOL = 2e-11
MODES = ("sharp", "gamma", "scaled")
# Basis index k is the number of high steps converted to pairs.
# In the passive test it counts individual steps moved to port two.
@lru_cache(None)
def column(n, passive=False, strength=pi/4):
    if not n:
        return np.ones(1), 0.
    k = np.arange(n)
    links = np.sqrt((n-k)*(k+1))
    if not passive:
        links *= np.sqrt(2*k+1)  # single transition normalized to 1
    h = np.diag(links, 1) + np.diag(links, -1)
    # Real rotation for the passive network, complex evolution for the converter.
    gen = np.tril(h)-np.triu(h) if passive else -1j*h
    q = abs(expm(strength*gen)[:, 0])**2
    d, v = eigh_tridiagonal(np.zeros(n+1), links)
    # A diagonal phase removes the imaginary links of the passive generator.
    alt = abs(v @ (np.exp(-1j*d*strength)*v[0]))**2
    err = max(np.max(abs(q-alt)), abs(q.sum()-1))
    if passive:
        err = max(err, np.max(abs(q-binom.pmf(np.arange(n+1), n, np.sin(strength)**2))))
    assert err < TOL
    return q, float(err)


def elementary(mode, w, s=1.):
    """One step at frequency ratio w in energy units of E_*."""
    if mode == "sharp":
        return exp(-s*w)
    if mode == "gamma":
        return (1+s)**(-w)
    if mode == "scaled":
        return 1/(1+w*s)
    raise ValueError(mode)


def pulse(x, mu):
    return exp(mu*(x-1))


def compare(mode, mu, cutoff=40, strength=pi/4):
    mass = poisson.pmf(np.arange(cutoff+1), mu)
    m, c, a = (elementary(mode, *args) for args in ((1,1),(1,2),(2,1)))
    incoming, outgoing, split, pairs, err = 0., 0., 0., 0., 0.
    for n, wt in enumerate(mass):
        k = np.arange(n+1)
        q, e = column(n, strength=strength)
        r, f = column(n, True)
        err = max(err,e,f)
        incoming += wt*a**n
        outgoing += wt*(q @ (a**(n-k)*m**(2*k)))
        split += wt*(r @ (a**k*a**(n-k)))
        pairs += wt*(q @ k)
    tail = poisson.sf(cutoff, mu)
    assert abs(split-incoming) < TOL
    assert abs(pulse(a, mu)-incoming) <= tail+TOL
    if mode in ("sharp", "gamma") or strength == 0.:
        assert abs(outgoing-incoming) < TOL
    if mode != "gamma":
        assert abs(c-a) < TOL
    eta = column(1, strength=strength)[0][1]
    dl = pulse(c,mu)-pulse(a,mu)
    dh = pulse(a,mu)-outgoing
    # Conservative upper limit, allowing for the omitted tail.
    bound = exp(mu)/mu*(abs(dl)+(abs(dh)+tail)/eta) if eta else None
    if eta:
        assert bound+TOL >= c-m*m
    return dict(response=mode,mu=mu,cutoff=cutoff,angle=strength,eta=eta,
                mean_pairs_truncated=pairs,tail=tail,max_column_error=err,
                low=pulse(m,mu),doubled_low=pulse(c,mu),high=pulse(a,mu),
                high_series=incoming,split_high=split,converted=outgoing,
                scale_difference=dl,conversion_difference=dh,
                one_step_variance=c-m*m,scatter_limit=bound)


def sample():
    rng = np.random.default_rng(SEED)
    radius = sqrt(log(8/ALPHA)/(2*N))
    rows = []
    for tag, freq, score in (("low",1,1),("doubled_low",1,2),("high",2,1),("converted",2,1)):
        n = rng.poisson(1., N)
        if tag == "converted":
            pairs = np.zeros_like(n)
            for occ in np.unique(n):
                idx = n == occ
                q = column(int(occ))[0]
                pairs[idx] = rng.choice(len(q), size=idx.sum(), p=q/q.sum())
            high, low = n-pairs, 2*pairs
        else:
            high, low = (n,0*n) if freq==2 else (0*n,n)
        # Independent electronics, each high step has two unit-shape contributions.
        e = rng.gamma(2*high) + rng.gamma(low)
        scores = np.exp(-score*e)
        mean = float(scores.mean())
        predicted = pulse(elementary("gamma",freq,score),1.)
        rows.append(dict(setting=tag,seed=SEED,N=N,zeros=int((e==0).sum()),
                         average_energy=e.mean(),prediction=predicted,
                         mean=mean,standard_error=scores.std(ddof=1)/sqrt(N),
                         radius=radius,bias=BIAS,lower=mean-radius-BIAS,upper=mean+radius+BIAS))
    return rows


def tests(rows):
    y = np.array([x["mean"] for x in rows])
    r = rows[0]["radius"]+BIAS
    scale, closed = y[1]-y[2], y[2]-y[3]
    vlim = exp(1)*(abs(scale)+2*r+(abs(closed)+2*r)/ETA_MIN)
    lo, hi = 1+np.log(y[:2]-r), 1+np.log(y[:2]+r)
    direct = (lo[1]-hi[0]**2, hi[1]-lo[0]**2)
    signal = exp(-2/3)-exp(-3/4)
    # Simultaneous event gives detection if signal exceeds four radii.
    sufficient = int(ceil(log(8/ALPHA)/2/(signal/4-BIAS)**2))+1
    return [dict(scale=scale,closed=closed,radius_difference=2*r,
                 closure_eta_min=ETA_MIN,upper_from_comparisons=vlim,
                 direct_lower=direct[0],direct_upper=direct[1],
                 gamma_signal=signal,sufficient_per_setting=sufficient)]


def checks():
    rows = []
    for s in (1.,2.):
        for w in (1,2):
            integral, err = quad(lambda y:y**(w-1)*exp(-y)*exp(-s*y),
                                 0,np.inf,epsabs=2e-14,epsrel=2e-14)
            assert abs(integral-elementary("gamma",w,s)) < TOL
            rows.append(dict(w=w,s=s,quadrature=integral,estimated_error=err,
                             transform=elementary("gamma",w,s)))
    save("energy-integrals",rows)
    a = np.array([[1,1,-1,0],[1,0,1,-1],[2,-1,0,0]])
    graphs = []
    for name,amount in (("linear",[1,2,3,4]),("bent",[1,2.5,3.5,4.5])):
        for k in (2,3):
            defect = a[:k]@amount
            graphs.append(dict(law=name,links=k,free=4-np.linalg.matrix_rank(a[:k]),
                               max_residual=max(abs(defect))))
    save("energy-network",graphs)
    cols = []
    for n in range(41):
        q,err = column(n)
        cols.extend(dict(input=n,pairs=j,probability=r,column_error=err)
                    for j,r in enumerate(q))
    save("energy-sectors",cols)


if __name__ == "__main__":
    checks()
    data = [compare(mode, mu, cut) for mode in MODES
            for mu in (1.,.25,3.) for cut in (16,40)]
    data += [compare("scaled",1.,40,0.)]
    for i in range(0,len(data)-1,2):
        assert abs(data[i]["converted"]-data[i+1]["converted"]) < data[i]["tail"] + TOL
    save("energy-data",data)
    sample_rows = sample()
    save("energy-sample",sample_rows)
    save("energy-tests",tests(sample_rows))
    print(tests(sample_rows))
