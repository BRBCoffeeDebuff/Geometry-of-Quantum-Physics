"""Ordinary addition of two blurred readings. Mixture densities and independent FFT checks."""
from math import exp, log, comb, factorial, ceil, sqrt
from scipy.special import ndtr
from scipy.stats import poisson
from scipy.signal import fftconvolve
from scipy.interpolate import BSpline
from common import np, save, figure, finish, blue, orange, green, gray

name = "justadd"
seed = 82011
rng = np.random.default_rng(seed)
top = 32
sigma = .8
drift = sigma*sigma*log(2)
assert poisson.sf(top,4) < 1.e-17


def atoms(model, t):
    if model == "one":
        k = np.arange(top+1)
        return k,poisson.pmf(k,t)
    # A Poisson number of equiprobable payments of 1 and 1.5
    p = np.zeros(3*top+1)
    for n in range(top+1):
        mass = exp(-t)*t**n/factorial(n)
        for k in range(n+1):
            p[2*n+k] += mass*comb(n,k)*.5**n
    return .5*np.arange(len(p)),p


def triangle(model,t,d,w,x):
    # d independent triangular errors and t independent dim contributions
    h = w/2
    n = 2*d
    if model == "continuous":
        # Uniform [0,1] signals. Reflect at the midpoint to tame cancellation.
        r = np.minimum(x,t+n*h-x)
        p = np.zeros_like(x)
        power = t+n-1
        for j in range(t+1):
            for k in range(n+1):
                p += (-1)**(j+k)*comb(t,j)*comb(n,k)*np.maximum(r-j-k*h,0)**power
        return np.maximum(0.,p)/(h**n*factorial(power))
    shift,prob = atoms(model,t)
    B = BSpline.basis_element(np.arange(n+1),extrapolate=False)
    p = np.zeros_like(x)
    for z,a in zip(shift,prob):
        if a==0:
            continue
        i,j = np.searchsorted(x,[z,z+n*h])
        u = np.clip((x[i:j]-z)/h,0,n)
        p[i:j] += a*B(u)/h
    return p


def quad(model,w,d,order):
    jump = [0.,1.,1.5][["continuous","one","two"].index(model)]
    points = np.arange(5) if jump==0 else np.arange(int(2*top*jump)+1)/2
    knots = np.unique(np.round(np.concatenate([points+i*w/2 for i in range(2*d+1)]),13))
    t,a = np.polynomial.legendre.leggauss(order)
    x = ((knots[1:]+knots[:-1])[:,None]+np.diff(knots)[:,None]*t)/2
    weights = np.diff(knots)[:,None]*a/2
    A,B = [triangle(model,d*k,d,w,x.ravel()) for k in [1,2]]
    assert max(abs(weights.ravel()@v-1.) for v in [A,B]) < 1.e-10
    return weights.ravel()@np.sqrt(A*B)


