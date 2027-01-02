"""89C. Direct null equations, continuous imitation and independent path sums."""
from math import comb, ceil, log
from mpmath import mp
from scipy.optimize import linprog
from scipy.special import roots_legendre
from common import np, save, figure, finish, blue, orange, green, gray

name = "shortangles"
data, coefs, densities, fits, trials = [], [], [], [], []


def cosine_sum(theta, coeff, x):
    return mp.fdot(coeff, [mp.cos(t*x) for t in theta])


def solve(m, kind, digits):
    with mp.workdps(digits):
        r = [mp.mpf(j)/(2*m) for j in range(1, 2*m+1)]
        if kind == "irregular":
            r = [(x+x*x)/2 for x in r]
        if kind == "cluster":
            r = [(3+x/10)/10 for x in r]
        th = [mp.zero] + [x*mp.pi for x in r]
        mat = mp.matrix([[mp.cos(t*n) for t in th] for n in range(m+1)]
                        + [[-t*mp.sin(t*n) for t in th] for n in range(1, m)])
        c = list(mp.lu_solve(mat[:, :-1], -mat[:, 2*m])) + [mp.one]
        c = [x/mp.fsum(map(abs, c)) for x in c]
        if cosine_sum(th, c, mp.mpf('.5')) < 0:
            c = [-x for x in c]
        return th, c, max(map(abs, mat*mp.matrix(c)))


mp.dps = 170
for m in (1, 2, 3, 7):
    for kind in ("regular", "irregular", "cluster"):
        _, lo, _ = solve(m, kind, 105)
        theta, c, res = solve(m, kind, 165)
        diff = max(abs(a-b) for a,b in zip(lo,c))
        grid = [mp.mpf(j)/32 for j in range(1, 32*m) if j % 32]
        vals = [cosine_sum(theta,c,x) for x in grid]
        error = mp.zero
        if kind == "regular":
            def poly(x):
                y = mp.cos(theta[1]*x)
                return ((1-y)*(y-mp.cos(theta[1]*m))
                        *mp.fprod((y-mp.cos(theta[1]*n))**2 for n in range(1,m)))
            ratio = vals[0]/poly(grid[0])
            error = max(abs(v/(ratio*poly(x))-1) for v,x in zip(vals,grid))
        assert diff < 1e-20 and res < 1e-100 and min(vals)>0 and error < 1e-20
        data.append(dict(cap=m, family=kind, readings=2*m, nodes=len(grid),
                         max_residual=float(res), precision_change=float(diff),
                         least_off_grid=float(min(vals)), peak=float(max(vals)),
                         poly_relative_error=float(error) if kind=="regular" else ""))
        for j,(t,a) in enumerate(zip(theta,c)):
            coefs.append(dict(cap=m,family=kind,index=j,angle_pi=mp.nstr(t/mp.pi,104),
                              coefficient=mp.nstr(a,104)))

# Interior bumps. Fit at three angles only. Keep normalization as a fourth row.
loc = np.arange(.11,1.9,.02)
radius = .10
angles = np.pi*np.array([0., .27, .69, 1., .88, 2.])
target = np.cos(np.outer(angles, np.arange(3))).mean(axis=1)


def integrate(order):
    t, w = roots_legendre(order)
    w *= np.exp(-1/(1-t*t))
    w /= w.sum()
    x = loc[:,None]+radius*t
    return np.cos(angles[:,None,None]*x)@w, x, w


mom,x,w = integrate(128)
refined,xf,wf = integrate(256)
lp = linprog(np.zeros(len(loc)), A_eq=mom[:4], b_eq=target[:4], method="highs")
assert lp.status == 2  # Retain infeasibility for the first bump family.
for radius in (.10, .02, .01, .005, .002, .05):
    loc = np.linspace(radius*1.01, 2-radius*1.01, 501)
    mom,x,w = integrate(128)
    lp = linprog(np.zeros(len(loc)), A_eq=mom[:4], b_eq=target[:4], method="highs")
    assert lp.status == (2 if radius == .10 else 0)
refined,xf,wf = integrate(256)
keep = np.flatnonzero(lp.x>0)
weights = np.linalg.solve(mom[:4,keep],target[:4])
expect = refined[:,keep]@weights
assert min(weights)>0 and max(abs(expect[:4]-target[:4]))<1e-10
assert abs(expect[4]-target[4])>1e-10
for i,a in zip(keep,weights):
    densities.append(dict(center=loc[i], half_width=radius, mass=a))
