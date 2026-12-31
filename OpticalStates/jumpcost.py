"""One ensemble channel, several ways to write its conditional trajectory."""
import numpy as np
from scipy.special import roots_hermitenorm, roots_legendre
from common import save


def primitive(x):
    return x*x*(.5*np.log(np.where(x != 0, abs(x), 1))-.75)


def unit(n):
    t = np.array([0, .5, 1, n, 2*n])
    d = np.array([3., -4., 1., -1/n, 1/n])
    return d@primitive(t[:, None]-t)@d/np.pi


def triangle_cost(paths, weights):
    # Retain the step changes on the edge. Overshoot in the current
    # bin as in 58S, return with one long slope per step afterwards.
    size, n = paths.shape
    derivative = np.zeros((size, 6*n))
    for j, h in enumerate(np.diff(paths, axis=1).T, 1):
        derivative[:, 2*j:2*j+2] += h[:, None]*[3., -1.]
        derivative[:, 2*(n+j):2*(2*n+j)] -= h[:, None]/n
    mid = np.cumsum(derivative*.5, axis=1)-derivative*.25
    means = mid[:, :2*n].reshape(size, n, 2).mean(axis=2)
    assert abs(means-paths).max() < 1.e-10
    t = np.arange(6*n)*.5
    d = t[:, None]-t
    kernel = (2*primitive(d)-primitive(d+.5)-primitive(d-.5))/np.pi
    i, j = np.triu_indices(n, 1)
    floor = weights@(((paths[:, i]-paths[:, j])**2)@(1/(np.pi*(j-i+1.)**2)))
    action = weights@np.sum((derivative@kernel)*derivative, axis=1)
    assert floor <= action+1.e-10
    return floor, action


def tree(operators, steps, gamma):
    states = np.sqrt([[.5, .5]])
    path = np.array([[0.]])
    repeat = len(operators)
    for j in range(steps):
        child = states[:, None, :]*operators
        norm = (child**2).sum(axis=2)
        before = states[:, 1]**2/(states**2).sum(axis=1)
        assert abs((child[:, :, 1]**2).sum(axis=1)-before*norm.sum(axis=1)).max() < 1.e-12
        valid = norm.ravel() > 0.
        states = child.reshape(-1, 2)[valid]
        weight = norm.ravel()[valid]
        path = np.column_stack([path.repeat(repeat, axis=0)[valid], states[:, 1]**2/weight-.5])
        assert abs(2*states.prod(axis=1).sum()-gamma**(j+1)) < 1.e-10
    return path, weight


def sech(x):
    e = np.exp(-abs(x))
    return 2*e/(1+e*e)


def weak(n, lam):
    # Fair sign count is tilted by gamma^k cosh(log odds / 2).
    c = np.sqrt(-np.expm1(-2*lam/n))
    u = np.arctanh(c)
    f = np.ones(1)
    cost = proxy = 0.
    for k in range(n):
        h = u*np.arange(-k, k+1, 2)
        tilt = np.exp(-lam*k/n+np.logaddexp(h, -h)-np.log(2))
        angle = np.arcsin(np.tanh(h))/np.pi
        for s in (-1, 1):
            change = np.arcsin(np.tanh(h+s*u))/np.pi-angle
            cost += (f*tilt*(1+s*c*np.tanh(h))/2)@(change**2)
        proxy += np.exp(-lam*k/n)*(f@sech(h))*2*lam/(n*np.pi**2)
        f = np.convolve(f, [.5, .5])
    return (1-np.exp(-lam)*(f@sech(u*np.arange(-n, n+1, 2))))/4, cost, proxy


def limit(lam, m):
    x, w = roots_hermitenorm(m)
    w = w/np.sqrt(2*np.pi)
    s, b = roots_legendre(96)
    t = lam*(s+1)/2
    angle = (lam/np.pi**2)*(b*np.exp(-t))@(sech(np.sqrt(2*t[:, None])*x)@w)
    share = (1-np.exp(-lam)*(w@sech(np.sqrt(2*lam)*x)))/4
    return np.array([share, angle])


def two_stage(lam):
    q = -np.expm1(-lam)
    y = np.sqrt(1-q*q)
    t0 = -np.log(y)/lam
    assert 0 < t0 < 1
    t = np.linspace(0, 1, 101)
    start = np.minimum(1, (1-np.exp(-lam*t))/(1-y))
    finish = np.maximum(0, (y-np.exp(-lam*t))/(q+y-1))
    V = (1-start)+y*(start-finish)+(1-q)*finish
    assert abs(V-np.exp(-lam*t)).max() < 1.e-12
    # A sign selects .5 +/- q/2. Later either the indicated pole or a half.
    assert abs(q*q/4+(q*(1-q)**2+(1-q)*q**2)/4-q/4)<1.e-12
    return t0, q*q/4, (1-y)/4


idle, weight = tree(np.ones((1, 2)), 8, 1.)
assert triangle_cost(idle, weight) == (0., 0.)
data, small = [], []
for lam in (.25, 1., 2.):
    share, angle = limit(lam, 1024)
    assert max(abs(limit(lam, 2048)-[share, angle])) < 1.e-8
    jump = -np.expm1(-lam)/4
    assert angle < jump < share
    t0, other, base = two_stage(lam)
    for j in range(1, 13):
        n = 2**j
        v, a, proxy = weak(n, lam)
        assert jump <= v+1.e-10 and v <= -np.expm1(-2*lam)/4+1.e-10
        data.append(dict(lam=lam, steps=n, jump=jump, weak_share=v, weak_angle=a,
                         weak_linearization=proxy, limit_share=share, limit_angle=angle,
                         phase_only=0., switch_time=t0, intermediate_var=other, jump_var=base))
        if n > 8:
            continue
        gamma = np.exp(-lam/n)
        c = np.sqrt(1-gamma**2)
        projs = np.sqrt([[gamma, gamma], [1-gamma, 0], [0, 1-gamma]])
        flips = np.sqrt(np.array([[1+gamma, 1+gamma], [1-gamma, 1-gamma]])/2)
        flips[1, 1] *= -1
        noisy = np.sqrt(np.array([[1+c, 1-c], [1-c, 1+c]])/2)
        for name, ops, qs, qa in (("jump", projs, jump, jump), ("weak", noisy, v, a),
                                   ("flip", flips, 0., 0.)):
            paths, prob = tree(ops, n, gamma)
            for key, y, val in (("share", paths, qs),
                                ("angle", np.arcsin(np.clip(2*paths,-1,1))/np.pi, qa)):
                q = prob@(np.diff(y, axis=1)**2).sum(axis=1)
                floor, action = triangle_cost(y, prob)
                err = abs(q-val)
                if key == "share" or name == "jump":
                    err = max(err, abs(action-q*unit(n+1)))
                assert err < 1.e-8
                small.append(dict(lam=lam, steps=n, probe=name, coordinate=key,
                                  quadratic=q, floor=floor, waveform=action, error=err))
save("jumpcost-data",data)
save("jumpcost-small",small)
print(len(data),len(small),max(r["error"] for r in small))
for r in data:
    if r["lam"]==1 and r["steps"]==4096:
        print(r)
