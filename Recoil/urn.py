"""28C. Complete pulse records, direct occupations against integrated ray likelihoods."""
from functools import lru_cache
from math import sqrt, pi, sin, factorial, comb, log, ceil, prod
from itertools import product
import numpy as np
from scipy.linalg import expm
from numpy.polynomial.legendre import leggauss
from bright import sector, addition, prepare, direct, two
from check import save


def basis(m, key):
    if key == "Z":
        return np.eye(m)
    f = np.fft.fft(np.eye(m))/sqrt(m)
    if key == "X":
        return f
    if key == "Y":
        return np.diag((1j)**np.arange(m)) @ f
    # Complex, nonuniform, fixed unitary.
    h = np.arange(1, m*m+1).reshape(m,m)
    return expm(.087j*(h+h.T)+.021*(h-h.T))


def controls(m, pattern, history):
    t = len(history)
    if pattern == "adaptive":
        j = (t+sum((i+1)*v for i,v in enumerate(history)))%4
        return "YZXU"[j], (.39,1.15,2.03,.71)[j]
    if pattern == "sweep":
        return "YUXZ"[t], (3,8,5,7)[t]
    if pattern == "zero":
        return "Z", 0.
    return pattern[t], pi/2


@lru_cache(None)
def amplitudes(m, n, pulse, chirp, rigid):
    if chirp:
        return direct(n,m,pulse,1.,not rigid,0.,1.,2.e-12)[:2]
    ops = addition(n,m,not rigid)
    dim, end = len(sector(n,m)),len(sector(n+1,m))
    h = np.zeros((dim+m*end,)*2)
    h[dim:,:dim] = ops.reshape(-1,dim)/sqrt(m)
    u = expm(-1j*pulse*(h+h.T))[:,:dim]
    return u[:dim],u[dim:].reshape(m,end,dim)


def instrument(m, n, pulse, chirp, key, y, rigid=False):
    a, b = amplitudes(m,n,pulse,chirp,rigid)
    if y == 0:
        return a
    return np.einsum("i,ijk->jk",basis(m,key)[:,y-1].conj(),b)


def likelihood(m, k, rho, effects):
    # Bargmann polynomial in conjugated amplitudes. Integrate phases first.
    vals = np.zeros(len(sector(k+len(effects),m)),complex)
    for weight, vec in zip(*eigenpairs(rho)):
        coeff = {n:v*sqrt(factorial(k)/prod(factorial(x) for x in n))
                 for n,v in zip(sector(k,m),vec)}
        for xi in effects:
            new = {}
            for n,a in coeff.items():
                for i,c in enumerate(xi.conj()):
                    r = list(n)
                    r[i] += 1
                    t = tuple(r)
                    new[t] = new.get(t,0.)+c*a
            coeff = new
        for j,n in enumerate(sector(k+len(effects),m)):
            vals[j] += weight*abs(coeff[n])**2*prod(factorial(x) for x in n)
    return (comb(k+m-1,k)*factorial(m-1)/factorial(k+len(effects)+m-1))*vals.real.sum()


def eigenpairs(rho):
    w, v = np.linalg.eigh(rho)
    return w, v.T


def quad(k, rho, effects, points):
    # Different method. Integrate on a uniform binary simplex and a relative phase.
    x,w = leggauss(points)
    x = (1+x[:,None])/2
    z = np.stack(np.broadcast_arrays(np.sqrt(x),np.sqrt(1.-x)*
                                     np.exp(2j*pi*np.arange(points)/points)),axis=-1)
    v = np.stack([sqrt(comb(k,i))*z[...,0]**i*z[...,1]**(k-i)
                  for i in range(k+1)],axis=-1)
    density = (k+1)*np.einsum("...i,ij,...j->...",v.conj(),rho,v).real
    for xi in effects:
        density *= abs(z @ xi)**2
    return np.dot(w/2,density.mean(axis=1))


