"""31N. Spin amplitudes, finite angular acceptance, and a prospective joint count test."""
import numpy as np
from numpy.linalg import norm
from numpy.polynomial.legendre import leggauss
from scipy.stats import binom
from common import save

I = np.eye(2)
Z = np.zeros((2, 2))
sig = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
g0 = np.diag([1., 1., -1., -1.])
metric = np.diag([1., -1., -1., -1.])
G = np.array([g0]+[np.block([[Z, s], [-s, Z]]) for s in sig])
U = np.sqrt(2)*np.vstack([I, Z])
p = np.array([1., 0., 0., 0.])


def dot(a, b):
    return a@metric@b


def slash(a):
    return np.einsum("i,ijk->jk", metric@a, G)


def amplitudes(k, l, e, f):
    """Lab spinors with ubar u=2. Remove e_charge^2, scalar contact normalization 2."""
    q = p+k-l
    V = np.sqrt(q[0]+1)*np.vstack([I, np.einsum("i,ijk->jk", q[1:], sig)/(q[0]+1)])
    assert norm((slash(q)-np.eye(4))@V) < 1e-9
    direct = slash(f)@(slash(p+k)+np.eye(4))@slash(e)/(2*dot(p,k))
    crossed = -slash(e)@(slash(p-l)+np.eye(4))@slash(f)/(2*dot(p,l))
    s = dot(e,f)-dot(p,e)*dot(q,f)/dot(p,k)+dot(q,e)*dot(p,f)/dot(p,l)
    return V.conj().T@g0@(direct+crossed)@U/2, s, V.conj().T@g0@direct@U/2


def check_spins():
    for a in range(4):
        for b in range(4):
            assert norm(G[a]@G[b]+G[b]@G[a]-2*metric[a,b]*np.eye(4)) < 1e-12
    rows = []
    for x in (.00001, .2, .35, .61):
        for theta, phi in ((0,0),(90,0),(90,90),(180,0),(37,42),(73,131),(89,2)):
            t, h = np.deg2rad([theta, phi])
            a, b, u, v = np.cos(t), np.sin(t), np.cos(h), np.sin(h)
            k = x*np.array([1., 0., 0., 1.])
            # Derive outgoing energy from the mass shell.
            w = np.array([1., b*u, b*v, a])
            l = w*dot(p,k)/dot(p+k,w)
            r = l[0]/x
            for j in (1,2):
                e = np.eye(4)[j]
                for label, f in (("perp", np.array([0., -v, u, 0.])),
                                 ("plane", np.array([0., a*u, a*v, -b]))):
                    M, s, broken = amplitudes(k, l, e, f)
                    T, scalar = norm(M)**2/2, s**2
                    extra = (x*(1-a))**2*r/4
                    err = max(abs(T-(dot(e,f)**2+extra)), abs(scalar-dot(e,f)**2))
                    gauge = 0.
                    one = 0.
                    for E, F in ((k/x,f),(e,w)):
                        d, c, bad = amplitudes(k,l,E,F)
                        gauge = max(gauge, norm(d), abs(c))
                        one = max(one, norm(bad))
                    assert max(gauge, err, abs(dot(e,k)), abs(dot(f,l))) < 1e-9
                    rows.append(dict(x=x,theta=theta,azimuth=phi,setting="DB"[j-1],
                                     analyzer=label,dirac=r*r*T,scalar=r*r*scalar,
                                     one_diagram=r*r*norm(broken)**2/2,
                                     identity_error=err,ward=gauge,one_ward=one))
    assert max(r["one_ward"] for r in rows) > .1
    save("cone-spin", rows)


# Row-major cells D perpendicular, D in-plane, B perpendicular, B in-plane.
models = ("dipole","scalar","diagonal","electron","mix")


def cone(x, angle, order, skew=False, midpoint=False, impurity=.001):
    # u = cos of angular distance from the center +x, a = rotation around x.
    # We integrate per steradian within the cone.
    if midpoint:
        v = (np.arange(order)+.5)/order
        wt = np.full(order, 1/order)
        a = 2*np.pi*(np.arange(2*order)+.5)/(2*order)
    else:
        z, wt = leggauss(order)
        v, wt = (1+z)/2, wt/2
        a = 2*np.pi*np.arange(2*order)/(2*order)
    u = (1-v*(1-np.cos(np.deg2rad(angle))))[:,None]
    transverse = np.sqrt(1-u*u)
    y, z = transverse*np.cos(a), transverse*np.sin(a)
    weight = wt[:,None]/len(a)
    if skew:
        weight = weight*(1+.6*np.sin(a)+.24*np.cos(2*a))
    r = 1/(1+x*(1-z))
    addition = (x*(1-z))**2*r/4
    f = y*y/(1-z*z)
    perp = impurity+(1-2*impurity)*f
    out = {}
    for name in models:
        cells = []
        for P in (perp,1-perp):
            C = P
            L = (1-P)*z*z
            if name=="diagonal":
                C, L = C+2*addition*P, L+2*addition*(1-P)
            elif name=="electron":
                C, L = C+addition, L+addition
            elif name=="mix":
                # Four incoherent maps from each input axis into each output axis.
                population = np.stack((P,1-P))
                C, L = C+addition*population.sum(axis=0), L+addition*population.sum(axis=0)
            flux = weight*(1 if name=="dipole" else r*r)
            cells.extend((np.sum(flux*C),np.sum(flux*L)))
        out[name] = np.array(cells)
    assert norm(out["electron"]-out["mix"]) < 1e-9
    assert norm((out["electron"]-out["diagonal"]).reshape(2,2).sum(axis=1)) < 1e-9
    return out


