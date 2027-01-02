"""64J. Compare two physical energy differences on the same stream."""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.stats import binom

rng = np.random.default_rng(64010)
n, blocks, boundary = 1024, 30000, 129
d = 4 + .001*n


def score(p, r, bad):
    q = (np.maximum(0, abs(p)-d)**2 - (abs(r)+d)**2/3)/n
    return np.where(bad, -7., np.minimum(q, 6.))


def exact():
    # Unrestricted left-right endpoints, and pair endpoints killed at +/-129.
    r = np.arange(1-boundary, boundary)
    surviving = np.zeros(len(r))
    surviving[boundary-1] = 1
    weights = np.array([1.])
    for _ in range(n):
        weights = np.convolve(weights, [.5, .5])
        surviving = np.convolve(surviving,[.5,0,.5],'same')
    # Image sum, translated copies of source and its mirror at the upper wall.
    def unrestricted(j):
        return binom.pmf(.5*(n+j), n, .5)

    image = sum(unrestricted(r + 4*k*boundary) -
                unrestricted(r + (4*k+2)*boundary) for k in range(-4,5))
    assert np.linalg.norm(surviving-image,1) < 1e-10
    p = np.arange(-n, n+1, 2)
    table = score(p[:,None],r[None,:],False)
    law = weights[:,None]*surviving[None,:]
    mean = np.sum(law*table) - 7*(1-surviving.sum())
    other = unrestricted(p) @ table @ image - 7*(1-image.sum())
    assert abs(mean-other) < 1e-9
    assert mean > .25
    return mean, other, 1-surviving.sum()


mean, other, overflow = exact()
save("pairroute-check", [dict(n=n, blocks=blocks, dp=mean, reflection=other,
     ideal_bad=overflow, false_upper=np.exp(-2*blocks*.145**2/169),
     miss_upper=np.exp(-2*blocks*(mean-.145)**2/169),
     worst_negative=(128+2+2*d)**2/(3*n))])
assert (128+2+2*d)**2/(3*n) <= 7


def run(mode):
    # Meter array columns ordered pair 1 left, right, pair 2 left, right.
    p, r, bank = np.zeros(blocks), np.zeros(blocks), np.zeros((blocks,4))
    bad = np.zeros(blocks,dtype=bool)
    for j in range(n):
        field = mode not in ('single','drop','impure')
        if field:
            t = np.ones(blocks)
            if mode == 'burst':
                t = 3.*(rng.random(blocks)<1/3)
            elif mode == 'adaptive':
                t = np.where(abs(r)>25,.5,1.5)
            elif mode == 'selection' and j == n-1:
                t = np.where((abs(p)>32)&(abs(r)<20),1.,1000.)
            # Stokes input follows the record or sits on a fixed axis.
            theta = np.tanh(p/25) if mode == 'adaptive' else np.zeros(blocks)
            s = [np.sin(theta),np.zeros(blocks),np.cos(theta)]
        pair = 2*rng.integers(2,size=blocks)-1
        sign = 2*rng.integers(2,size=blocks)-1
        axis = rng.integers(3,size=blocks)
        if field:
            diff = t*sign*np.choose(axis, s)
            if mode == 'leak':
                diff = t*sign  # source knows axis, but not orientation
            if mode == 'stores':
                left, right = (t+diff)/2,(t-diff)/2
                a = pair>0
                bank += np.stack([a*left,a*right,~a*left,~a*right],axis=1)
                paid = np.floor(bank)
                bank -= paid
                assert np.all((bank >= 0)&(bank <= 1))
                p += paid @ np.array([1,-1,1,-1])
                step = paid @ np.array([1,1,-1,-1])
            else:
                p += diff
                step = t*pair
        else:
            # Fixed polarization with Stokes vector (0,0,1).
            count = np.ones(blocks,dtype=int)
            if mode == 'impure':
                count = rng.choice(3,blocks,p=[.02,.95,.03])
            if mode != 'single':
                count = rng.binomial(count,.99)
            left = rng.binomial(count, .5*(1+sign*(axis==2)))
            p += 2*left-count
            step = pair*count
        r += step
        bad |= (abs(r)>128) | (abs(step)>2)
    values = score(p,r,bad)
    return dict(mode=mode, nblocks=blocks, bad=bad.mean(), mean=values.mean(),
                se=values.std(ddof=1)/np.sqrt(blocks),
                wrong_filtered=values[~bad].mean() if np.any(~bad) else 'undefined',
                raw_p_square=np.mean(p*p)/n, raw_r_square=np.mean(r*r)/n)


modes = ['single','drop','impure','steady','adaptive','stores','burst','leak','selection']
rows = [run(mode) for mode in modes]
save('pairroute-data',rows)
assert abs(rows[0]['mean']-mean) < 5*rows[0]['se']
assert rows[-1]['wrong_filtered'] > .145 and rows[-1]['mean'] < 0
assert all(x['mean'] < .145 for x in rows[3:7])
fig,(a,b) = figure("pairroute","Two energy differences from the same four meters",size=(10,3.9))
from matplotlib.patches import Rectangle
a.set(xlim=(0,4),ylim=(0,3.4))
a.axis('off')
for i, title in enumerate(["Polarization","Routing"]):
    a.text(1+2*i,3,title,ha="center",weight="bold")
    for row in range(2):
        for col in range(2):
            pos = (col if i==0 else row) == 0
            x, y = .22+2*i+.8*col, 1.6-.85*row
            a.add_patch(Rectangle((x,y),.73,.76,color=blue if pos else orange))
            a.text(x+.365,y+.38,'+' if pos else '−',ha="center",va="center",
                   fontsize=18,color="white")
    a.text(1+2*i,.34,['Left minus right','First pair minus second'][i],ha="center",fontsize=9)
    for col in (0,1):
        a.text(.58+2*i+.8*col,2.54,['L','R'][col],ha='center',fontsize=9)
indices = [0,2,3,4,5,7]
names = ["One photon","Impure source","Steady wave","Adaptive wave","Meter stores","Axis leaked"]
b.barh(names,[rows[i]['mean'] for i in indices],color=[orange,orange,blue,blue,blue,gray])
b.invert_yaxis()
b.axvline(0,color=gray,lw=.8)
b.axvline(.145,color=green,ls='--',label="Reject above .145")
b.legend(fontsize=9,loc="lower left")
b.set(xlabel="Mean score in the simulation",xlim=(-.48,.45))
finish(fig,"pairroute")
