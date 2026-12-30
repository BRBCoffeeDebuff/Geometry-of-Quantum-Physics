"""43R. Joint phase readout with an unknown vector map on the input sphere."""
from math import sqrt, pi, comb
from fractions import Fraction as Q
import numpy as np
from scipy.stats import binom
from common import save

seed = 431212
H = np.array([[1.,1.],[1.,-1.]])/sqrt(2)
maps = ["linear","cube","fifth","square"]


def device(g,kind):
    x = abs(g[...,0:1])**2
    if kind=="linear": return g
    if kind=="square":
        h = g*abs(g)
        return h/np.linalg.norm(h,axis=-1,keepdims=True)
    if kind=="cube": a,b = 4*x-3,4*x-1
    elif kind=="fifth": a,b = 16*x*x-20*x+5,16*x*x-12*x+1
    else: raise ValueError(kind)
    return np.concatenate([g[...,0:1]*a,g[...,1:]*b],axis=-1)


def basis(rng,n,m):
    shape = (n,m,m)
    v,r = np.linalg.qr(rng.normal(size=shape)+1j*rng.normal(size=shape))
    diag = np.diagonal(r,axis1=-2,axis2=-1)
    u = v*(diag/abs(diag))[:,None,:]
    y = rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
    return u,y/np.linalg.norm(y,axis=-1,keepdims=True)


