"""Rebuild Note 67L. Input energies are in units of one irreversible payment."""
from math import sqrt, exp
from common import np, save, figure, finish, blue, orange, gray, green

rng = np.random.default_rng(67012)
n, blocks, p, K = 192, 2000, 1/3, .5
lam, L, cut, bias = (3+sqrt(5))/6, 1+K, .014, .003
cap = L/lam
assert abs(np.linalg.eigvalsh([[2/3,1/3],[1/3,1/3]])[-1]-lam)<1e-12
idx = np.arange(blocks)
zero = lambda: np.zeros(blocks)

def trial(label, total, bill, target=None):
    raw = (bill-lam*total)/n
    bounded = (bill-lam*np.minimum(total,n*cap))/n
    error = raw.std(ddof=1)/sqrt(blocks)
    if target is not None:
        assert abs(raw.mean()-target) <= 5*error+1e-10
    trials.append(dict(case=label, budget=total.mean()/n, credit=bill.mean()/n,
                       raw=raw.mean(), raw_se=error,
                       capped=bounded.mean(), overflow=int((total>n*cap).sum()),
                       prediction=target if target is not None else ''))

def update(direct, bright, memory, fills):
    # direct labels 0 for no sole payment or 1 and 2 for A and B
    cost = (direct>0)*(.5+.5*(direct==memory))
    memory[direct>0] = direct[direct>0]
    pay = np.stack([direct==1,direct==2],axis=1)
    extra = np.maximum(0,(pay-fills).max(axis=1))
    fills[:] = np.minimum(K,fills+extra[:,None]-pay)
    assert np.array_equal(cost,extra)
    return cost+bright

def photon(e):
    d, V = 1e-5,.996
    def G(z):
        return .001+.998*z+.001*z*z
    q = 2*p*((1-d)*G(1-e/2)-(1-d)**2*G(1-e))
    r = (1-p)*(1-(1-d)*G(1-e*(1+V)/2))
    target = .75*q+r-(1-(1-q)**n)/(4*n)-K/n-lam
    bill, absorbed, escaped, sent = zero()-K,zero(),zero(),zero()
    memory, fills = zero(),np.full((blocks,2),K)
    for _ in range(n):
        direct = rng.random(blocks)<p
        photons = rng.choice([0,1,2],blocks,p=[.001,.998,.001])
        hits = rng.random((blocks,2))<d
        for j in range(2):
            arm = rng.random(blocks)>=np.where(direct,.5,(1+V)/2)
            stop = (photons>j)&(rng.random(blocks)<e)
            hits[idx,arm.astype(int)] |= stop
            absorbed += stop
            escaped += (photons>j)&~stop
        sent += photons
        sole = np.where(direct&(hits[:,0]^hits[:,1]),1+hits[:,1],0)
        bill += update(sole,~direct&hits[:,0],memory,fills)
    assert np.array_equal(sent,absorbed+escaped)
    trial("photon "+str(e),absorbed+escaped,bill,target)
    if e==.99:
        trial("add all possible ending stores",sent+4*K,bill,target-4*K*lam/n)
    return target

def waves(burst):
    bill, sent, actual, upper = zero()-K, zero(), zero(),zero()
    memory, fills = zero(), np.full((blocks,2),K)
    store = np.full((blocks,4),K)
    initial = store.sum(axis=1)
    waste, heat, history = zero(),zero(),zero()
    for t in range(n):
        if burst:
            total = np.where(rng.random(blocks)<.01,1e3, .75+.5*(history==1))
            ang = .3+.35*(history==0)+rng.uniform(-.2,.2,blocks)
            ph = rng.uniform(-.45,.45,blocks)
            a, b = np.sqrt(total)*np.cos(ang),np.sqrt(total)*np.sin(ang)*np.exp(1j*ph)
            a,b = np.where(history==2,b,a),np.where(history==2,a,b)
        else:
            a,b = np.ones(blocks),np.ones(blocks)
        aa,bb,plus,minus = abs(a)**2,abs(b)**2,abs(a+b)**2/2,abs(a-b)**2/2
        u,v = np.minimum(L,np.maximum(aa,bb)), np.minimum(L,plus)
        assert np.max(p*u+(1-p)*v-lam*np.minimum(cap,aa+bb))<1e-9
        route = rng.random(blocks)<p
        actual += np.where(route,u,v)
        upper += np.minimum(cap,aa+bb)
        sent += aa+bb
        available = store + np.stack([aa*route,bb*route,plus*~route,minus*~route],axis=1)
        if burst:
            pick = (available[:,1]>available[:,0]).astype(int)
        else:
            pick = rng.integers(2,size=blocks)
        dest = np.where(route,pick,2)
        pay = available[idx,dest]>=1
        available[idx,dest] -= pay
        waste += np.maximum(available-K,0).sum(axis=1)
        store = np.minimum(available,K)
        heat += pay
        sole = np.where(route&pay,1+pick,0)
        bill += update(sole,~route&pay,memory,fills)
        history = sole
    audit = heat+waste+store.sum(axis=1)-initial
    assert np.max(abs(audit-sent))<1e-9 and np.max(bill-actual)<1e-9
    assert np.max(upper-np.minimum(audit,cap*n))<1e-9
    trial('adaptive bursts' if burst else 'equal inputs',audit,bill)
    if not burst:
        trial('omit dumped light',heat,bill)
        trial('cap total at n',np.minimum(n,audit),bill)

trials=[]
mean = photon(.99)
weak = photon(.95)
waves(True)
waves(False)
save('alltheheat-trials',trials)
risk = exp(-2*n*blocks*((cut-bias)/L)**2)
miss = exp(-2*n*blocks*((mean-cut-bias)/(1+2*lam))**2)
clip_bias = (2*lam-L)*exp(-n*(cap-1)**2/2)
assert risk<.001 and mean>cut+bias and miss<.05 and weak<cut
save('alltheheat-check',[dict(eigenvalue=lam,cap=cap,block_range=n*cap,
    raw_mean=mean,clip_correction_bound=clip_bias,false_upper=risk,miss_upper=miss,
    margin_for_extra_energy=(mean-cut-bias)/lam)])
rows = []
for s in np.linspace(.9,2,221):
    rows.append(dict(cap=s,equal_wave=.75*p+(1-p)-(1-(1-p)**n)/(4*n)-K/n-lam*s,
                     photon_overcharge=mean-lam*(s-1)))
save('alltheheat-data',rows)
fig,(x,y)=figure('alltheheat','Which energy does the instrument miss?')
a = np.array([r['cap'] for r in rows])
x.plot(a,[r['equal_wave'] for r in rows],color=blue)
x.axvline(cap,color=green,ls='--',label='Proved safe range')
x.scatter([1,2],[rows[i]['equal_wave'] for i in (20,220)],color=orange,zorder=5)
x.set(xlabel='Block meter ceiling / gates',ylabel='Expected excess',title='Two units sent, one spent per launch')
x.legend(loc='lower left')
extra = np.linspace(0,.04)
y.plot(100*extra,mean-lam*extra,color=blue,label='Photon benchmark')
y.axhline(cut+bias,ls='--',color=orange,label='Cut plus error allowance')
y.scatter([100*4*K/n],[mean-lam*4*K/n],color=green,label='Allow all four final reserves')
y.set(xlabel='Extra budget per gate (% of a payment)',title='How much overcount can we afford?')
y.legend(loc='lower left',fontsize=9)
for ax in x,y:
    ax.axhline(0,color=gray,lw=.75)
finish(fig,'alltheheat')