for j,angle in enumerate(angles):
    # Compare both orders of a shift and a delay, with a common input frequency.
    freq = 1.21
    signal = (np.exp(-1j*angle*(freq+xf[keep]))-np.exp(-1j*angle*freq))/2
    p = weights@(abs(signal)**2@wf)
    assert abs(p-(1-expect[j])/2)<1e-12
    fits.append(dict(angle_pi=angle/np.pi, fit=j<4, reference=(1-target[j])/2,
                     continuous=p, absolute_difference=abs(p-(1-target[j])/2),
                     quad_change=abs((mom[j,keep]-refined[j,keep])@weights)/2))

# Fold a centered binomial. Compute probabilities without the closed form.
def branch(m,parity,u):
    j = np.arange(parity,4*m+1,2)
    x = abs(j-2*m)/2
    a = np.sqrt([comb(4*m,int(k))/2**(4*m-1) for k in j])
    minus = (np.exp(-1j*np.outer(u,2.3+x))-np.exp(-1j*u[:,None]*2.3))*a/2
    return np.sum(abs(minus)**2,axis=1)


u = np.linspace(0,2*np.pi,513)
for m in range(1,13):
    even, odd = [branch(m,p,u) for p in (0,1)]
    gap = np.sin(u/4)**(4*m)
    mean = (1-np.cos(u/4)**(4*m))/2
    er = max(np.max(abs(even-mean+gap/2)),np.max(abs(odd-mean-gap/2)))
    assert er<1e-12 and abs(odd[-1]-even[-1]-1)<1e-12
    d = 4.**(-m)
    assert abs((odd-even)[:257].max()-d)<1e-12
    # Random processing of the pi bit, tested for both laws without fitting.
    lam = gap[:257]/d
    off = mean[:257]-lam*(1-d)/2
    assert min(off)>-1e-12 and max(off+lam)<1+1e-12
    kernel_err = max(max(abs(row[:257]-off-lam*row[256])) for row in [even,odd])
    assert kernel_err<1e-12 and gap[-1]/d>1
    h = mp.mpf(1)/2
    rel = (h-d)*mp.log(1-2*d)+(h+d)*mp.log(1+2*d)
    lower = int(mp.ceil(mp.mpf('.9')*mp.log(19)/rel))
    trials.append(dict(cap=m, pi_gap=d, even_at_pi=even[256], odd_at_pi=odd[256],
                       path_error=er, pinsker=(81*16**m+399)//400, kernel_error=kernel_err, necessary=lower,
                       sufficient=ceil(2*log(20)*16**m), bias_budget=d/8,
                       sufficient_with_bias=ceil(32*log(20)/9*16**m)))

for tag,rows in (("data",data),("coefficients",coefs),("bumps",densities),
                 ("fit",fits),("trials",trials)):
    save(name+"-"+tag,rows)

fig,(a,b) = figure(name,"Exact integer spacing can be extraordinarily hard to resolve",(10.65,4.15))
uu = np.linspace(0,2*np.pi,321)
ref = (1-np.cos(np.outer(uu,np.arange(3))).mean(axis=1))/2
smooth = (1-(np.cos(uu[:,None,None]*xf[keep])@wf)@weights)/2
a.plot(uu/np.pi,ref,color=blue,label="Integers 0, 1, 2")
a.plot(uu/np.pi,smooth,"--",color=orange,label="Smooth distribution")
a.scatter(angles[1:4]/np.pi,(1-target[1:4])/2,color=green,zorder=6,label="Matched waits")
a.set(xlabel="Wait in half-cycles",ylabel="Warning probability",xlim=(0,2),ylim=(-.02,1.025),
      title="Three exact matches and a failed prediction")
a.legend(loc="upper left",fontsize=9)
j = np.arange(1,10)
b.semilogy(j,[t["necessary"] for t in trials[:9]],"o-",color=blue,label="Necessary, any adaptive waits")
b.semilogy(j,[t["sufficient"] for t in trials[:9]],"s--",color=orange,label="Sufficient at half-cycle")
b.set(xlabel="Maximum shift in calibrated units",ylabel="Fresh launches",
      title="Integer vs half-integer pair, 5% errors")
b.legend(loc="upper left",fontsize=9)
b.grid(alpha=.13)
finish(fig,name)
