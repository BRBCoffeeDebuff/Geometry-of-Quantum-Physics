"""A fixed action per mark, cumulative input, and the store needed for one time record."""
import math
from collections import Counter
import numpy as np
from scipy.optimize import linprog
from join import save

RNG = np.random.default_rng(270700)
TOL = 1.e-10
N = 200_000


def capacity(rows):
    # x is the sorted list of cumulative fractions. Return the required span and preload.
    n = rows.shape[1]
    post = rows*n-np.arange(1,n+1)
    return 1+np.ptp(post, axis=1), -np.min(post, axis=1)


def solve_record(x):
    # LP variables store size, preload, pre- and post-release levels at each event.
    n = len(x)
    eye = np.eye(2+2*n)
    b, s = eye[:2]
    constraints, rhs = [], []
    prev, last = s, 0.
    for i,t in enumerate(x):
        before, after = eye[2+2*i:4+2*i]
        constraints.extend((before-prev, after-before))
        rhs.extend(((t-last)*n,-1.))
        prev, last = after,t
    constraints.append(s-prev)
    rhs.append((1-last)*n)
    result = linprog(b, A_ub=eye[1:]-b, b_ub=np.zeros(2*n+1),
                     A_eq=constraints, b_eq=rhs, bounds=(0,None), method='highs')
    assert result.success
    return result.fun, result.x[1]


def feasibility():
    cases = [(1.,), (.4,), (.25,.75), (.9,.9), (0.,1.), (.1,.2),
             (1.e-5,.99999), (.15,.40,.51,.70,.85), (.25,)*8]
    tab, sums = [], []
    rad = np.sqrt(np.log(2*5/.01)/(2*N))
    for n in (2,3,4,8,5):
        times = np.sort(RNG.random((N,n)),axis=1)
        cases.extend(times[:6])
        b, _ = capacity(times)
        for size in (5000, 50000, N):
            for level in (1.,1.25,1.5,1.75,2.):
                exact = math.factorial(n)*((level-1.)/n)**(n-1)
                rate = np.mean(b[:size]<=level)
                sums.append(dict(n=n, launches=size, store=level, probability=exact, observed=rate,
                                 difference=rate-exact, final_radius=rad))
                if size==N:
                    assert abs(rate-exact)<rad
    for row in cases:
        x = np.array(row)
        b,s = capacity(x[None,:])
        bb,ss = solve_record(x)
        assert max(abs(b[0]-bb),abs(s[0]-ss))<TOL
        tab.append(dict(n=len(row), positions=' '.join(format(v,'.15g') for v in x),
                        span=b[0], initial=s[0], lp_size=bb, lp_initial=ss))
    print('Maximum store error', max(abs(r['span']-r['lp_size']) for r in tab))
    print('Maximum final probability error', max(abs(r['difference']) for r in sums if r['launches']==N))
    save("wheel-constraints",tab)
    save("wheel-feasibility",sums)


def direct(x, n, preload):
    # Update a physical accumulator with the strength added in each small interval.
    s = preload
    marks, levels = [], []
    for j, gain in enumerate(np.diff(x)):
        s += n*gain
        while s>=1.:
            marks.append(x[j+1])
            s -= 1.
        levels.append(s)
    assert abs(preload-s)<TOL and len(marks)==n and min(levels)>=0 and max(levels)<1.
    return np.array(marks)


def wheel():
    tests, sources = [], []
    for n in (1,2,5):
        for label,u in [('uniform',.3711),('biased',.3711**.5),('fixed',.5)]:
            for m in (32,128,512,2048,8192):
                t = np.linspace(0,1,m+1)
                x = t*t*(3-2*t)
                got = direct(x,n,u)
                expected = (np.arange(1,n+1)-u)/n
                err = np.max(abs(got-expected))
                assert np.min(got-expected)>=-TOL and err<=np.max(np.diff(x))+TOL
                tests.append(dict(n=n,start=label,preload=u,steps=m,max_error=err,
                                  mesh_bound=np.max(np.diff(x)),computed_store=capacity(got[None,:])[0][0]))
        u = RNG.random((N,1))
        for label,offset in [('uniform',u),('biased',u**.5),('fixed',u*0+.5)]:
            # Look at the first quarter of the first delivered unit.
            count = (offset[:,0]+.25>=1.)
            sources.append(dict(n=n,start=label,launches=N,early_chance=count.mean(),
                                exact={'uniform':.25,'biased':1-.75**2,'fixed':0.}[label]))
    save("wheel-mesh", tests)
    save("wheel-angle", sources)


