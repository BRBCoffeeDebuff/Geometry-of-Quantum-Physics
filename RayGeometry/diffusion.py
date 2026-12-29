"""Neutral diffusion on the simplex, with interrupted binary interference."""
from math import ceil, exp, log, sqrt
from itertools import product
import numpy as np
from scipy.special import eval_jacobi, roots_jacobi, xlogy
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from common import save

K = 72
cases = (0., .01, .05, .2, .5, .8, .95, .99, 1.)
times = (0., .05, .125, .25, .5, 1., 2., 5.)


def h(x):
    return np.sqrt(x*(1-x))


def spectrum(x, t, k=K, a=.5):
    """E[(X(1-X))**a, still interior], backward equation with killing at poles."""
    x = np.asarray(x)
    if not t:
        return h(x)**(2*a) if a else ((x>0)&(x<1)).astype(float)
    n = np.arange(k)
    z, w = roots_jacobi(k+2, a, a)
    proj = (eval_jacobi(n[:, None], 1, 1, z)@w)/2**(2*a+1)
    norm = (n+1)/((2*n+3)*(n+2))
    coef = np.exp(-.5*(n+1)*(n+2)*t)*proj/norm
    return x*(1-x)*(coef@eval_jacobi(n[:, None], 1, 1, 2*x-1))


def grid(N, x, t, k=K):
    """Independent continuous-time neutral nearest-neighbor chain."""
    i = np.arange(1, N, dtype=float)
    d = i*(N-i)
    k = min(N-1, k)
    lam, u = eigh_tridiagonal(-d, .5*np.sqrt(d[1:]*d[:-1]),
                              select='i', select_range=(N-1-k, N-2))
    obs = np.stack([h(i/N), np.ones_like(i), (i/N)*(1-i/N)], axis=1)
    f = np.sqrt(d[:, None])*(u@(np.exp(lam[:, None]*t)*(u.T@(obs/np.sqrt(d[:, None])))))
    return np.vstack([np.zeros(3), f, np.zeros(3)])[np.rint(np.asarray(x)*N).astype(int)]


def discrete(N, m=3):
    """Full transient generator on the triangular lattice including each open edge."""
    states = [u+(N-sum(u),) for u in product(range(N+1), repeat=m-1)
              if sum(u)<=N and max(*u, N-sum(u))<N]
    ids = {u:i for i,u in enumerate(states)}
    rhs = np.zeros((len(states), m+1))
    rhs[:, 0] = 1
    entries = []
    for i, n in enumerate(states):
        for a, b in product(range(m), repeat=2):
            if a==b or not n[a]*n[b]:
                continue
            nxt = list(n)
            nxt[a] += 1
            nxt[b] -= 1
            rate = .5*n[a]*n[b]
            entries.append((i,i,rate))
            if nxt[a] == N:
                rhs[i, a+1] += rate
            else:
                entries.append((i,ids[tuple(nxt)],-rate))
    a,b,v = zip(*entries)
    mat = coo_matrix((v,(a,b)), shape=(len(states),)*2).tocsc()
    result = spsolve(mat, rhs)
    assert np.max(abs(result[:, 1:]-np.array(states)/N))<1e-10
    return result[ids[(7*N//10, N//5, N//10)]]


def main():
    out, curves, conv, vertices = [], [], [], []
    for t in times:
        x = np.asarray(cases)
        f = spectrum(x,t)
        surv = spectrum(x,t,a=0)
        check = spectrum(x,t,a=1)
        assert max(abs(check-h(x)**2*exp(-t)))<1e-12
        assert max(abs(f-f[::-1]))<1e-12 and max(f-h(x))<1e-12
        assert max(2*f-surv)<1e-12
        for j,y in enumerate(x):
            a = .5+f[j]
            b = .5+2*h(y)*f[cases.index(.5)]
            out.append(dict(t=t,x=y,mixture_A=a,mixture_B=b,B_minus_A=b-a,
                            static=.5+h(y),linear_dephasing=.5+h(y)*exp(-.5*t),
                            survival_at_x=surv[j],remaining_variance_factor=exp(-t)))
        fine = np.geomspace(.00001, .5, 161)
        for y, v in zip(fine, spectrum(fine, t)/h(fine)):
            curves.append(dict(t=t,x=y,coherence_ratio=v))
    save("diffusion-data",out)
    save("diffusion-curve",curves)
    x = np.array([.01,.05,.2,.5])
    for t in (.05,.25,1.):
        f = spectrum(x,t)
        contrast = 2*h(.05)*f[3]-f[1]
        for k in (4,8,16,32,48,72,96):
            v = spectrum(x,t,k)
            conv.append(dict(t=t,method="Jacobi",size=k,contrast=2*h(.05)*v[3]-v[1],
                             max_error_f=max(abs(v-f)),
                             max_error_survival=max(abs(spectrum(x,t,k,a=0)-spectrum(x,t,a=0))),
                             max_error_second=max(abs(spectrum(x,t,k,a=1)-h(x)**2*exp(-t)))))
        for N in (100,200,400,800,1600,3200,6400):
            v,s,r = grid(N,x,t).T
            diff = 2*h(.05)*v[3]-v[1]
            conv.append(dict(t=t,method="chain",size=N,contrast=diff,max_error_f=max(abs(v-f)),
                             max_error_survival=max(abs(s-spectrum(x,t,a=0))),
                             max_error_second=max(abs(r-h(x)**2*exp(-t)))))
        assert abs(contrast-diff)<1e-5
    save("diffusion-grid",conv)
    p = np.array([.7,.2,.1])
    exact = -2*sum(xlogy(1-p,1-p))
    for N in (10,20,40,80,160):
        t,a,b,c = discrete(N)
        vertices.append(dict(N=N,mean_time=t,limit_time=exact,absolute_error=abs(t-exact),
                             port1=a,port2=b,port3=c))
    save("diffusion-vertices",vertices)
    gap = next(r['B_minus_A'] for r in out if r['t']==.25 and r['x']==.05)
    assert gap>.006
    save("diffusion-test",[dict(t=.25,x=.05,contrast=gap,threshold=gap/2,bias=.003,
                                risk=.01,per_arm=ceil(log(100)/(gap/2-.003)**2))])


if __name__=="__main__":
    main()