def labels(values, flip):
    return values*(1-flip)+values[[1,0,3,2]]*flip


def fractions(values, flip):
    v = labels(values,flip)
    return v[:2].sum()/v.sum(), v[0]/v.sum()


def integrate():
    rows, refine = [], []
    for x in (.2,.35,.61):
        for ang in (1,3,10,7):
            for skew in (0,1):
                fine = cone(x,ang,40,skew)
                for mid, n in ((False,8),(False,16),(True,32),(True,64),(True,128)):
                    test = cone(x,ang,n,skew,mid)
                    error = max(np.max(abs(fine[k]-test[k])) for k in models)
                    frac = max(norm(np.subtract(fractions(fine[k],.08),
                                                fractions(test[k],.08)),ord=np.inf) for k in models)
                    if n in (16,128):
                        assert max(error,frac) < 1e-6
                    refine.append(dict(x=x,angle=ang,skew=skew,midpoint=int(mid),
                                       order=n,max_cell=error,max_fraction=frac))
                for name, v in fine.items():
                    d, q = fractions(v,.08)
                    rows.append(dict(x=x,angle=ang,skew=skew,held=int(x==.61 or ang==7),
                                     model=name,D_perp=v[0],D_plane=v[1],B_perp=v[2],
                                     B_plane=v[3],dark=d,joint=q))
    save("cone-data",rows)
    save("cone-refine",refine)

def kl(a,b):
    return a*np.log(a/b)+(1-a)*np.log((1-a)/(1-b))


def bounds():
    n = 50000
    s = np.sin(np.deg2rad(3))
    delta = lambda t: t*t/(2*(1+t))
    lo, hi = delta(.349*(1-s)), delta(.351*(1+s))
    qmax = .10*.065+s*s+.001+.001
    qmin = .999*.9*lo/(2*(1+s*s+2*lo))
    dmax = .001+(s*s+.001+hi)/(1+2*hi)
    assert qmax < .014 < qmin and dmax < .058
    size = max(np.exp(-n*kl(.058,.065)),np.exp(-n*kl(.014,qmax)))
    lack = np.exp(-60000*(1-n/60000)**2/2)
    miss = lack+np.exp(-n*kl(.014,qmin))+np.exp(-n*kl(.058,dmax))
    assert size < .01 and miss < .05
    save("cone-design",[dict(delta_min=lo,delta_max=hi,null_joint_upper=qmax,
                             alt_joint_lower=qmin,alt_dark_upper=dmax,size=size,
                             miss=miss,log10_low_yield_bound=-60000*(1-n/60000)**2/2/np.log(10))])


def counts():
    base = cone(.35,3,40)
    flux = 1.2e-6/base["electron"].sum()
    rows, bands = [], []
    names = ("D_perp","D_plane","B_perp","B_plane","no_record")
    for launches, seed in ((6_000_000_000,3114001),(60_000_000_000,3114002)):
        rng = np.random.default_rng(seed)
        for model, v in base.items():
            prob = flux*labels(v,.08)
            p5 = np.r_[prob,1-prob.sum()]
            record = rng.multinomial(launches,p5)
            n = record[:4].sum()
            d, q = record[:2].sum()/n, record[0]/n
            rows.append(dict(attempts=launches,seed=seed,model=model,**dict(zip(names,record)),
                             complete=n,dark=d,joint=q,
                             reject=int(n>=50000 and d<=.058 and q>=.014) if seed==3114002 else ""))
            for cell, pcell, k in zip(names,p5,record):
                # For the large missing count work with the opposite tail.
                if cell=="no_record":
                    pcell = prob.sum()
                l, h = binom.interval(1-.01/(2*5*5),launches,pcell)
                if cell=="no_record":
                    l,h = launches-h,launches-l
                bands.append(dict(seed=seed,model=model,cell=cell,low=int(l),count=k,high=int(h)))
                assert l <= k <= h
    save("cone-test",rows)
    save("cone-bands",bands)
    controls = []
    for angle, flip, impurity in ((3,.08,.001),(3,.45,.001),(10,.08,.001),
                                   (3,.08,.014),(3,.08,0.)):
        v = cone(.35,angle,40,impurity=impurity)
        for name in models:
            d,q = fractions(v[name],flip)
            controls.append(dict(angle=angle,flip=flip,impurity=impurity,
                                 model=name,dark=d,joint=q,inside=int(d<=.058 and q>=.014)))
    save("cone-controls",controls)


if __name__=="__main__":
    check_spins()
    integrate()
    bounds()
    counts()
