"""90R. Mean energy, mode overlap and a gate that closes early."""
from common import np, save, figure, finish, blue, orange, green, gray

name = 'earlyfringe'
rng = np.random.default_rng(90018)
a, b = .4, .6
v = np.array([5*np.sqrt(b), -4*np.sqrt(a)])/3
gain = v@v
K = np.diag([b, -a])
delta = 1-np.exp(-a)-a*(1-np.exp(-1))


def bound(R):
    e, l = R.diagonal().real
    m, t = b*e-a*l, b*e+a*l
    return (m+np.sqrt(max(0, t*t-4*a*b*abs(R[0, 1])**2)))/2


def factor(R):
    d, U = np.linalg.eigh(R)
    B = U*np.sqrt(np.maximum(d, 0))
    H = B.conj().T @ K @ B
    _, W = np.linalg.eigh(H)
    return B @ W


def score(A):
    e, l = np.sum(abs(A)**2, axis=-1)
    return np.maximum(0, b*e-a*l).sum()


def inspect(R):
    F = factor(R)
    achieved = score(F[:, :, None])
    cap = bound(R)
    audit = (v @ R @ v).real
    assert abs(achieved-cap) < 1e-8 and audit >= cap-1e-8
    assert np.max(abs(F@F.conj().T-R)) < 1e-8
    return dict(sharp=cap, attained=achieved, analyzer=audit)


rows = []
for e, phi in [(a, 0), (.73, 1.18), (.14, -1.9)]:
    for k in np.linspace(0, 1, 201):
        c = np.sqrt(e*(1-e))*k*np.exp(1j*phi)
        R = np.array([[e, c], [c.conjugate(), 1-e]])
        rows.append(dict(early=e, phase=phi, coherence=k, **inspect(R)))
save(name+'-data', rows)
trials = []
for j in range(2000):
    A = rng.normal(size=(2, 11, 3))+1j*rng.normal(size=(2, 11, 3))
    A *= rng.lognormal(0, 1.5, (1, 11, 1))
    A /= np.linalg.norm(A)
    A[:, 0, :] = 0
    R = A.reshape(2, -1) @ A.reshape(2, -1).conj().T
    r = inspect(R)
    assert score(A) <= r['sharp']+1e-8
    trials.append(dict(trial=j, realized=score(A), **r))
save(name+'-trials', trials)
controls = []
for burst in [1, 1.25, 2, 5, 10, 100]:
    s = np.array([0, burst])
    w = np.array([1-1/burst, 1/burst])
    x = np.minimum(a*s, 1)
    controls.append(dict(burst=burst, mean=w@s, early=w@x,
                         wrong=w@(x-np.minimum(x, a)),
                         correct=w@(x-np.minimum(x, a*s))))
save(name+'-control', controls)
n = 50000
cut = .008+np.sqrt((1+a*a+gain**2)*np.log(200)/(2*n))
power = []
for k in [1, .99, .98, .96, .95, .9, 0]:
    pr = np.array([1-np.exp(-a), 1-np.exp(-1), a*b*(41-40*k)/(9*gain)])
    weights = np.array([1, -a, -gain])
    sample = rng.binomial(n, pr, size=(20000, 3)) @ weights/n
    power.append(dict(coherence=k, gain=gain, audit_probability=pr[-1],
                      mean=pr@weights, cut=cut, power=np.mean(sample>cut),
                      limiting_coherence=np.sqrt(1-(delta/(a*b))**2)))
save(name+'-power', power)
fig, (ax, bx) = figure(name, "An interference fringe can check an early energy budget", (10.5, 3.9))
sel = [r for r in rows if r['early']==a and r['coherence']>=.85]
for field, label, color in [('sharp', 'Exact maximum excess', blue),
                            ('analyzer', 'One fixed analyzer', orange)]:
    ax.plot([r['coherence'] for r in sel], [r[field] for r in sel], color=color, label=label)
ax.axhline(delta, color=green, ls='--', label='One-photon difference')
ax.set(xlabel='Normalized temporal coherence', ylabel='Mean energy per launch', ylim=(-.002,.215))
ax.legend(loc='upper right', fontsize=9)
for field, label, color in [('wrong', 'Fixed cap of 0.4', orange), ('correct', 'Cap follows each pulse', blue)]:
    bx.plot([r['burst'] for r in controls], [r[field] for r in controls], 'o-', color=color, label=label)
bx.set(xlabel='Size of nonempty pulses (mean held at 1)', ylabel='Apparent excess at perfect coherence', xscale='log', ylim=(-.02,.32))
bx.legend(fontsize=9)
finish(fig, name)