def fft_check(model,w):
    # Independently discretize the signals on the 1/5000 grid, convolve with the
    # triangular density once per reader, then self-convolve whole reports.
    n = 5000
    k = round(w*n)
    j = np.arange(k+1)
    noise = np.minimum(j,k-j)*4./(k*k)
    if model == "continuous":
        raw = np.ones(n+1)/n
        raw[[0,-1]] *= .5
    else:
        raw = np.zeros((1 if model=="one" else 3)*top*n+1)
        one = model=="one"
        raw[0] = exp(-1.)
        for z in range(1,2*(len(raw)-1)//n+1):
            a = z*n//2
            if z>=2:
                raw[a] = raw[a-n]*(2 if one else 1)/z
            if z>=3 and not one:
                raw[a] += raw[a-3*n//2]*1.5/z

    def conv(p,q):
        v = fftconvolve(p,q)
        return np.where(v>2.e-19,v,0.)
    def overlap(p,q):
        k = min(len(p),len(q))
        return np.sqrt(p[:k]*q[:k]).sum()
    A,B = conv(raw,noise),conv(conv(raw,raw),noise)
    return overlap(A,B)**2,overlap(conv(A,A),conv(B,B))


rows,checks = [],[]
for model in ["one","two","continuous"]:
    for w in [.2,.3,.4,.48,.5,.52,.6,.7,.8,.9,1.,1.1,1.2]:
        pair,total = [np.array([quad(model,w,1,k)**2,quad(model,w,2,k)]) for k in (56,112)]
        err = max(abs(pair-total))
        assert err<1.e-6,(model,w,err)
        a,b = total
        assert a <= b+1.e-8
        if model=="one" and w<=.5:
            assert abs(a-exp(-(sqrt(2)-1)**2))<1.e-10 and abs(b-a)<1.e-10
        rows.append(dict(model=model,width=w,pair=a,total=b,gap=b-a,refinement=err))
        if w in [.4,.5,.8]:
            p,q = fft_check(model,w)
            assert max(abs(a-p),abs(b-q))<1.e-6,(model,w,a-p,b-q)
            checks.append(dict(model=model,width=w,fft_pair=p,fft_total=q,
                               error=max(abs(a-p),abs(b-q)),step=1/5000))
save(name+"-data",rows)
save(name+"-checks",checks)


def mixture(t,d,shift,x):
    s = sqrt(d)*sigma
    k = np.arange(top+1)
    p = poisson.pmf(k,t)
    result = np.zeros_like(x)
    for i,m in zip(k,p):
        result += m*np.exp(-.5*((x-t*shift-i)/s)**2)
    return result/(sqrt(2*np.pi)*s)


def overlap(shift,dx):
    x = np.arange(-20,60,dx)
    def r(d):
        a,b = [mixture(t,d,shift,x) for t in [d,2*d]]
        return dx*np.sqrt(a*b).sum()
    return np.array([r(1)**2,r(2)])


def exceed(t,shift):
    k = np.arange(top+1)
    return poisson.pmf(k,t)@ndtr((k+t*shift-2)/(sqrt(2)*sigma))


gaussian = []
for scale in [0.,.2,.4,.6,.8,1.,1.2,1.4,1.6,1.8,2.]:
    shift = drift*scale
    x,y = overlap(shift,1/64)
    err = max(abs(overlap(shift,1/32)-[x,y]))
    assert err<1.e-6 and y>=x-1.e-10
    if scale==1.:
        assert abs(y-x)<1.e-11
        # At this shift the exact tilt is c=log 2 on the real line.
        z = np.linspace(-3,10,501)
        ratio = np.log(mixture(2,1,shift,z)/mixture(1,1,shift,z))
        assert np.ptp(ratio-log(2)*z)<1.e-10
    gaussian.append(dict(offset=shift,scale=scale,pair=x,total=y,gap=y-x,
                         refinement=err,dim=exceed(2,shift),bright=exceed(4,shift)))
save(name+"-gaussian",gaussian)

# Without doubling, two opposite tilts of the meter law produce exact sufficiency.
z = np.arange(2001)/2000
j = 4*np.minimum(z,1-z)/2000
u = np.arange(4001)/2000
ctrl = []
for slope in [.5,1.,3.,5.]:
    A,B = [np.convolve(j,j*np.exp(c*z)/(j@np.exp(c*z))) for c in [-slope,slope]]
    x,y = np.sqrt(A*B).sum()**2,np.sqrt(np.convolve(A,A)*np.convolve(B,B)).sum()
    assert abs(x-y)<1.e-11
    ctrl.append(dict(slope=slope,pair=x,total=y,dim_mean=u@A,bright_mean=u@B,
                     doubling_mean_residual=u@B+j@z-2*u@A))
save(name+"-tilt",ctrl)

p0,p1 = [gaussian[i]["dim"] for i in [0,5]]
cut = (p0+p1)/2
N = ceil(log(100)/(2*((p1-p0)/2-.005)**2))
trials = []
for i,bias in [(0,.005),(5,-.005)]:
    prob = gaussian[i]["dim"]
    reps = 30000
    z = rng.binomial(N,prob+bias,size=reps)/N
    trials.append(dict(offset=gaussian[i]["offset"],dim=prob,bright=gaussian[i]["bright"],
                       N_pairs=N,bias=bias,reject_above=cut,seed=seed,reps=reps,
                       rejected=np.mean(z>cut),sd=z.std(ddof=1)))
save(name+"-trials",trials)

fig,(a,b) = figure(name,"How much does ordinary addition hide?",(11.3,4.55))
for m,l,c in [("one","One size",blue),("two","Sizes 1 and 1.5",orange),
              ("continuous","Uniform amount",green)]:
    r = [v for v in rows if v["model"]==m]
    a.plot([v["width"] for v in r],[v["gap"] for v in r],".-",color=c,label=l)
a.axvline(.5,color=gray,lw=1.2,ls=":")
a.set(title="Bounded triangular meter error",xlabel="Full width of one error interval",
      ylabel="Increase in overlap after addition")
a.legend(fontsize=9,loc="upper right",facecolor="white",frameon=True,framealpha=1,edgecolor="white")
b.plot([r["offset"] for r in gaussian],[r["gap"] for r in gaussian],"o-",color=blue)
b.axvline(drift,color=gray,ls=":",lw=1.2)
b.set(title="Gaussian error and a steady extra payment",
      xlabel="Extra payment per unit intensity",ylabel="Increase in overlap after addition")
b.text(.5,.86,r"Exact agreement at $0.8^2\log 2$",ha="center",transform=b.transAxes,
       bbox=dict(facecolor="white",edgecolor="white"))
finish(fig,name)
