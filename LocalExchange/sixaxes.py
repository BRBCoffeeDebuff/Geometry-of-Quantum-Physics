"""64I. Physical analyzer choices, local storage and block imbalances."""
from common import np, save, figure, finish, blue, orange, green, gray

rng = np.random.default_rng(64009)
# Columns of each unitary are not needed. Rows give the two analyzer bras.
axes = np.array([[[1, 1], [1, -1]], [[1, -1j], [1, 1j]],
                 np.sqrt(2)*np.eye(2)], complex)/np.sqrt(2)
axes = np.concatenate([axes, axes[:, ::-1]])
assert np.max(abs(axes @ axes.conj().transpose(0, 2, 1)-np.eye(2))) < 1e-13


def score(x, n, cap=2):
    return np.minimum(6, np.maximum(0, np.abs(x)-2*cap-.003*n)**2/n)


def walk(n, eta):
    # Distribution of a fair physical port sign with independent dropout.
    p = np.array([1.])
    for _ in range(n):
        p = np.convolve(p, [.5*eta, 1-eta, .5*eta])
    # Independent inversion of the characteristic function.
    j = np.arange(-n, n+1)
    freq = (1-eta + eta*np.cos(2*np.pi*np.arange(len(j))/len(j)))**n
    inv = np.fft.fft(freq).real[j]/len(j)
    assert np.linalg.norm(p-inv, 1) < 1e-10
    return j, p


def wave(n, blocks, mode):
    x = np.zeros(blocks)
    # Adaptive complex Jones vector, determined by previous physical readings.
    for _ in range(n):
        choice = rng.integers(6, size=blocks)
        if mode == 'unequal':
            choice = rng.choice(6, blocks, p=[.025,.025,.45,.025,.025,.45])
        a = axes[choice]
        t = np.pi*np.tanh(.2*x)
        f = np.stack([np.cos(t), np.sin(t)*np.exp(.3j*t)], axis=1)
        if mode in ('unequal', 'burst'):
            f[:] = [1., 0.]
        if mode == 'foreknowledge':
            f = a[:, 0].conj()
        if mode == 'burst':
            f *= np.sqrt(3.)*(rng.random(blocks) < 1/3)[:, None]
        out = abs((a @ f[..., None])[..., 0])**2
        x += out[:, 0]-out[:, 1]
    return x


def alternating():
    # Rows for the same short/long plus blank schedule under both initial fills.
    rows = []
    for start in [0, 1]:
        fill = np.zeros(2)
        fill[start] = .5
        for k, kind in enumerate('SS.LSL..SSLSSL.L'):
            level = (kind != '.')
            phase = np.pi if kind == 'L' else np.pi/2
            incoming = level*abs((1+np.array([1,-1])*np.exp(1j*phase))/2)**2
            paid = np.zeros(2)
            if level:
                paid[1 if kind == 'L' else np.argmax(fill)] = 1.
            fill += incoming-paid
            assert fill.min() >= -1e-12 and fill.max() <= .5+1e-12
            rows.append(dict(start=start, gate=k+1, kind=kind, plus=paid[0],
                             minus=paid[1], plus_stock=round(fill[0],8),
                             minus_stock=round(fill[1],8), external=0, dumped=0))
    return rows


save("sixaxes-stock", alternating())
rows = []
for n in [64, 256, 1024]:
    for eta in [1, .99, .85, .7]:
        j, p = walk(n, eta)
        val = score(j, n)
        mean = p @ val
        rows.append(dict(n=n, capture=eta, mean=mean,
                         sd_single=np.sqrt(p @ (val-mean)**2),
                         miss_upper=np.exp(-2*10000*max(mean-.45,0)**2/36)))
        if n == 256 and eta in [1, .99]:
            assert mean > .55
save("sixaxes-data", rows)
sim, samples = [], {}
for mode in ['adaptive','unequal','foreknowledge','burst','photon']:
    if mode == 'photon':
        x = rng.binomial(256,.5,10000)*2-256
    else:
        x = wave(256,10000,mode)
    samples[mode] = x
    vals = score(x,256)
    sim.append(dict(mode=mode, trials=len(x), mean_x=np.mean(x),
                    raw_square=np.mean(x*x)/256, mean_score=vals.mean(),
                    se_independent=vals.std(ddof=1)/np.sqrt(len(x))))
save("sixaxes-trials", sim)
assert sim[0]['mean_score'] < .45 and sim[2]['mean_score'] == 6
fig,(a,b) = figure("sixaxes", "How much can two meters disguise by saving energy?")
for mode, color, name in [('photon',orange,'One photon'),('adaptive',blue,'Adaptive wave')]:
    a.hist(samples[mode], bins=np.arange(-63,65,4),histtype='step', density=True,
           label=name,color=color,lw=2)
a.set(xlabel="Energy difference over 256 launches",ylabel="Relative frequency per unit")
a.legend(loc='upper left',fontsize=9)
for eta, color in [(1,orange),(.99,green),(.7,gray)]:
    px = [r for r in rows if r['capture']==eta]
    b.plot([r['n'] for r in px],[r['mean'] for r in px],'-o',
           label=f"{eta:.0%} capture",color=color)
b.axhline(.34,color=blue,lw=1.8,label="Wave ceiling")
b.axhline(.45,color=gray,ls='--',label="Reject above")
b.set(xscale="log",xlabel="Launches in each block",ylabel="Expected score",ylim=(0,1.01))
b.set_xticks([64,256,1024],labels=['64','256','1024'])
b.legend(ncols=2,fontsize=8,loc='lower right')
finish(fig, "sixaxes")
