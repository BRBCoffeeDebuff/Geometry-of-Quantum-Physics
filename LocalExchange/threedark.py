"""89G. Three constrained phase values. Sine alternation, full LP and two-state circuits."""
from math import ceil, log
from scipy.optimize import linprog
from common import np, save, figure, finish, blue, orange, green

name = "threedark"
pi = np.pi
results, meshes, controls, scans, trials = [], [], [], [], []


def series(c, u):
    return np.sin(np.asarray(u)[...,None]*np.arange(1,len(c)+1))@c


def alternating(n,a):
    # Start at the full turn, continue the displaced zero toward the origin.
    k = np.arange(1,n+1)
    peaks = (k[1:]-.5)*pi/n
    for theta in np.linspace(pi,a,9)/n:
        for _ in range(15):
            c = np.linalg.solve(np.sin(np.outer(np.r_[theta,peaks],k)),
                                np.r_[0.,(-1.)**k[1:]])
            roots = np.polynomial.chebyshev.chebroots(np.r_[0.,c*k])
            assert np.max(abs(roots.imag))<1.e-11
            extrema = np.arccos(roots.real[::-1])
            assert extrema[0]<theta<extrema[1]
            change = max(abs(peaks-extrema[1:]))
            peaks = extrema[1:]
            if change<1e-13:
                break
        assert change<1e-12
    vals = abs(series(c,extrema))
    assert max(abs(vals[1:]-1))<1.e-10 and vals[0]<1+1e-10
    return c,extrema


def general_lp(n,a,t,steps):
    # Unrestricted real cosine and sine coordinates after fixing the target phase.
    def features(u):
        raw = np.outer(np.atleast_1d(u),np.arange(n+1))
        return np.column_stack((np.cos(raw),np.sin(raw[:,1:])))
    mat = features(2*pi*np.arange(steps)/steps)
    lp = linprog(-features(t/n)[0],A_ub=np.vstack((mat,-mat)),b_ub=np.ones(2*steps),
                 A_eq=features(np.array([-a,0.,a])/n),b_eq=np.zeros(3),
                 bounds=(None,None),method="highs",
                 options={"primal_feasibility_tolerance":1e-9,"dual_feasibility_tolerance":1e-9})
    assert lp.success
    return -lp.fun


def synthesize(c,ext):
    # A polynomial giving the output event plus a spectral factor for its complement.
    n = len(c)
    f = np.r_[-c[::-1],0.,c]/(2j)
    pol = -np.convolve(f,f)
    pol[2*n] += 1
    roots = list(np.roots(pol[::-1]))
    chosen = []
    for angle in np.r_[ext[1:],-ext[1:]]:
        z = np.exp(1j*angle)
        chosen.append(z)
        for _ in range(2):
            match = min(roots,key=lambda r:abs(z-r))
            assert abs(match-z)<2e-4
            roots.remove(match)
    assert len(roots)==4
    h = np.poly(chosen+sorted(roots,key=abs)[:2])[::-1]
    h *= np.sqrt(1-np.linalg.norm(f)**2)/np.linalg.norm(h)
    wave = np.column_stack((h,f))
    pulses = []
    while len(wave)>1:
        v = wave[-1]/np.linalg.norm(wave[-1])
        p = np.outer(v,v.conj())
        pulses.append(p)
        wave = wave[:-1]@(np.eye(2)-p).T+wave[1:]@p.T
    return wave[0]/np.linalg.norm(wave[0]), pulses[::-1]


def propagate(prog,x,a,bad=False):
    v,ps = prog
    wave = np.tile(v,(len(x),1))
    for j,p in enumerate(ps):
        u = (x-1)*2*a/len(ps)
        if bad and j==0:
            u = u*1.02
        wave += np.expm1(1j*u[:,None])*(wave@p.T)
    assert max(abs((abs(wave)**2).sum(axis=1)-1))<1e-10
    return abs(wave[:,1])**2


def single(x,a):
    # Constant drive perpendicular to detuning. Prepare along the drive.
    z = a*(x-1)
    return (z*np.sinc(np.hypot(np.sqrt(pi*pi-a*a),z)/pi))**2


def price(n,a,t):
    corr = (a/n)**2/6*(1/np.sin(a*ceil(n/2)/n)+2/(1-np.cos(a)))
    return corr,(t/n)**2/6


