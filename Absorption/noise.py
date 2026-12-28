"""All flags retained. No smoothing by finite laboratory menus is assumed."""
from itertools import product
from math import erf, exp, pi, sqrt
import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.special import roots_laguerre
from common import save

eta, dark, delta = .75, .0001, .004
weights = (.03,.96,.01)
def G(z):
    return sum(w*z**n for n,w in enumerate(weights))


def field(s):
    a = erf(delta/(2*sqrt(2)*s)) if s else 1.
    if a <= 1/3:
        return a,.5+a-a*a
    if a <= 2/3:
        return a,.5+5*a/6-a*a/2
    return a,.5+.5*a


def score(s,d):
    nu = 2*s*s
    h = (1-dark)/(1+nu)**d
    e = eta/(1+nu)
    silent = h**4*G(1-e)
    plus = 2*(h**3*G(1-e/2)-silent)
    return silent,plus,2*plus+silent-1


def oscillator(s,levels,order):
    # Vacuum row of a finite oscillator displacement, then rotate by phase.
    a = np.diag(np.sqrt(np.arange(1,levels)),1)
    effect = np.zeros((3,3),complex)
    xs,ws = roots_laguerre(order)
    for x,w in zip(xs,ws):
        v = expm(s*sqrt(2*x)*(a.T-a))[0,:3]
        for phase in np.arange(7)*2*pi/7:
            r = v*np.exp(-1j*phase*np.arange(3))
            effect += w*np.outer(r.conj(),r)/7
    assert np.max(abs(effect-np.diag(effect.diagonal()))) < 1e-12
    return np.real(effect.diagonal())


def flags(v,d):
    # Distribute survivors individually, then combine four threshold effects.
    silent = v*v[0]**(d-1)*(1-dark)
    out = {}
    for bits in product((0,1),repeat=4):
        value = 0.
        for n,w in enumerate(weights):
            for locs in product((0,1,2),repeat=n):  # 2 means lost
                k = locs.count(2)
                p = w*(eta/2)**(n-k)*(1-eta)**k
                for i,b in enumerate(bits):
                    r = silent[locs.count(i) if i<2 else 0]
                    p *= 1-r if b else r
                value += p
        out[''.join(map(str,bits))] = value
    assert min(out.values())>=0 and abs(sum(out.values())-1)<1e-10
    return out


def main():
    rows,counts = [],[]
    for s in (0.,.005,.01,.025,.05,.1,.2,.037):
        a,h = field(s)
        b = (quad(lambda x: (exp(-x*x/2)-exp(-(x-delta/s)**2/2))/sqrt(2*pi),
                  -np.inf,delta/(2*s),epsabs=1e-13,epsrel=1e-13)[0] if s else 1.)
        assert abs(a-b)<1e-9
        v = oscillator(s,32,24)
        diff = max(abs(v-oscillator(s,18,10)))
        assert diff<1e-7
        for d in (1,2,4,64,7):
            z,t,m = score(s,d)
            data = flags(v,d)
            zero = data['0000']
            win = data['1000']+data['0100']
            error = max(abs(z-zero),abs(t-win),abs(m-(2*win+zero-1)))
            assert error<1e-9
            rows.append(dict(sigma=s,modes=d,tag_width=a,field_cap=h,silent=z,
                             sole_active=t,other=1-t-z,mean=m,margin=m-h,
                             tv_error=abs(a-b),refine=diff,count_error=error))
            counts.extend(dict(sigma=s,modes=d,bits=bits,probability=p) for bits,p in data.items())
    save("noise-records",counts)
    save("noise-data",rows)
    n,k = 4096,2620
    p,q = field(.025)[1]+.02, score(.025,1)[2]-.02
    assert n*p<k<n*q
    size,miss = exp(-(k-n*p)**2/(2*n)),exp(-(n*q-k+1)**2/(2*n))
    assert size<.01 and miss<.05
    save("noise-cost",[dict(n=n,threshold=k,null_max=p,alternative_min=q,
                            size_upper=size,power_lower=1-miss)])
    # Distinct active tags. A detector with a copy of its displacement
    # decodes even after averaging over the same independent Gaussian law.
    tags = np.array([.61,.6115,.613])
    assert np.ptp(tags)<delta
    xs,_ = np.polynomial.hermite.hermgauss(32)
    grid = np.sqrt(2)*.025*xs
    for t in tags:
        assert np.all(np.argmin(abs(((t+grid)-grid)[:,None]-tags),axis=1)==np.where(tags==t)[0][0])
    # Without a copy, a finite grid also permits unique decoding.
    assert min(np.diff(np.sort((tags[:,None]+grid).ravel())))>1e-10


if __name__=="__main__":
    main()
