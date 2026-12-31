"""64K. Positive excursions at two symmetric tilt settings."""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.stats import binom

n, target, reps, k0 = 1024, 54, 64, 11
d, H = 4 + 3*1.024, 2 + 2 + 1.024
rate = 1/(3*H)
rng = np.random.default_rng(64011)
p0 = np.exp(-rate*(target-d))
size = binom.sf(k0-1,reps,p0)


def walk(l=.75, r=.25):
    # Distribution below the wall. Include zero increments from missing pulses.
    q = np.zeros(target)
    q[0] = 1.
    first = [0.]
    for _ in range(n):
        first.append(q[-1]*l)
        u = np.zeros(len(q)+3)
        u[:len(q)] += r*q
        u[3:] += (1-l-r)*q
        u[4:] += l*q[:-1]
        q = u
    assert abs(q.sum()+sum(first)-1) < 1.e-10
    return np.cumsum(first)


def renewal():
    # Positive jumps equal one. Occupation at target is first hit convolved
    # with return to zero after the hit. Only multiples of 4 can return.
    j = np.arange(n+1)
    occ = binom.pmf((j-target)/4,j,.25)
    ret = binom.pmf(j/4,j,.25)
    hit = np.zeros(n+1)
    for i in range(1,n+1):
        hit[i] = occ[i] - hit[:i] @ ret[i:0:-1]
    assert np.min(hit) >= -1.e-12
    return hit.cumsum()


photon = walk()
other = renewal()
assert np.max(abs(photon-other)) < 1.e-9
assert size < .01 and binom.sf(k0-1,reps,photon[-1]) > .95
save("twotilts-check", [dict(rate=rate,H=H,allowance=d,p_null=p0,size=size,
    p_ideal=photon[-1],renewal=other[-1],power=binom.sf(k0-1,reps,photon[-1]))])
rows = []
for degrees in [0,2,5,8,12]:
    for eta_l,eta_r in [(1.,1.),(.99,.99),(.90,.90),(.98,1.),(1.,.98)]:
        p = .5+.25*np.cos(2*np.radians(degrees))
        val = walk(eta_l*p,eta_r*(1-p))[-1]
        rows.append(dict(tilt_input_deg=degrees,eta_l=eta_l,eta_r=eta_r,
                         hit=val,reject=binom.sf(k0-1,reps,val)))
save("twotilts-data",rows)

grid = []
for m in [40,160,640,2560]:
    # Elliptical inputs and multiple energies, direct projection.
    t = np.linspace(0,np.pi/2,m+1)
    err, maximum, too_large = 0., -1., -1.
    for total in [0,.7,2,H]:
        for ph in np.linspace(0,np.pi,13):
            u = np.sqrt(total)*np.cos(t)
            v = np.sqrt(total)*np.sin(t)*np.exp(1j*ph)
            steps = []
            for x in [np.pi/6,-np.pi/6]:
                l = abs(u*np.cos(x)+v*np.sin(x))**2
                r = abs(-u*np.sin(x)+v*np.cos(x))**2
                steps.append(l-3*r)
                err = max(err,max(abs(l+r-total)))
            f = np.mean(np.exp(rate*np.array(steps)),axis=0)
            exact = np.exp(-2*rate*abs(v)**2)*np.cosh(2*np.sqrt(3)*rate*u*v.real)
            err = max(err,max(abs(f-exact)))
            maximum = max(maximum,np.max(f))
            too_large = max(too_large,np.max(np.mean(np.exp(1.15*rate*np.array(steps)),axis=0)))
    assert maximum <= 1+1.e-10 and err < 1.e-10 and too_large > 1
    grid.append(dict(intervals=m,error=err,max_factor=maximum,oversize_rate=too_large))
save("twotilts-steps",grid)


def simulate(mode, count=12000):
    s, best = np.zeros(count),np.zeros(count)
    bad = np.zeros(count,dtype=bool)
    stores = np.zeros((2,count))
    for _ in range(n):
        if mode == 'adaptive':
            t = np.where(s>10,.035,.09)
        else:
            t = np.zeros(count)
        a = (2*rng.integers(2,size=count)-1)*np.pi/6
        if mode in ['photon','impure']:
            number = np.ones(count,dtype=int)
            if mode == 'impure':
                number = rng.choice(3,count,p=[.02,.95,.03])
                number = rng.binomial(number,.99)
            l = rng.binomial(number,np.cos(a)**2)
            r = number-l
        else:
            if mode == 'leak':
                t = a
            if mode == 'fixed':
                t = np.pi/6
                a[:] = np.pi/6
            total = 2 if mode == 'adaptive' else 1
            incoming = total*np.array([np.cos(t-a)**2,np.sin(t-a)**2])
            if mode == 'saving':
                stores += incoming
                l,r = np.floor(stores+1.e-12)
                stores -= np.stack([l,r])
                assert np.min(stores)>-1.e-9
            else:
                l,r = incoming
        s += l-3*r
        bad |= (l+r > 2+1.e-10)
        best = np.maximum(s,best)
    hit = ((best>=target)&~bad).mean()
    return dict(mode=mode,blocks=count,hit=hit,mc_se=np.sqrt(hit*(1-hit)/count),
                mean_peak=best.mean(),bad=bad.mean())


cases = [simulate(m) for m in ['photon','impure','adaptive','saving','fixed','leak']]
assert abs(cases[0]['hit']-photon[-1]) < 5*cases[0]['mc_se']
save("twotilts-trials",cases)

fig,(a,b) = figure("twotilts","The best common tilt leaves no room for wave fluctuations")
x = np.linspace(-60,60,301)
curves = []
for angle,col in [(30,blue),(-30,green)]:
    f = np.cos(np.radians(x-angle))**2
    a.plot(x,f,color=col,label=f"{angle:+}° analyzer")
    curves.append(f)
a.plot(x,np.mean(curves,axis=0),color=orange,lw=2.5,label="Average")
a.scatter([0],[.75],color=orange,zorder=10)
a.set(xlabel="Input polarization angle (degrees)",ylabel="Fraction entering L",ylim=(-.04,1.04))
a.legend(fontsize=8,loc="lower center")
b.plot(photon,color=orange,lw=2.6,label="Horizontal photon")
b.plot(walk(.75*.9,.25*.9),ls='--',color=green,label="90% capture")
b.axhline(p0,color=blue,label="Wave upper bound")
b.set(xlabel="Launches so far in a block",ylabel="Probability of reaching 54",ylim=(0,.36))
b.legend(fontsize=9)
finish(fig,"twotilts")
