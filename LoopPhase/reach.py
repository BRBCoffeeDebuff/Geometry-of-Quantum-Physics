"""29E. Next-step order uncertainty and a Gaussian tail challenge."""
from math import ceil, log, pi
import numpy as np
from numpy.linalg import norm
from scipy.linalg import block_diag, expm, schur, toeplitz
from scipy.special import ndtr, roots_legendre
from scipy.stats import binom
from common import save

K = .90
TOL = 1.e-9
SEED = 291205


def gram(h, n):
    return toeplitz(np.exp(-.5*(h*np.arange(n+1))**2))


def projection(G):
    c = np.linalg.lstsq(G[:-1,:-1],G[:-1,-1],rcond=1.e-14)[0]
    v = np.r_[-c,1.]
    return c, float((v.conj()@G@v).real)


def generator(u):
    # Principal arguments, including either limiting value at -1.
    t,r = schur(u,output="complex")
    return (r*np.angle(t.diagonal()))@r.conj().T


def challenge(G,h,angle,perturb=None):
    """Build two copies of a finite sequence of vectors, no forecast as input."""
    d = len(G)
    vals,b = np.linalg.eigh(G)
    assert vals.min()>1.e-12
    v = np.sqrt(vals[:,None])*b.conj().T
    L = np.linalg.qr(v[:,:-1],mode="complete")[0]
    R = np.linalg.qr(v[:,1:],mode="complete")[0]
    motion = v[:,1:]@np.linalg.pinv(v[:,:-1])
    join = np.outer(R[:,-1],L[:,-1].conj())
    first = motion+join
    second = motion+np.exp(1j*angle)*join
    swap = np.kron([[0,1],[1,0]],np.eye(d))
    step = block_diag(first, np.exp(-1j*K*h)*second)
    H,J = generator(step), generator(swap)
    origin = np.r_[v[:,0],np.zeros(d)]
    # Reconstruct each pulse from unrelated fractional intervals.
    Y = expm(1j*.38*J)@expm(1j*.62*J)
    err = max(norm(Y-swap),norm(expm(1j*H)-step))
    if perturb is not None:
        Y = expm(1j*perturb)@Y
    dark = []
    for j in range(d+1):
        X = expm(1j*j*.27*H)@expm(1j*j*.73*H)
        u = Y@(X@origin)
        w = X@(Y@origin)
        dark.append(float(norm(u-np.exp(1j*K*h*j)*w)**2/4))
        if j<d:
            err = max(err,abs(np.vdot(origin,X@origin)-G[0,j]))
    return max(dark[:-1]),dark[-1],err


def robust(c,G,overlap=.001,dark=.0001):
    v = np.r_[-c,1.]
    r2 = float((v.conj()@G@v).real)
    r2 += overlap*(abs(v).sum()**2-norm(v)**2)
    e = np.sqrt(dark)
    return min(1.,(np.sqrt(max(0.,r2))+e*(1+2*abs(c).sum()-abs(c[0])))**2)


def extra():
    # One common finite system with one additional spectator mode.
    n,h = 3,.5
    step = np.diag(np.exp(1j*np.array([.3,.3-K*h,.19])))
    swap = np.array([[0,1,0],[1,0,0],[0,0,1]],complex)
    rows = []
    for w in (0.,1.e-6,.005,.10):
        origin = np.sqrt([1-w,0.,w])
        a,b = origin,swap@origin
        dark = []
        for j in range(n+2):
            u = swap@a-np.exp(1j*K*h*j)*b
            dark.append(float(norm(u)**2/4))
            assert abs(dark[-1]-w*np.sin(K*h*j/2)**2)<TOL
            a,b = step@a,step@b
        rows.append(dict(weight=w,max_train=max(dark[:-1]),holdout=dark[-1]))
    save("reach-spectator",rows)
    # Noisy controls. Test the conservative bound on actual operators.
    G = gram(h,n)
    c,q = projection(G)
    rng = np.random.default_rng(SEED+1)
    rows = []
    for i in range(96):
        M = rng.normal(size=(8,8))+1j*rng.normal(size=(8,8))
        d = (M+M.conj().T)
        amp = 10**rng.uniform(-5,-1)
        p,t,_ = challenge(G,h,pi,amp*d/norm(d))
        cap = robust(c,G,0.,p)
        assert t<=cap+TOL
        rows.append(dict(run=i,perturbation=amp,max_train=p,holdout=t,upper=cap))
    save("reach-noise",rows)