def readout(u,a,n,kind,relative=False):
    batch,m = a.shape
    d = m-int(relative)
    t = np.indices((n,)*d).reshape(d,-1).T
    if relative: t = np.column_stack([np.zeros(len(t)),t])
    g = np.einsum("bji,bti->btj",u,a[:,None,:]*np.exp(-2j*pi*t/n)[None,:,:])
    v = device(g,kind)
    assert np.max(abs(np.linalg.norm(v,axis=2)-1.))<1e-11
    if relative:
        # Phase 0 fixed for the first coordinate, use explicit controlled combiner.
        target = np.exp(2j*pi*t.T/n)/len(t)
        vec = np.einsum("it,btk->bik",target,v)
        wanted = np.sum(abs(vec)**2,axis=2)
        return 1-wanted.sum(axis=1),wanted
    amps = np.fft.ifftn(v.reshape((batch,)+(n,)*m+(m,)),axes=tuple(range(1,m+1)))
    prob = np.sum(abs(amps)**2,axis=-1)
    wanted = np.array([prob[(slice(None),)+tuple(k)] for k in np.eye(m,dtype=int)]).T
    labels = np.where(t <= n//2,t,t-n)
    cost = prob.reshape(batch,-1)@np.sum(abs(labels),axis=1)
    return 1-wanted.sum(axis=1),wanted,cost


def exact(m,kind):
    # Components of g_j times a polynomial of x using exact beta moments.
    coeff = {"linear":([1],[1]),"cube":([-3,4],[-1,4]),
             "fifth":([5,-20,16],[1,-12,16])}[kind]
    energies = [Q(0)]*len(coeff[0])
    def beta(j):
        return Q(1,comb(m+j-1,j))
    def inner(f,g,parallel):
        return sum(a*b*(beta(i+j+1) if parallel else beta(i+j)-beta(i+j+1))
                   for i,a in enumerate(f) for j,b in enumerate(g))
    for j,c in enumerate(coeff):
        basis_ = []
        def dot(f,g):
            return inner(f,g,j==0)
        for l in range(len(c)):
            v = [Q(int(i==l)) for i in range(len(c))]
            for b in basis_:
                h = dot(v,b)/dot(b,b)
                v = [x-h*y for x,y in zip(v,b)]
            energies[l] += dot(c,v)**2/dot(v,v)
            basis_.append(v)
    assert sum(energies)==1
    good = [Q(m*(j+1),comb(m+j-1,j)*(m+2*j)) for j in range(len(energies))]
    bad = 1-sum(x*y for x,y in zip(energies,good))
    return dict(eta=float(1-energies[0]),components="|".join(map(str,energies)),
                predicted=float(bad),exact=str(bad))


def main():
    rng = np.random.default_rng(seed)
    rec = []
    for m in (2,3):
        u,a = basis(rng,24576,m)
        for kind in ["cube","fifth"]:
            theory = exact(m,kind)
            err = np.concatenate([readout(u[i:i+512],a[i:i+512],7,kind,True)[0]
                                  for i in range(0,len(a),512)])
            for n in [384,1536,6144,24576]:
                v = err[:n]
                se = np.std(v,ddof=1)/sqrt(n)
                z = (v.mean()-theory["predicted"])/se
                rec.append(dict(m=m,kind=kind,draws=n,seed=seed,**theory,
                                mean=v.mean(),se=se,z=z))
            assert abs(z)<4
            print(rec[-1])
    save("oneport-average",rec)
    rows = []
    for m,p in [(2,[.7,.3]),(3,[.6,.3,.1])]:
        fixed = np.eye(m)
        mixed = H if m==2 else np.exp(2j*pi*np.outer(np.arange(m),np.arange(m))/m)/sqrt(m)
        a = np.sqrt(p)
        for tag,u in [("fixed",fixed),("mixed",mixed)]:
            for kind in maps:
                for n in (3,5,7,11,17,25,37,53,71):
                    b,p1,c = readout(u[None,:,:],a[None,:],n,kind)
                    q,got = readout(u[None,:,:],a[None,:],n,kind,True)
                    assert np.max(abs(p1-got))<1e-10
                    rows.append(dict(m=m,basis=tag,kind=kind,grid=n,
                                     first=p1[0,0],second=p1[0,1],
                                     third=p1[0,2] if m==3 else 0.,outside=b[0],
                                     cost=c[0],comparison=abs(q[0]-b[0])))
    for kind in ("linear","cube","fifth"):
        for m in [2,3]:
            for tag in ["fixed","mixed"]:
                vals = [x for x in rows if x["m"]==m and x["kind"]==kind
                        and x["basis"]==tag and x["grid"]>=7]
                for x in vals:
                    assert max(abs(x[k]-vals[0][k]) for k in ("first","second","third","cost"))<1e-8
    save("oneport-data",rows)
    primary = []
    for n in [2,3,4,5,7,13,21]:
        for kind in maps:
            b,p,c = readout(H[None,:,:],np.sqrt([[.5,.5]]),n,kind)
            primary.append(dict(n=n,kind=kind,first=p[0,0],second=p[0,1],
                                exterior=b[0],cost=c[0]))
    save("oneport-primary",primary)
    gap = next(x["exterior"] for x in primary if x["n"]==5 and x["kind"]=="cube")
    assert abs(gap-1.)<1e-10
    stats = []
    for f in [0.,.05,.1,.2]:
        b = f*gap
        for n in range(1,3000):
            k = int(binom.ppf(.99,n,b))+1
            alpha = binom.sf(k-1,n,b)
            miss = binom.cdf(k-1,n,gap-b)
            if max(alpha,miss)<=.01:
                stats.append(dict(bias=b,contrast=gap,trials=n,cut=k,size=alpha,miss=miss))
                break
    save("oneport-sampling",stats)
    # Charge controls on a fixed two-angle torus, including a scalar rephasing.
    rows = []
    for n in [3,5,7,13,21]:
        t,u = np.indices((n,n))*2*pi/n
        for key,v in [("linear",[np.sqrt(.7)*np.exp(-1j*t),np.sqrt(.3)*np.exp(-1j*u)]),
                      ("mean_only",[np.ones_like(t)/sqrt(2),np.exp(-1j*(t+u))/sqrt(2)]),
                      ("winding_two",[np.exp(-2j*t)]),
                      ("alias",[np.exp(-1j*(6*t-5*u))]),
                      ("rephased",[np.sqrt(.7)*np.exp(-1j*(2*t-u)),np.sqrt(.3)*np.exp(-1j*t)])]:
            p = np.sum(abs(np.fft.ifft2(v))**2,axis=0)
            labels = np.rint(np.fft.fftfreq(n,1/n))
            x,y = np.meshgrid(labels,labels,indexing="ij")
            rows.append(dict(key=key,n=n,total=np.sum((x+y)*p),
                             charge_error=np.sum((x+y-1)**2*p),
                             harmonic=np.sum((abs(x)+abs(y))*p),
                             squared=np.sum((x*x+y*y)*p),
                             exterior=1-p[0,1]-p[1,0]))
    save("oneport-controls",rows)
    print(stats[2])


if __name__=="__main__":
    main()