def thresholds(model,n,rng):
    if not n:
        return np.array([])
    if model=='wheel':
        return (np.arange(1,n+1)-rng.random())/n
    if model=='quantum':
        # Sampling from a single occupied temporal mode.
        return np.sort(rng.random(n))
    if model=='large':
        # Independent generator: a uniform point on the simplex of n+1 spacings.
        gaps = rng.exponential(size=n+1)
        x = np.cumsum(gaps[:-1])/gaps.sum()
        # Prepare the lossless store and verify each pulse.
        s = -np.min(n*x-np.arange(1,n+1))
        rest = s
        for dx in np.diff(np.r_[0.,x]):
            rest += n*dx
            assert 1.-TOL<=rest<=n+TOL
            rest -= 1.
        assert abs(rest+n*(1-x[-1])-s)<TOL
        return x
    if model=='powered':
        # External drive may supply a pair only 0.12 of a pulse apart.
        return rng.uniform(.05,.75)+np.arange(n)*.12
    raise ValueError(model)


def detection(events,rng):
    # Loss and effective dark marks act after proposed releases.
    kept = events[rng.random(len(events))<.8]
    dark = rng.random(rng.poisson(.001))
    triggers = np.sort(np.r_[kept,dark])
    live = []
    for t in triggers:
        if not live or t-live[-1]>=.02:
            live.append(t)
    # Allow a padded time gate and map to the nearest physical endpoint.
    times = np.sort(np.clip(np.array(live)+rng.uniform(-.005,.005,len(live)),0.,1.))
    return times


def hardware():
    rng = np.random.default_rng(270701)
    total = 10000
    bound = .01+.002+.003
    clean_rate = (.93**2-.79**2)
    floor = .99*clean_rate*.79**2-.002-.003
    radius = math.sqrt(math.log(100)/(2*total))
    need = math.ceil((math.sqrt(math.log(100))+math.sqrt(math.log(20)))**2 /
                     (2*(floor-bound)**2))
    print('Null cap',bound,'quantum lower',floor,'required n',need)
    detail, results, dist = [], [], []
    for model in ('wheel','quantum','large','powered'):
        table = Counter()
        diffs = []
        for _ in range(total):
            draw = rng.random()
            n = 0 if draw<.003 else 1 if draw<.006 else 3 if draw<.01 else 2
            x = thresholds(model,n,rng)
            t = detection(x,rng)
            d = t[1]-t[0] if len(t)==2 else -1.
            if d>=0:
                diffs.append(d)
            table[n,len(t),int(.05<d<.23)] += 1
        for (n,j,flag),v in sorted(table.items()):
            detail.append(dict(model=model,input=n,recorded=j,score=flag,launches=v))
        def subtotal(test):
            return sum(v for (n,j,f),v in table.items() if test(n,j,f))
        k = subtotal(lambda n,j,f:f)
        m = [subtotal(lambda n,j,f:min(j,3)==y) for y in range(4)]
        assert sum(m)==total and m[2]==len(diffs)
        results.append(dict(model=model,n=total,zero=m[0],one=m[1],two=m[2],more=m[3],
                            scored=k,rate=k/total,lower=k/total-radius,store_upper=bound,
                            quantum_lower=floor, reject=int(k/total-radius>bound),sufficient=need))
        hist,edges = np.histogram(diffs,bins=np.arange(101)/100)
        for j,v in enumerate(hist):
            dist.append(dict(model=model,low=edges[j],high=edges[j+1],count=v,rate=v/total))
        print(model,m,k,'scores')
    save("wheel-detector",detail)
    save("wheel-test",results)
    save("wheel-gaps",dist)


if __name__=='__main__':
    feasibility()
    wheel()
    hardware()
