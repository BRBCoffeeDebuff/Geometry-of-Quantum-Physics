"""Cumulative and tick-by-tick timing for nondemolition readers."""
import numpy as np
from common import save


def rotate(m,n,q):
    # QND probe. Only one path is addressed on a tick.
    p = np.ones(m)/m
    balance = np.sqrt(p)
    joint = np.zeros((n,m))
    wait = np.zeros(n)
    for t in range(n):
        i = t%m
        prob = (m*q/n)/(1-t//m*m*q/n)
        event = balance[i]*np.sqrt(prob)
        balance[i] *= np.sqrt(1-prob)
        joint[t,i] = event**2
        wait[t] = np.sum((balance-balance.mean())**2)
    # Independently assign each source label its allowed ticks uniformly.
    target = np.eye(m)[np.arange(n)%m]*q/n
    hit = joint.sum(axis=1)
    rem = p-np.cumsum(target,axis=0)
    stored = np.sum(rem,axis=1)
    loss = stored-np.sqrt(rem).sum(axis=1)**2/m
    err = max(abs(joint-target).max(),abs(wait-loss).max(),
              abs(joint.sum(axis=0)+balance**2-p).max())
    dist = np.abs(np.cumsum(joint-hit[:,None]*p,axis=0)).sum(axis=1)/2
    assert max(dist-np.sqrt(stored*wait))<1.e-9
    fine = np.abs(joint-hit[:,None]*p).sum()/2
    cycles = joint.reshape(n//m,m,m).sum(axis=1)
    merged = np.abs(cycles-cycles.sum(axis=1)[:,None]*p).sum()/2
    assert max(abs(fine-q*(1-1/m)),merged,err)<1.e-9
    assert max(wait) <= m*m*(q/n)**2/(1-q)+1.e-12
    return dict(m=m,n=n,total=q,no_label=balance@balance,first_error=0.,
                idle_mean=wait.mean(),idle_max=wait.max(),max_cdf=dist.max(),
                tick_tv=fine,cycle_tv=merged,lag_one_error=q*(1-1/m)/n,
                lag_one_peak=q,err=err)


def after(m,e,d):
    # The path i is first announced with posterior 1-e. One later
    # observation takes it to either 1 or 1-d. Symmetrize the named path.
    assert 0<e<d<=1
    prior = np.ones(m)/m
    paths = np.full((m,m),e/(m-1))
    np.fill_diagonal(paths,1-e)
    amp = np.sqrt(prior)*np.sqrt(paths)
    assert max(abs((amp**2).sum(axis=0)-prior))<1.e-10
    total = first = fail = 0.
    for i,b in enumerate(amp):
        first += b@b-b[i]**2
        eps = np.ones(m)
        eps[i] = e*(1-d)/(d*(1-e))
        for row in [np.sqrt(eps),np.sqrt(1-eps)]:
            v = b*row
            total += v@v
            if 1-v[i]**2/(v@v)>=d-1.e-12:
                fail += v@v
    assert max(abs(total-1),abs(first-e),abs(fail-e/d))<1.e-10
    return dict(m=m,error=e,excursion=d,observed=fail,bound=e/d)


rows = [rotate(m,m*2**j,q) for m in (2,3,5,8) for q in (.25,.5,.9) for j in range(11)]
sharp = [after(m,e,d) for m in (2,3,5,8) for e in (.001,.01,.05) for d in (.1,.3,.75,1)]
save("firstlabel-data",rows)
save("firstlabel-after",sharp)
print(len(rows),len(sharp),max(r["err"] for r in rows))
print([r for r in rows if r["m"]==3 and r["total"]==.5 and r["n"]==3072])