def tree(name, m, k, prep, pattern, length):
    rho = prepare(k,m,prep)
    result = []
    chirp = pattern=="sweep"
    for sequence in product(range(m+1),repeat=length):
        a = d = c = rho
        n = k
        effects, bases, pulses = [], [], []
        time = 1.
        for t,y in enumerate(sequence):
            key,pulse = controls(m,pattern,sequence[:t])
            bases.append(key)
            pulses.append(pulse)
            u = instrument(m,n,pulse,chirp,key,y)
            v = instrument(m,n,pulse,chirp,key,y,True)
            a = u @ a @ u.conj().T
            d = np.diag(np.diag(u @ d @ u.conj().T))
            c = v @ c @ v.conj().T
            b = two(pulse, sqrt((n+m)/m)) if chirp else sin(pulse*sqrt((n+m)/m))**2
            time *= b if y else 1-b
            if y:
                effects.append(basis(m,key)[:,y-1])
                n += 1
        ray = time*likelihood(m,k,rho,effects)
        q = [abs(time*quad(k,rho,effects,N)-ray) for N in (2,6,12)] if m==2 else [np.nan]*3
        result.append(dict(case=name,m=m,K=k,prep=prep,
                           record="".join(map(str,sequence)),bases="".join(bases),
                           pulses=" ".join(f"{v:.10g}" for v in pulses),
                           direct=np.trace(a).real,common=ray,clock=time,
                           independent=time/m**len(effects) if k==0 else np.nan,
                           dephased=np.trace(d).real,rigid=np.trace(c).real,
                           err2=q[0],err6=q[1],err12=q[2]))
    return result


def score(record):
    return 0 if "0" in record else 1 if record[0]==record[1] else -1


def run():
    results, summary = [], []
    for name,m,k,prep,patt,length in (
            ("primary",2,0,"balanced","XX",2),("cross",2,0,"balanced","XZ",2),
            ("counts",2,0,"balanced","ZZZZ",4),("idle",2,1,"phase","zero",2),
            ("complex",2,1,"phase","YUXZ",4),("coherent",2,2,"tilt","adaptive",4),
            ("decohered",2,2,"mixed","adaptive",4),("motion",2,0,"balanced","sweep",4),
            ("vacuum3",3,0,"balanced","adaptive",4),("heldout",3,1,"phase","adaptive",4)):
        data = tree(name,m,k,prep,patt,length)
        def delta(key):
            return .5*sum(abs(row["direct"]-row[key]) for row in data)
        def corr(key):
            return sum(score(row["record"])*row[key] for row in data) if length==2 else np.nan
        err = max(abs(row["direct"]-row["common"]) for row in data)
        mass = max(abs(sum(row[key] for row in data)-1) for key in ("direct","common","dephased","rigid"))
        assert max(err,mass)<1.e-8
        if m==2:
            assert max(row["err12"] for row in data)<1.e-8
        results.extend(data)
        summary.append(dict(case=name,records=len(data),maximum=err,total_error=mass,
                            TV_common=delta("common"),TV_fresh=delta("independent"),
                            TV_dephased=delta("dephased"),TV_shift=delta("rigid"),
                            same_minus_opposite=corr("direct"),dephased=corr("dephased"),
                            shift=corr("rigid"),**{q:max(row[q] for row in data)
                                                 for q in ("err2","err6","err12")}))
    s, t = summary[:2]
    diff = s["same_minus_opposite"]-t["same_minus_opposite"]
    assert abs(diff-sin(pi/2*sqrt(1.5))**2/3)<1.e-8
    assert min(s["TV_fresh"],s["TV_dephased"],s["TV_shift"])>.001
    effect = diff*(.92*.96)**2
    n = ceil(4*((sqrt(log(100))+sqrt(log(20)))/(effect-.02))**2)
    print(len(results),"rows. Contrast, measured, n, cutoff", diff,effect,n,.01+2*sqrt(log(100)/n))
    print("worst errors", max(s["maximum"] for s in summary),max(s["total_error"] for s in summary))
    save("urn-data",results)
    save("urn-summary",summary)


if __name__ == "__main__":
    run()
