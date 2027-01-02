"""A repeated output and a finite store, Note 67S. No shared physics code."""
from math import log, log1p, exp, ceil, sqrt, comb, factorial, fsum
from scipy.stats import binom
from common import np,save,figure,finish,blue,orange,green,gray
rng=np.random.default_rng(67019)
D,N,E,T=2048,96,.50,.009
B=40000

def tail(d,t):
    if t<=1/d:
        return 1.
    if t>=1:
        return 0.
    return min(1.,exp((d-1)*(log1p(1/(d-1))+log1p(-t))))

def wave(d,n,t):
    return min(1.,n*d*tail(d,t))

def repeats(d,n,e):
    # Surviving histories grouped by the number of occupied outputs.
    a=np.zeros(n+1)
    a[0]=1
    collision=0.
    for _ in range(n):
        collision+=e*(a@np.arange(n+1))/d
        a=(1-e)*a+np.r_[0.,a[:-1]*e*(1-np.arange(n)/d)]
    falling=1.
    avoid=0.
    for j in range(n+1):
        if j:
            falling*=max(0.,1-(j-1)/d)
        avoid+=comb(n,j)*e**j*(1-e)**(n-j)*falling
    assert abs(1-avoid-collision)<1e-9 and abs(collision+a.sum()-1)<1e-9
    return collision

