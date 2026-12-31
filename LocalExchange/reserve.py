"""Note 67M. Continuous simultaneous withdrawals and the inverse storage problem."""
from math import sqrt, log,exp
from itertools import product
from collections import defaultdict
from common import np, save, figure, finish, blue, orange, green, gray

rng = np.random.default_rng(67013)
n,batches,p = 192,2000,1/3
lam = (3+sqrt(5))/6
slope = sqrt(log(1000)/(2*n*batches))

def direct_bill(x,K):
    # K can be a vector of candidate reserves in the last dimension.
    left = np.zeros((x.shape[0],np.size(K)))+K
    right = left.copy()
    total = np.zeros_like(left)
    for a,b in x.transpose(1,2,0):
        u,v = a[:,None]-left,b[:,None]-right
        delta = np.maximum(0,np.maximum(u,v))
        total += delta
        left = np.minimum(K,delta-u)
        right = np.minimum(K,delta-v)
    return total

def intervals(x,K):
    A = np.vstack((np.zeros(2),x.cumsum(axis=0)))
    f = [0.]
    for t in range(1,len(A)):
        f.append(max(f[-1],max(f[s]+max(A[t]-A[s])-K for s in range(t))))
    return f[-1]

tests = []
for j,K in enumerate([0,.174,.5,.75,1,3.7,40]):
    sample = np.minimum(1,rng.exponential(.63,size=(48,16,2)))
    sample[0]=0
    sample[1]=1
    sample[2,:3] = [[.8,.3],[.2,.95],[.7,.8]]
    expected = np.array([intervals(x,K) for x in sample])
    paid = direct_bill(sample,K).ravel()
    diff = max(abs(paid-expected))
    scale = max(abs(7*paid-direct_bill(7*sample,7*K).ravel()))
    assert max(diff,scale)<1e-9
    tests.append(dict(capacity=K, cases=len(sample),interval_error=diff,
                      rescaling_error=scale, both_spend=paid[1]))
save("reserve-check",tests)

def expectation(e,K):
    # Enumerate possible fates for each photon, including a lost photon.
    law=defaultdict(float)
    for photons,weight in enumerate([.001,.998,.001]):
        for direct,w,f in [(True,p,.5),(False,1-p,.998)]:
            probs = [1-e,e*f,e*(1-f)]
            for seq in product(range(3),repeat=photons):
                prob = weight*w*float(np.prod([probs[i] for i in seq]))
                law[(int(direct and 1 in seq),int(direct and 2 in seq),
                     int(not direct and 1 in seq))] += prob
    assert abs(sum(law.values())-1)<1e-12
    fill={(K,K):1.}
    value = -K
    for j in range(n):
        nxt = defaultdict(float)
        for (a,b,m),w in law.items():
            for (u,v),r in fill.items():
                supply = max(a-u,b-v,0)
                nxt[min(K,u+supply-a),min(K,v+supply-b)] += r*w
                value += r*w*(supply+m)
        fill=nxt
    return value/n-lam

def records(e):
    size=(batches,n)
    direct = rng.random(size)<p
    if e>0:
        number = rng.choice(3,size=size,p=[.001,.998,.001])
        absorbed = rng.binomial(number,e)
        a = rng.binomial(absorbed,np.where(direct,.5,.998))
        b = absorbed-a
        escaped = number-absorbed
        energy = (a+b+escaped).sum(axis=1)
    else:
        energy = np.full(batches,n)
        if e==0:
            a = np.where(direct,.5,1.)
        else:
            a = np.where(direct,rng.integers(2,size=size),1.)
        b = 1-a
    bills = np.minimum(1,np.stack([direct*a,direct*b],axis=2))
    plus = np.minimum(1,a*~direct).sum(axis=1)
    return bills, plus-lam*energy

def scores(x,base,K):
    return (direct_bill(x,K)+base[:,None]-K)/n

def level(K):
    return .003+slope*(1+K)

rows,history = [],[]
fig,(left,right)=figure('reserve','How much could each receiver have kept?')
for e,label,color in [(.99,"99% absorbed",blue),(.95,"95% absorbed",orange),
                      (0,"Balanced waves",green),(-1,"Random meter",gray)]:
    x,base = records(e)
    grid = np.arange(0,1.501,.025)
    vals = scores(x,base,grid)
    means = vals.mean(axis=0)
    assert np.all(np.diff(means)<0)
    left.plot(grid,means,label=label,color=color,ls='--' if e<0 else '-')
    for j,k in enumerate(grid):
        rows.append(dict(case=label,K=k,mean=means[j],
            se=vals[:,j].std(ddof=1)/sqrt(batches),cut=level(k)))
    lo,hi = 0.,1.5
    assert means[-1]<level(hi)
    if means[0] > level(0):
        for _ in range(16):
            mid = (lo+hi)/2
            if scores(x,base,mid).mean()>level(mid):
                lo = mid
            else:
                hi = mid
    else:
        hi = 0.
    for j in (20,30,40):
        k = grid[j]
        se = vals[:,j].std(ddof=1)/sqrt(batches)
        target = expectation(e,k) if e>0 else ''
        miss = ''
        if e>0:
            assert abs(means[j]-target)<5*se
            miss=exp(-2*n*batches*(max(0,target-level(k)-.003)/(1+2*lam))**2)
        history.append(dict(case=label,K=k,raw_excess=means[j],se=se,
                  predicted=target,cut=level(k),miss_bound=miss,lower=lo,upper_root=hi))
    if e==.99:
        right.plot(grid,means,color=color,label='99% absorbed')
        right.plot(grid,level(grid),color=orange,label='Rejection cutoff')
        right.fill_between(grid,means,level(grid),where=means>level(grid),
                           color=blue,alpha=.14)
        right.axvline(lo,ls=':',color=gray,label=f'Lower bound {lo:.3f}')
save("reserve-data",rows)
save("reserve-trials",history)
for ax in (left,right):
    ax.axhline(0,color=gray,lw=.7)
    ax.set_xlabel('Candidate capacity per receiver')
    ax.legend(fontsize=8.5)
left.set(ylabel='Excess energy per launch',title='An unbiased meter can mislead')
right.set(xlim=(.35,1.1),ylim=(-.015,.06),title='Reading a lower confidence bound')
finish(fig,'reserve')