points = np.linspace(0,2,513)
for frac in (.48,1.,1.63,2.):
    a = pi*frac/2
    for n in (2,4,8,16,32,64):
        c,ext = alternating(n,a)
        g = abs(series(c,a*(points-1)/n))
        assert max(g[::256])<1.e-10
        if frac==2.:
            assert max(abs(g-abs(np.sin(pi*points))))<1.e-10
        corr,err = price(n,a,a/2)
        upper = min(1.,g[128]*(1+corr)+corr+err)
        results.append(dict(width_pi=frac,degree=n,pulses=2*n,first_outer=n*ext[1],
                            gap_peak=abs(series(c,ext[0])),midpoint=g[128]**2,
                            upper=upper**2,single=single(.5,a),zero=max(g[::256])))
        if n in (2,4,8,16) and frac<2:
            for pos in (.5,.27):
                t = pos*a
                ref = abs(series(c,t/n))
                lo,hi = [general_lp(n,a,t,k*n) for k in (64,256)]
                assert abs(hi-ref)<1e-4
                meshes.append(dict(width_pi=frac,degree=n,offset=pos,amplitude=ref,
                                   coarse=lo,fine=hi,error=abs(hi-ref)))
        if frac==1. and n in (2,4,8,16):
            prog = synthesize(c,ext)
            ini,ps = prog
            for j,p in enumerate([np.outer(ini,ini.conj())]+ps):
                controls.append(dict(degree=n,step=j,p00=p[0,0].real,p01r=p[0,1].real,
                                     p01i=p[0,1].imag,p11=p[1,1].real))
            out = propagate(prog,points,a)
            fault = propagate(prog,points,a,True)
            full = np.linspace(-2*n,2*n,2001)+1.
            residual = max(abs(propagate(prog,full,a)-series(c,a*(full-1)/n)**2))
            assert residual<1.e-8 and max(abs(out-g*g))<1e-8
            assert max(abs(out-propagate(prog,points+4*n,a)))<1e-10
            p0,p1 = single(.5,a),out[128]
            gap = p1-p0
            margin = gap/2-.0005
            threshold = (p0+p1)/2
            def rel(p):
                return threshold*log(threshold/p)+(1-threshold)*log((1-threshold)/(1-p))
            need = ceil(log(20)/min(rel(p0+.0005),rel(p1-.0005))) if margin>0 else ""
            trials.append(dict(degree=n,circuit_error=residual,period=4*n,
                               max_endpoint=max(out[::256]),fault=max(fault[::256]),
                               constant=p0,pulse=p1,gap=gap,bias=.0005,threshold=threshold,chernoff=need,
                               launches=ceil(log(20)/(2*margin**2)) if margin>0 else ""))
            if n==4:
                for i,x in enumerate(points):
                    scans.append(dict(x=x,sequence=out[i],constant=single(x,a),
                                      fault=fault[i],two_zeros=np.cos(np.hypot(
                                      np.sqrt(3)*pi/4,a*(x-.5)))**2))
assert single(.5,0.)==0
for tag,tab in (("data",results),("lp",meshes),("controls",controls),
                ("scan",scans),("trials",trials)):
    save(name+"-"+tag,tab)

fig,(a,b) = figure(name,"One two-state probe can be dark at three calibrated shifts",(11.1,4.2))
a.plot(points,[v["sequence"] for v in scans],color=blue,label="Eight controlled rotations")
a.plot(points,[v["constant"] for v in scans],color=orange,ls="--",label="Fixed transverse drive")
a.set(xlabel="Shift in calibrated units",ylabel="Warning probability",
      title="Two gaps at a half-cycle",xlim=(0,2),xticks=[0,.5,1,1.5,2])
a.set_ylim(-.0004,1.42*max(v["sequence"] for v in scans))
a.legend(loc="upper center",fontsize=9)
d = [p for p in results if p["width_pi"]==1.]
ns = [v["pulses"] for v in d]
b.semilogx(ns,[v["midpoint"] for v in d],"o-",base=2,color=blue,label="Attained")
b.semilogx(ns,[v["upper"] for v in d],"s--",base=2,color=green,label="Upper bound")
b.set(xlabel="Controlled rotations",ylabel="Midpoint probability",
      title="Bounds on the best midpoint response",xticks=ns,xticklabels=ns)
b.set_yscale("log")
b.set_yticks([.007,.01,.02,.04,.08,.16],[".007",".01",".02",".04",".08",".16"])
b.minorticks_off()
b.legend(fontsize=9)
b.grid(alpha=.15)
finish(fig,name)
