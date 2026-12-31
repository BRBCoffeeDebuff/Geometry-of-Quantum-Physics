"""Strength-limited adaptive QND comparison. Time in launch decay units."""
from math import acosh, ceil, cosh, erf, exp, floor, log, pi, sinh, sqrt, tanh
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad_vec
from regions import save
from watch import probe

TIMES = (.5,.15,1.5)
LIMITS = (4.,2.,8.,16.,64.,256.,1024.)
SEED, N = 261700, 100000


def series(a,v,n=160):
    """C, active overlap, physical fraction still monitoring, remaining contrast gap."""
    k = (np.arange(n)+.5)*pi/a
    b = np.exp(-.5*v*(1+k*k))*(2/a)
    sign = (-1.)**np.arange(n)
    q = b/(1+k*k)
    return np.array([1/cosh(a)+sum(q*sign/k),sum(b*sign/k),
                     cosh(a)*sum(q*sign*k),sum(q)])


def density(y,a,v,n=16):
    out = 0.
    for j in range(-n,n+1):
        out += np.exp(-.5*(y-4*a*j)**2/v)-np.exp(-.5*(y-(4*j+2)*a)**2/v)
    return out/sqrt(2*pi*v)


def images(a,v,n=16):
    c = 1/cosh(a)
    d = tanh(a)
    def integrand(y):
        return 2*density(y,a,v,n)*exp(-v/2)*np.array([
            1-c*cosh(y),1.,cosh(y),d*cosh(y)-sinh(y),
            (a*d*cosh(y)-y*sinh(y))/2])
    vals,err = quad_vec(integrand,0.,a,epsabs=1.e-12,epsrel=1.e-12)
    vals[0] += c
    return vals[:4],a*d/2-vals[4],err


def plan(t,L):
    a,d = acosh(exp(t)),sqrt(1-exp(-2*t))
    def eq(v):
        z,active,*_ = series(a,v)
        return z-L*active
    v = brentq(eq,.001*a*a,40.,xtol=1.e-14)
    ref = series(a,v)
    z,active,still,gap = ref
    test,work,err = images(a,v)
    diff = max(abs(test-ref))
    refine = max(abs(images(a,v,8)[0]-test))
    assert max(diff,refine,abs(z/active-L),abs(tanh(a)-d)) < 1.e-9
    assert 0< -log(z) < t and 0 < gap < d
    assert 0<still<1 and 0<work<a*d/2
    remaining = t+log(z)
    assert abs(z*exp(-remaining)-exp(-t))<1.e-12
    k = pi/(2*a)
    delta = d*d/(96*L)
    assert delta<t
    lower = exp(-2*t)*np.expm1(2*delta)/(10*d)
    assert lower < gap <= d*still+1.e-12
    return dict(t=t,cap=L,a=a,u_switch=v,switch=-log(z),still_active=still,
                actual_peak=z/active,mean_work=work+remaining,
                ideal_mean_work=a*d/2,contrast=d-gap,ceiling=d,independent=erf(sqrt(t)),
                exact_gap=gap,all_strategy_lower=lower,scaled_gap=L*gap,
                asymptotic_gap=exp(-t)*k/(1+k*k),scaled_tail=L*still,
                asymptotic_tail=k*k/(1+k*k),image_error=diff,refinement=refine,
                estimated_quad_error=err)


def lattice(t,L,m):
    # Definite A and B inputs in separate rows. Cumulative coherence uses
    # products of Kraus amplitudes for complete record strings, including stops.
    a = acosh(exp(t))
    h = a/m
    operators,gain,_ = probe(h)
    pay = -log(gain)
    mat = np.array([np.diag(w) for w in operators])
    probs = mat**2
    probs /= probs.sum(axis=0)
    p = np.zeros((2,2*m+1))
    p[:,m] = 1.
    coherence = p[0].copy()
    work = 0.
    time = 0.
    peak,n = 0.,0
    while True:
        # On subthreshold records continue with the same fresh probe.
        proposed = coherence.copy()
        proposed[1:-1] = 0.
        for k,s in enumerate((slice(2,None),slice(None,-2))):
            proposed[s] += np.prod(mat[k])*coherence[1:-1]
        next_time = -log(sum(proposed))
        local_rate = pay/(next_time-time)
        if local_rate>L or next_time>=t:
            break
        spent = pay*p[0,1:-1].sum()
        q = p.copy()
        q[:,1:-1] = 0.
        q[:,2:] += probs[0,:,None]*p[:,1:-1]
        q[:,:-2] += probs[1,:,None]*p[:,1:-1]
        p,coherence,time = q,proposed,next_time
        work += spent
        peak = max(peak,local_rate)
        n += 1
        assert n<100*m*m
    yes = p[:,m+1:].sum(axis=1)+.5*p[:,m]
    observed = yes[0]-yes[1]
    assert np.max(abs(p.sum(axis=1)-1))<1.e-10
    match = abs(sum(coherence)*exp(-(t-time))-exp(-t))
    assert match<1.e-10 and abs(sum(yes)-1)<1.e-10
    return dict(t=t,cap=L,half_steps=m,probes=n,step=h,peak=max(1.,peak),
                switch=time,work=work+t-time,contrast=observed,calibration_error=match)


def draw(a,v,sgn,rng):
    # Independent image calculation of the survival mass. For the surviving
    # density propose an endpoint with drift, then accept by Brownian bridge survival.
    active = images(a,v)[0][2]
    n = rng.binomial(N,active)
    exited = N-n
    high = int(rng.binomial(exited,(1+sgn*tanh(a))/2))
    left = n
    yes = 0
    while left>0:
        y = rng.normal(sgn*v,sqrt(v),max(500,3*left))
        y = y[abs(y)<a]
        if not len(y):
            continue
        prob = density(y,a,v)*sqrt(2*pi*v)*np.exp(.5*y*y/v)
        assert min(prob)>-1.e-10 and max(prob)<1+1.e-10
        accepted = y[rng.random(len(y))<prob][:left]
        yes += int(sum(accepted>0))
        left -= len(accepted)
    return dict(path="A" if sgn==1 else "B",seed=SEED,N=N,stopped=exited,
                yes_stopped=high,yes_active=yes,yes_total=high+yes,rate=(high+yes)/N)


def design(row):
    rng = np.random.default_rng(SEED)
    rates = [draw(row["a"],row["u_switch"],sgn,rng) for sgn in (1,-1)]
    save("adaptive-rates",rates)
    est = rates[0]["rate"]-rates[1]["rate"]
    upper = erf(sqrt(.505))
    width = 2*(sqrt(log(400)/(2*N))+.002)
    excess = row["contrast"]-upper
    assert excess>0
    need = floor(log(400)/(2*(excess/4-.002)**2))+1 if excess>.008 else None
    return dict(contrast=row["contrast"],estimate=est,upper_independent=upper,radius=width,
                lower=est-width,margin=est-width-upper,sufficient_size=need)


if __name__=="__main__":
    data = [plan(t,L) for t in TIMES for L in LIMITS]
    save("adaptive-cost",data)
    print(data[0])
    decision = design(data[0])
    save("adaptive-decision",[decision])
    print(decision)
    probes = []
    for m in (16,32,64,128):
        r = lattice(*[TIMES[0],LIMITS[0]],m)
        for key in ("contrast","switch"):
            r[key+"_error"] = r[key]-data[0][key]
        probes.append(r)
        print(r)
    save("adaptive-steps",probes)
