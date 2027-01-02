"""Intermediate probes inserted before a full reveal. Deterministic checks."""
import numpy as np
from common import save


def write(x, kind):
    m = len(x)
    if kind == "affine":
        return np.r_[x, 0]
    if kind == "blank":
        return np.zeros(m+1)
    if kind == "root":
        return np.r_[np.sqrt(x), 0]
    if kind == "arc":
        return np.array([2*np.arcsin(np.sqrt(x[0]))/np.pi])
    d = x-1/m
    a = 1.3*m*x.min()
    c = np.cos(a)
    return np.r_[1/m+c*c*d, c*np.sin(a)*np.linalg.norm(d)]


def score(prior, splits, weights, kind):
    # Convert the chosen posterior split into physical diagonal amplitudes.
    assert np.max(abs(weights@splits-prior)) < 1.e-13
    active = prior > 0
    ops = np.sqrt(weights[:, None]*splits[:, active]/prior[active])
    assert abs((ops**2).sum(axis=0)-1).max() < 1.e-13
    first = ops*np.sqrt(prior[active])
    joint = np.zeros_like(splits)
    joint[:, active] = first**2
    total = joint.sum(axis=1)
    base = write(prior,kind)
    mid = np.stack([write(x,kind) for x in joint/total[:, None]])
    ends = np.stack([write(x,kind) for x in np.eye(len(prior))])
    direct = prior@np.sum((ends-base)**2,axis=1)
    staged = total@np.sum((mid-base)**2,axis=1)
    staged += np.sum(joint*np.sum((mid[:, None, :]-ends)**2,axis=2))
    residual = np.stack([write(x,kind) for x in splits])-splits@ends
    defect = 2*weights@np.sum((residual+splits@ends-base)*residual,axis=1)
    err = abs(staged-direct-defect)
    assert err < 1.e-10
    if kind in ("blank","affine"):
        assert abs(staged-direct) < 1.e-10
    return dict(direct=direct, staged=staged, gap=staged-direct, predicted=defect,
                error=err, distortion=np.linalg.norm(residual[0]))


rows = []
for m in [2, 3, 4, 8]:
    kinds = ["affine","blank","root","bend"]+(["arc"] if m==2 else [])
    for leader in np.linspace(1/m, .99, 37):
        x = np.full(m,(1-leader)/(m-1))
        x[0] = leader
        for scenario in ("balanced","biased","face"):
            take = x.copy()
            if scenario=="balanced":
                prior = np.ones(m)/m
                others = np.eye(m)
                w = .9/(leader*m)
                weights = np.r_[w, prior-w*x]
            else:
                if scenario=="face" and m>2:
                    take = np.zeros(m)
                    take[:2] = leader, 1-leader
                others = np.eye(m)[[0]]
                weights = np.array([.5, .5])
                prior = (take+others[0])/2
            for kind in kinds:
                result = score(prior, np.vstack([take,others]), weights, kind)
                if kind=="bend" and (scenario=="balanced" or (scenario=="face" and m>2)):
                    assert abs(result["gap"]) < 1.e-10
                rows.append(dict(ports=m, test=scenario, scale=kind, leading=leader, **result))
save("fairscale-data", rows)
print(len(rows), max(r["error"] for r in rows))
for m in [2,3,4,8]:
    r = max((r for r in rows if r["ports"]==m and r["scale"]=="bend"),
            key=lambda r:abs(r["gap"]))
    assert abs(r["gap"]) > 1.e-4
    print(r)