def risk():
    G = gram(.5,3)
    rows = []
    for ridge in (0.,.001,.003,.01,.03,.1,.3,1.):
        c = np.linalg.solve(G[:-1,:-1]+ridge*np.eye(3),G[:-1,-1])
        rows.append(dict(ridge=ridge,c0=c[0],c1=c[1],c2=c[2],
                         ideal=robust(c,G,0.,0.),bound=robust(c,G),
                         coarse=robust(c,G,.005,.0001),
                         loose=robust(c,G,.001,.005)))
    save("reach-bias",rows)
    # Primary uses ordinary projection fixed before optimization.
    p0,p1 = rows[0]["bound"]+.005, .30-.005
    # Each of two calibration families gets .0025 familywise,
    # the held-out test gets .005. Only real parts are needed.
    n_overlap = ceil(2*log(6/.0025)/(.0004**2))
    n_blank = ceil(log(.0025/3)/np.log1p(-.90*.0001))
    for n in range(1,2000):
        r = int(binom.isf(.005,n,p0))+1
        size, power = binom.sf(r-1,n,p0),binom.sf(r-1,n,p1)
        if size<=.005 and power>=.955:
            out = dict(holdout=n,cutoff=r,holdout_size=size,holdout_power=power,
                       worst_null=p0,worst_alt=p1,per_overlap=n_overlap,
                       per_training_dark=n_blank,total=3*(n_overlap+n_blank)+n)
            print(out)
            save("reach-cost",[out])
            return
    raise AssertionError


def tail(S,x,y,res):
    # Gaussian intensity, spatial integral split exactly at plate jumps.
    u,w = roots_legendre(res)
    cuts = sorted(set([-14.,14.]+[z for z in (-S,S,-S-x,S-x) if -14<z<14]))
    def h(q):
        return K*q*np.where(abs(q)<=S,1.,-1.)
    p = 0.
    amp = 0j
    for a,b in zip(cuts,cuts[1:]):
        q = (a+b)/2+(b-a)/2*u
        mass = w*(b-a)/2*np.exp(-q*q/2)/np.sqrt(2*pi)
        p += mass@np.sin(.5*y*(h(q+x)-h(q)-K*x))**2
        amp += mass@np.exp(1j*y*h(q))
    return float(p),abs(amp-np.exp(-.5*(K*y)**2))


def tails():
    rows = []
    for S in (3,4,5,6,7,8,10):
        for res in (64,128,256):
            x = 2.*S
            y = pi/(2*K*x)
            far,e1 = tail(S,x,y,res)
            near,e2 = tail(S,1.,1.,res)
            top = 2*ndtr(1-S)
            floor = (1+np.exp(-pi*pi/(2*x*x)))/2-2*ndtr(-S)
            assert near<top and far>floor-TOL and max(e1,e2)<TOL
            rows.append(dict(S=S,nodes=res,near=near,scan_upper=top,x=x,y=y,far=far,
                             far_lower=floor,axis_error=max(e1,e2)))
        p,q = rows[-1],rows[-2]
        assert abs(p["far"]-q["far"])<TOL and abs(p["near"]-q["near"])<TOL*p["scan_upper"]
    save("reach-tails",rows)


def tests():
    records = []
    def attempt(G,h,name,closed=None):
        n = len(G)-1
        c,bound = projection(G)
        vals = np.linalg.eigvalsh(G)
        condition = vals[-1]/max(1.e-18,vals[0])
        row = dict(case=name,n=n,h=h,lambda_min=vals[0],condition=condition,
                   projection=bound,expected=closed if closed is not None else "",
                   max_train="",endpoint="",middle="",zero="",max_error="",status="unresolved")
        if vals.min()>1.e-12:
            parts = [challenge(G,h,a) for a in (0.,pi/2,pi)]
            dark = np.array([p[1] for p in parts])
            worst = max(max(max(p[0],p[2]) for p in parts),
                        max(abs(dark-bound*np.array([0.,.5,1.]))))
            if closed is not None:
                worst = max(worst,abs(closed-bound))
            row.update(max_train=max(p[0] for p in parts),endpoint=dark[2],
                       middle=dark[1],zero=dark[0],max_error=worst,
                       status="pass" if worst<TOL else "numerical failure")
        if name=="random" or (name=="Gaussian" and h==.5 and n==3):
            assert row["status"]=="pass",row
        records.append(row)
    rng = np.random.default_rng(SEED)
    for n in range(1,11):
        for h in (.0625,.125,.25,.5,.75,1.):
            attempt(gram(h,n),h,"Gaussian",np.prod(-np.expm1(-h*h*np.arange(1,n+1))))
    for j in range(120):
        n = 1+j%6
        freq = rng.uniform(-pi,pi,4*n+3)
        weights = rng.dirichlet(np.ones(len(freq)))
        v = np.exp(1j*np.outer(freq,np.arange(n+1)))*np.sqrt(weights[:,None])
        attempt(v.conj().T@v,.5,"random")
    for n in (1,3,5):
        g = np.exp(1j*.3*np.arange(n+1))
        G = np.outer(g.conj(),g)
        assert abs(projection(G)[1])<TOL
        attempt(G,.5,"rank one",0.)
        records[-1]["status"]="singular projection only"
    from collections import Counter
    print(Counter(s["status"] for s in records))
    save("reach-data",records)


if __name__=="__main__":
    tests()
    extra()
    tails()
    risk()
