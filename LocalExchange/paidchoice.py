"""67J. Unpredictable basis choice, a local budget and only paid reports."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
from collections import defaultdict
rng=np.random.default_rng(67010)
mix=np.array([[1,1],[1,-1]])/np.sqrt(2)
p0=1/3
n=192


def bound(p):
    return (1+np.hypot(p,1-p))/2


def optics():
    checks=[]
    for p in [0.,p0,.5,1.,.2,.8]:
        score=np.diag([p,0.])+(1-p)*np.outer(mix[0],mix[0])
        eigen,v=np.linalg.eigh(score)
        v=v[:,-1]
        peak=p*max(abs(v)**2)+(1-p)*abs((mix@v)[0])**2
        assert max(abs(peak-bound(p)),abs(peak-max(eigen)))<1e-9
        def objective(a):
            # Each row is a different pulse. Include unresolved components.
            u=(abs(a)**2).sum(axis=2)
            h=np.sum(abs((a[:,0]+a[:,1])/np.sqrt(2))**2,axis=1)
            return (p*u.max(axis=1)+(1-p)*h)/u.sum(axis=1)
        z=rng.normal(size=(12000,2,4))+1j*rng.normal(size=(12000,2,4))
        random=objective(z).max()
        assert random<=peak+1e-10
        errors=[]
        for N in [17,129,1025]:
            angle=np.linspace(0,np.pi/2,N)
            errors.append(peak-max(objective(np.stack((np.cos(angle),np.sin(angle)),axis=1)[:,:,None])))
        checks.append(dict(p=p,bound=bound(p),matrix=max(eigen),field=peak,
                       grid17=errors[0],grid129=errors[1],grid1025=errors[2],random_max=random))
    save('paidchoice-optics',checks)


def counter(weights,prob,e,d):
    pattern=np.zeros(4)
    for number,w in enumerate(weights):
        for events in product(range(3),repeat=number):
            weight=w*np.prod([[1-e,e*prob,e*(1-prob)][k] for k in events])
            for a,b in product([0,1],repeat=2):
                idx=2*int(a or 1 in events)+int(b or 2 in events)
                pattern[idx]+=weight*d**(a+b)*(1-d)**(2-a-b)
    return pattern


def expectation(q,K):
    # One step on every physical gate. q includes the chance of choosing direct.
    prob={(K,K):1.}
    total=0.
    for _ in range(n):
        new=defaultdict(float)
        for (x,y),mass in prob.items():
            new[x,y]+=mass*(1-q)
            for a in [0,1]:
                w=max(0.,1-(x,y)[a])
                key=(min(K,x+w-(a==0)),min(K,y+w-(a==1)))
                new[key]+=q*mass/2
                total+=q*mass*w/2
        prob=new
    return total/n


def prediction(label,e=.99,V=.996,K=.5,weights=(.001,.998,.001),d=.00001,p=p0):
    f=counter(weights,.5,e,d)
    g=counter(weights,(1+V)/2,e,d)
    G=lambda t:sum(w*t**k for k,w in enumerate(weights))
    q=2*p*((1-d)*G(1-e/2)-(1-d)**2*G(1-e))
    r=(1-p)*(1-(1-d)*G(1-e*(1+V)/2))
    assert max(abs(q-p*(f[1]+f[2])),abs(r-(1-p)*(g[2]+g[3])))<1e-10
    cost=expectation(q,K)
    if K==.5:
        assert abs(cost-(.75*q-(1-(1-q)**n)/(4*n)))<1e-10
    return dict(case=label,K=K,p=p,e=e,V=V,direct_sole=q,bright=r,bill=cost,
                score=cost+r-K/n,limit=bound(p),**{f'd{i}':w for i,w in enumerate(f)},
                **{f'm{i}':w for i,w in enumerate(g)})


def simulate():
    size=80000
    last=np.zeros(size,int)
    bill=np.zeros(size,int)
    counts=np.zeros((size,8),dtype=np.int16)
    bright=np.zeros(size,int)
    indices=np.arange(size)
    for _ in range(n):
        direct=rng.random(size)<p0
        u=rng.random(size)
        number=(u>=.001).astype(int)+(u>=.999).astype(int)
        flags=rng.random((size,2))<.00001
        for k in [0,1]:
            idx=np.flatnonzero((number>k)&(rng.random(size)<.99))
            port=(rng.random(len(idx))>=np.where(direct[idx],.5,.998)).astype(int)
            flags[idx,port]=True
        symbol=flags@[2,1]
        counts[indices,symbol+4*(~direct)]+=1
        hit=direct&np.isin(symbol,[1,2])
        bill[hit]+=1+(symbol[hit]==last[hit]).astype(int)
        last[hit]=symbol[hit]
        bright+=(~direct)&flags[:,0]
    assert (counts.sum(axis=1)==n).all() and (bright==counts[:,6]+counts[:,7]).all()
    score=(bill/2+bright-.5)/n
    save('paidchoice-trials',[dict(blocks=size,gates=n,mean=score.mean(),
              se=score.std(ddof=1)/np.sqrt(size),direct_bill=bill.mean()/(2*n),
              bright_rate=bright.mean()/n,**{f'p{i}':v for i,v in enumerate(counts.sum(axis=0))})])
    save('paidchoice-hist',[dict(half_units=int(k),blocks=int(v)) for k,v in
              zip(*np.unique(bill+2*bright-1,return_counts=True))])


def funded():
    # An adaptive, fully funded source, a leak, and uncalibrated mark prices.
    # The leak knows the realized switch and routes the whole payment.
    # In both cases the switch is random and every launch has unit input.
    rows=[]
    for label in ['adaptive','leak','power','larger_store']:
        B=3000
        x=np.full((B,3),.5 if label!='larger_store' else 10.)
        K=x[0,0]
        last=np.zeros(B,int)
        bill=np.zeros(B)
        lights=np.zeros(B)
        total=np.zeros(B)
        failed=0
        for _ in range(n):
            # Point the stronger arm toward the last direct lamp, adapting to the past.
            which=np.where(last==0,rng.integers(1,3,B),last)
            a=.5*(1+p0/np.hypot(p0,1-p0))
            win=np.where(which==1,a,1-a)
            if label in ('power','larger_store'):
                win=np.ones(B)*.5
            wave=np.column_stack((np.sqrt(win),np.sqrt(1-win)))
            direct=rng.random(B)<p0
            if label=='leak':
                which=rng.integers(1,3,B)
                wave[~direct]=1/np.sqrt(2)
                wave[direct]=np.eye(2)[which[direct]-1]
            income=np.column_stack((direct[:,None]*wave**2,(~direct)*((wave@mix[0])**2)))
            x+=income
            if label in ('power','larger_store'):
                which=rng.integers(1,3,B)
            target=np.where(direct,which-1,2)
            idx=np.arange(B)
            can=x[idx,target]>=1-1e-12
            failed+=sum(~can)
            if label=='power':
                can[:]=True
            x[idx[can],target[can]]-=1
            x=np.clip(x,0,K)
            lights+=can&(~direct)
            hit=can&direct
            bill[hit]+=.5+.5*(last[hit]==which[hit])
            last[hit]=which[hit]
            total+=np.sum(wave**2,axis=1)
        score=(bill+lights-.5)/n
        rows.append(dict(case=label,K=K,attempts_short=failed,mean_input=total.mean()/n,
                    scored_as_half=score.mean(),se=score.std(ddof=1)/np.sqrt(B)))
    save('paidchoice-control',rows)


optics()
cases=[prediction('primary'),prediction('perfect',1.,1.,weights=(0.,1.,0.),d=0.),
       prediction('loss',e=.95),prediction('phase',V=.95),prediction('dephased',V=0.),
       prediction('larger',K=1.)]
save('paidchoice-data',cases)
simulate()
funded()
fig,(a,b)=figure('paidchoice','Use one setting to count repeated bills and the other to count bright marks')
ps=np.linspace(0,1,201)
a.plot(ps,bound(ps),c=blue,label='Wave upper bound')
a.plot(ps,1-ps/4,c=orange,label='Ideal photon, long blocks')
a.axvline(p0,c=gray,ls=':')
a.set(xlabel='Probability of direct measurement',ylabel='Credited energy per launch')
a.legend(fontsize=8)
names=['Primary','Perfect','95% absorption','95% contrast','No contrast','Larger store']
score=np.array([x['score']-bound(p0) for x in cases])
b.barh(names,score,color=[green if v>0 else gray for v in score])
b.axvline(0,c=blue,lw=1)
b.set(xlabel='Predicted score minus wave bound')
b.invert_yaxis()
finish(fig,'paidchoice')
