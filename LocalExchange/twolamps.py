"""Long runs of heat in a pair of receivers, Note 67V."""
from math import exp,log,sqrt,ceil,pi
from itertools import product
from scipy.optimize import minimize_scalar
from scipy.stats import binom
from common import np,save,figure,finish,blue,orange,green,gray
rng=np.random.default_rng(67022)

def angle(m):
    return np.arange(m)*2*pi/m

def minimum(m,lack):
    if lack>=.5:
        return 1.,0.
    if lack<=0:
        return 1/m,np.inf
    deficit=np.sin(angle(m)*.5)**2
    def fn(x):
        return x*lack+log(np.exp(-x*deficit).mean())
    result=minimize_scalar(fn,bounds=(0,2000),method='bounded',options={'xatol':1e-11})
    return exp(result.fun),result.x

def upper(m,n,K=1,e=.002):
    rate,x=minimum(m,1-(n*(1-e)-K)/(n*(1+e)))
    return min(1.,2*rate**n),x

def direct(m,V,phi):
    # variable split and fixed phase. Complex amplitudes through a real mixer.
    x=(1+sqrt(max(0,1-V**2)))/2
    a=sqrt(x)
    b=sqrt(1-x)*np.exp(1j*(angle(m)+phi))
    l,r=abs(a+b)**2/2,abs(a-b)**2/2
    assert abs(l+r-1).max()<1e-10
    return l,r

def mimic(m,e):
    # Average a prepared focus direction and thin full transfers.
    weights=np.zeros((m,3))
    for j in range(m):
        l,r=direct(m,1.,-angle(m)[j])
        weights[:,0]+=(l>1-1e-10)*e/2
        weights[:,1]+=(r>1-1e-10)*e/2
    weights[:,2]=1-weights[:,:2].sum(axis=1)
    return abs(weights-np.array([e/2,e/2,1-e])).max()

def fixed(m,n):
    # Independent expansion in counts of each distinct power.
    q=direct(m,1.,0.)[0]
    v,count=np.unique(np.round(q,12),return_counts=True)
    pmf={0.:1.}
    for j in range(n):
        temp={}
        for x,p in pmf.items():
            for h,w in zip(v,count/m):
                y=round(x+h,10)
                temp[y]=temp.get(y,0.)+p*w
        pmf=temp
    assert abs(sum(pmf.values())-1)<1e-10
    val=sum(p for x,p in pmf.items() if x*1.002+1>=n*.998)
    return min(1.,2*val)

checks=[]
for m in (2,4,6,8,16):
    for eta in (0,1/m,2/m):
        assert mimic(m,eta)<1e-9
    for n in ([4,12] if m<16 else [4]):
        wave,u=upper(m,n)
        exact=fixed(m,n)
        assert exact<=wave+1e-9
        if n==4:
            q=direct(m,1,0)[0]
            full=np.array(list(product(q,repeat=4)))
            assert abs(exact-2*((1.002*full.sum(axis=1)+1)>=3.992).mean())<1e-9
        for k in (32,256,2048):
            x=(np.arange(k)+.37)*2*pi/(m*k)
            y=np.cos(x[:,None]+angle(m))
            tests=[np.exp(.5*u*(V*y-1)).mean(axis=1).max() for V in (0,.33,.8,1)]
            ref=np.exp(-u*np.sin(angle(m)/2)**2).mean()
            assert max(tests)<=ref+1e-9
            checks.append(dict(m=m,n=n,points=k,peak=ref,error=ref-max(tests),
                          paid_fixed=exact,wave=wave))
save("twolamps-check",checks)

rows=[]
for m in (2,4,6,8,16):
    for n in range(4,41):
        wave,u=upper(m,n)
        rows.append(dict(phases=m,length=n,tilt=u,wave=wave,
            photon=2*.475**n,guaranteed=2*(.998*.475)**n,
            two_units=upper(m,n,2)[0],error02=upper(m,n,1,.02)[0]))
save('twolamps-data',rows)
primary=next(r for r in rows if r['phases']==8 and r['length']==12)
B=500000
risk=binom.sf(64,B,primary['wave'])
miss=binom.cdf(64,B,primary['guaranteed'])
save('twolamps-risk',[dict(**primary,false_upper=risk,miss_upper=miss)])
print(primary,risk,miss,flush=True)