def simulate(e,pairs):
    results=[]
    for _ in range(B//500):
        source=np.ones((500,N),int)
        if pairs:
            source=rng.choice(3,size=source.shape,p=[.001,.998,.001])
        hits=rng.binomial(source,e)
        # Independent single launches. In a two-photon launch sample a shared
        # Haar-distributed probability vector only when two photons survive.
        ids=rng.integers(0,D,size=hits.shape)
        x=np.zeros((500,D),int)
        i,j=np.nonzero(hits>0)
        np.add.at(x,(i,ids[i,j]),1)
        i,j=np.nonzero(hits==2)
        if len(i):
            old=ids[i,j]
            other=(old+rng.integers(1,D,size=len(i)))%D
            event=np.where(rng.random(len(i))<2/(D+1),old,other)
            np.add.at(x,(i,event),1)
        heat=.96*x.max(axis=1)
        upper=source.sum(axis=1)+4
        results.extend(heat>1+T*upper)
    return np.mean(results)

trials=[]
for e,pairs in [(E,False),(.25,False),(E,True)]:
    pred=repeats(D,N,e) if not pairs else ''
    actual=simulate(e,pairs)
    se=sqrt(actual*(1-actual)/B)
    if not pairs:
        assert abs(pred-actual)<5*se
    trials.append(dict(eta=e,pairs=int(pairs),blocks=B,expected=pred,observed=actual,se=se))
save('repeatheat-trials',trials)

def pure_peak(d,t):
    return fsum((-1)**(j+1)*comb(d,j)*max(0.,1-j*t)**(d-1)
               for j in range(1,min(d,int(1/t))+1))

optics=[]
for d,t in [(4,.7),(9,.38),(16,.25),(31,.18)]:
    h=rng.normal(size=(16000,d,2))+1j*rng.normal(size=(16000,d,2))
    bases=np.linalg.qr(h,mode='reduced')[0]
    q=abs(bases)**2
    peak=q[:,:,0].max(axis=1)
    pred=pure_peak(d,t)
    measured=(peak>t).mean()
    assert abs(measured-pred)<5*sqrt(pred*(1-pred)/len(peak))
    mixed=(q.mean(axis=2).max(axis=1)>t).mean()
    assert pred<=d*tail(d,t)+1e-9
    optics.append(dict(d=d,t=t,analytic=pred,sample=measured,
        mixed=mixed,valid_bound=min(1,d*tail(d,t))))
save('repeatheat-optics',optics)

# Independent, adaptive gates. The preceding output changes the pulse energy.
# Directly draw a uniform simplex point since each input direction is pure.
d,n,b,t=256,24,500,.047
total=np.zeros(b)
arrived=np.zeros((b,d))
stock=np.ones_like(arrived)
spent=np.zeros_like(arrived)
high=np.zeros(b)
last=np.zeros(b)
for k in range(n):
    power=np.where(last>.024,1e4,1.)
    u=rng.exponential(size=(b,d))
    q=u/u.sum(axis=1,keepdims=True)
    last=q.max(axis=1)
    high=np.maximum(last,high)
    incoming=power[:,None]*q
    total+=power
    arrived+=incoming
    available=stock+incoming
    # Withdraw all but 1/4 whenever affordable, keep the rest.
    spend=np.where(available>=1.2,available-.25,0.)
    spent+=spend
    stock=np.minimum(1,available-spend)
assert np.all(spent<=arrived+1+1e-9)
ratio=(spent.max(axis=1)-1)/total
assert np.all(ratio<=high+1e-9)
controls=[dict(case="adaptive",d=d,n=n,threshold=t,
      average_ratio=ratio.mean(),success=(ratio>t).mean())]
# A fixed input and a leaked basis let the source concentrate all power.
# A hidden store of 2 can spend 2, even at one port with no current income.
# Discard every other port's light, then omit it from the recorded total.
for key,withdraw,u in [('leak',N,N),('stores hold two',2,N),('omit exits',1+N/D,1+N/D),
                       ('full audit',1+N/D,N),('below heat guarantee',2*.94,100)]:
    controls.append(dict(case=key,d=D,n=N,threshold=T,
        average_ratio=(withdraw-1)/u if u else '',success=int(withdraw>1+T*u)))
save('repeatheat-controls',controls)

def expected_cells_lower(d,n,e,r):
    return exp(log(d)+fsum(log((n-j)*e/d) for j in range(r))
               -log(factorial(r))+(n-r)*log1p(-e/d))

scaling=[]
for k in range(4):
    r=k+1
    for e in [.5,.1]:
        for j in range(6,110):
            d=2**j
            n=ceil((12*factorial(r))**(1/r)*d**(1-1/r)/e)
            t=.98*(r*.96-k)/(n*(100/96))
            mu=expected_cells_lower(d,n,e,r)
            q=wave(d,n,t)
            if mu>=9 and q<.01:
                scaling.append(dict(K=k,r=r,eta=e,log2_modes=j,modes=d,
                   launches=n,threshold=t,mu_lower=mu,
                   photon_lower=mu/(1+mu),wave_upper=q))
                break
        else:
            raise AssertionError('Extend the dimension search')
save("repeatheat-scale",scaling)
q=wave(D,N,T)
p=repeats(D,N,E)
risk=binom.sf(9,64,q)
miss=binom.cdf(9,64,p)
assert risk<.001 and miss<.05
save('repeatheat-check',[dict(d=D,n=N,threshold=T,null_upper=q,photon=p,
                              false_upper=risk,miss_upper=miss,heat_margin=2*.96-1-T*100)])
rows=[]
for n in range(8,157,2):
    t=.9*96/(100*n)
    rows.append(dict(n=n,threshold=t,wave_upper=wave(D,n,t),
           photon=repeats(D,n,.5),weak=repeats(D,n,.25)))
save('repeatheat-data',rows)
fig,(x,y)=figure('repeatheat','Can one receiver run through its reserve?')
for k,col,label in [('wave_upper',orange,'Wave upper bound'),('photon',blue,'50% absorption'),('weak',green,'25% absorption')]:
    x.plot([row['n'] for row in rows],[row[k] for row in rows],color=col,label=label)
x.axvline(96,color=gray,ls=':')
x.set(title='2,048 outputs and one unit saved',xlabel='Launches per block',ylabel='Probability of a block above threshold')
x.legend(fontsize=8.5,loc='upper left')
for e,col in [(.5,blue),(.1,green)]:
    a=[v for v in scaling if v['eta']==e]
    y.semilogy(range(4),[v['modes'] for v in a],'o-',color=col,label=f'{e:.0%} absorption')
y.set(xticks=range(4),xlabel='Whole units each receiver can keep',ylabel='Sufficient number of modes',
      title='Cost of the conservative construction')
y.legend(fontsize=8.5)
finish(fig,'repeatheat')