# Full launches, grouping at most 5000 blocks in memory at a time.
events=dict(photon=0,irregular=0,wave=0,leaked=0)
for _ in range(B//5000):
    shape=(5000,12)
    phases=rng.choice(angle(8),size=shape)
    label=rng.choice([-1,1],size=shape)
    q=.5*abs(np.sqrt((1+label)/2)+np.exp(1j*phases)*np.sqrt((1-label)/2))**2
    a=rng.random(shape)<q
    valid=rng.random(shape)<.95
    full=(a&valid).all(axis=1)|(~a&valid).all(axis=1)
    events['photon']+=full.sum()
    events['irregular']+=(full&(rng.random(shape)<.998).all(axis=1)).sum()
    for name,phase in [('wave',phases),('leaked',phases-phases)]:
        left=.25*abs(1+np.exp(1j*phase))**2
        hot=np.maximum(left.sum(axis=1),12-left.sum(axis=1))
        events[name]+=(1.002*hot+1>=12*.998).sum()
trials=[]
for name,p in zip(events,[primary['photon'],primary['guaranteed'],fixed(8,12),1]):
    se=sqrt(p*(1-p)/B)
    obs=events[name]/B
    assert abs(obs-p)<=5*se+1/B
    trials.append(dict(case=name,prediction=p,events=events[name],mean=obs,se=se))
save("twolamps-trials",trials)

# Rotating which single pulse is missing within every block destroys
# all full runs even if each gate by itself is identical. Here efficiency 11/12.
# Alternatively, retain .95 photons per launch on average with 40% fully lit blocks.
N=6000
schedule=np.ones((N,12),int)
schedule[np.arange(N),np.arange(N)%12]=0
assert np.allclose(schedule.mean(axis=0),11/12) and np.all(schedule.prod(axis=1)==0)
controls=[]
for kind,pfull,marginal in [('independent emissions',(11/12)**12,11/12),
           ('one vacuum per block',0.,11/12),('independent at .95',.95**12,.95),
           ('one vacuum in 60% of blocks',.40,.95),('reject the last matching hit',0.,1-2**-11/12)]:
    controls.append(dict(case=kind,marginal=marginal,run=pfull*2**-11))
save("twolamps-controls",controls)
cost=[]
for eta,m in ((.95,8),(.5,4),(.5,8),(.1,16),(.1,32),(.1,64)):
    for err in (0.,.002,.02):
        v,u=minimum(m,2*err/(1+err))
        works=v<eta/2-1e-12
        size=log10=''
        if works:
            def passes(n):
                v,_=minimum(m,(2*err+1/n)/(1+err))
                return n*log(v/(eta/2))<=log(.1)
            hi=4
            while not passes(hi):
                hi*=2
            lo=1
            while hi>lo+1:
                mid=(hi+lo)//2
                if passes(mid):
                    hi=mid
                else:
                    lo=mid
            size=hi
            log10=-(log(2)+hi*log(eta/2))/log(10)
        cost.append(dict(eta=eta,m=m,error=err,limiting_bound=v,
                         length_for_tenfold=size,log10_blocks_per_photon_hit=log10))
save("twolamps-cost",cost)
assert risk<.001 and miss<.05
fig,(x,y)=figure('twolamps','Two receivers can work, at a price in waiting time')
for m,color in [(4,gray),(8,blue),(16,green)]:
    a=[r for r in rows if r['phases']==m and r['length']<=25]
    x.semilogy([r['length'] for r in a],[r['wave'] for r in a],label=f'Wave bound, {m} phases',c=color)
x.semilogy([r['length'] for r in a],[r['photon'] for r in a],label='Photon at 95%',c=orange,ls='--')
x.axvline(12,color=gray,ls=':')
x.set(xlabel='Launches in a block',ylabel='Probability of a full run',title='Finite reserves and 0.2% errors')
x.legend(fontsize=8)
a=np.arange(2,42,2)
for err,color in [(0.,green),(.002,blue),(.02,orange)]:
    y.plot(a,[2*minimum(m,2*err/(1+err))[0] for m in a],color=color,label=f'{100*err:g}% errors')
y.set(xlabel='Equally spaced phase choices',ylabel='Absorption needed by the bound',
      title='Asymptotic requirement')
y.legend(fontsize=8)
finish(fig,'twolamps')
