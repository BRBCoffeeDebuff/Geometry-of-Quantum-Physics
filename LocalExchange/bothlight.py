"""67G. Using both calibrated energies in a two-pulse test."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
from scipy.optimize import minimize_scalar
rng=np.random.default_rng(67007)
U=np.array([[1,1],[1,-1]])/np.sqrt(2)
prices=np.array([.55,5.5])
nu=.95
noise=.0001


def charge(x,y):
    return .5*((x in (1,2))+(y in (1,2))+int(x==y and x in (1,2)))


def mean_need(eta):
    return eta+.25*eta**2


def limit(cost):
    return 0. if cost<=1 else 1-np.sqrt(max(0.,cost*(2-cost)))


def construct(eta):
    C=mean_need(eta)
    # For unit mean in each slot, assign extra energy symmetrically when possible.
    p=[1-eta,eta/2,eta/2]
    avg=np.zeros(2)
    total=np.zeros(2)
    for a,b in product(range(3),repeat=2):
        r=(a==b and a!=0)
        x=np.full(2,.5)
        for t,z in enumerate([a,b]):
            w=.5*(z!=0)+.25*r
            if C>1:
                inc=np.array([w,w*(2-C)/C])
            else:
                inc=np.full(2,w+(1-C)/2)
            if z==1:
                inc=inc[::-1]
            x+=inc
            if z:
                x[2-z]-=1.
            assert min(x)>-1e-10
            x=np.minimum(x,.5)
            fields=U@np.sqrt(inc)
            avg+=p[a]*p[b]*abs(fields)**2
            total[t]+=p[a]*p[b]*sum(inc)
    assert max(abs(total-1))<1e-10
    return avg


def independent(eta):
    # Optimize different allocations on single-report and repeat patterns.
    # Their required credited totals are u and v. Move the remaining energy between them.
    u=eta-eta**2/2
    v=.75*eta**2
    free=2-u-v
    if free>=u+v:
        return 0.
    def cost(t):
        return .5*((np.sqrt(t)-np.sqrt(u))**2+(np.sqrt(free-t)-np.sqrt(v))**2)
    return minimize_scalar(cost,bounds=(0.,free),method='bounded',options={'xatol':1e-14}).fun


def route(occupations,p,e,mix):
    # Derive each measured count law by direct enumeration of distinguishable routes.
    dim=6 if mix else 4
    prob=np.zeros(dim)
    for k,w in enumerate(occupations):
        for event in product([0,1,2],repeat=k):
            f=w*np.prod([[1-e,e*p,e*(1-p)][j] for j in event])
            for i,j in product([0,1],repeat=2):
                first=min(1+int(mix),event.count(1)+i)
                second=min(1,event.count(2)+j)
                prob[2*first+second]+=f*noise**(i+j)*(1-noise)**(2-i-j)
    assert abs(sum(prob)-1)<1e-10
    return prob


def analytic(weights,e,V):
    def gen(q):
        return sum(w*q**k for k,w in enumerate(weights))
    each=(1-noise)*gen(1-e/2)-(1-noise)**2*gen(1-e)
    bright=nu*(1+V)/2
    quiet=(1-noise)*gen(1-nu*(1-V)/2)
    mean_bright=bright*(weights[1]+2*weights[2])+noise*(1-weights[2]*bright**2)
    direct=2*each+each**2
    monitor=prices@[mean_bright,1-quiet]/nu
    return direct,monitor


def benchmark(weights,e,V):
    direct=route(weights,.5,e,False)
    mixer=route(weights,(1+V)/2,nu,True)
    payment=sum(direct[x]*direct[y]*charge(x,y) for x,y in product(range(4),repeat=2))
    mon=sum(prob*(prices@[i//2,i%2])/nu for i,prob in enumerate(mixer))
    assert max(abs(np.array(analytic(weights,e,V))-[payment,mon]))<1e-10
    return dict(eta=e,V=V,payment=payment,monitor=mon,score=payment-2*mon,
                **{f'd{j}':w for j,w in enumerate(direct)},**{f'm{j}':w for j,w in enumerate(mixer)})


def sample(n,p,e,mix):
    number=rng.choice(3,n,p=[.005,.99,.005])
    out=(rng.random((n,2))<noise).astype(np.int8)
    for k in range(2):
        present=np.flatnonzero((number>k)&(rng.random(n)<e))
        out[present,(rng.random(len(present))>=p).astype(int)]+=1
    return np.minimum(out[:,0],1+int(mix))*2+np.minimum(out[:,1],1)


def simulate():
    n=3000000
    m=(rng.random(n)<1/3)
    n1=int(sum(m))
    n2=int(sum(rng.random(n-n1)<.5))
    rows,full=[],[]
    stats=[]
    for i,B in enumerate([n1,n2,n-n1-n2]):
        if i==0:
            a=sample(B,.999,nu,True)
            b=np.zeros(B,dtype=int)
        else:
            a=sample(B,.5,.97,False)
            b=sample(B,.999,nu,True) if i==1 else sample(B,.5,.97,False)
        counts=np.bincount(a*6+b,minlength=36)
        for j,v in enumerate(counts):
            full.append(dict(choice=i,first=j//6,second=j%6,blocks=v))
        if i==2:
            rates=np.array([[charge(x,y) for y in range(4)] for x in range(4)])
            scores=rates[a,b]
        else:
            q=a if i==0 else b
            scores=-(prices[0]*(q//2)+prices[1]*(q%2))/nu
        stats.append(3*scores)
        rows.append(dict(choice=i,N=B,mean=scores.mean(),contribution=3*scores.sum()/n))
    s=np.concatenate(stats)
    rows.append(dict(choice='all',N=n,mean=s.mean(),contribution=s.mean(),se=s.std(ddof=1)/np.sqrt(n)))
    for r in rows[:-1]:
        r['se']=''
    save('bothlight-trials',rows)
    save('bothlight-patterns',full)


checks=[]
for eta in [0.,.5,.8,.9,1.,.85,.97]:
    b,d=construct(eta)
    opt=independent(eta)
    bound=limit(mean_need(eta))
    assert max(abs(d-bound),abs(opt-d))<1e-7
    checks.append(dict(eta=eta,C=mean_need(eta),analytic=bound,observed=d,optimizer=opt,bright=b))
save('bothlight-check',checks)
data=[benchmark([.005,.99,.005],e,v) for e,v in [(.97,.998),(.97,.95),(.9,.988)]]
data.append(benchmark([0.,1.,0.],1.,1.))
save('bothlight-data',data)
simulate()
controls=[]
for scale in [1e-4,1.,1e4]:
    field=(rng.normal(size=(2,4000,4))+1j*rng.normal(size=(2,4000,4)))*np.sqrt(scale)
    e=np.sum(abs(field)**2,axis=2)
    B,D=np.sum(abs((field[0]+field[1])/np.sqrt(2))**2,axis=1),np.sum(abs((field[0]-field[1])/np.sqrt(2))**2,axis=1)
    chargeable=prices[0]*np.minimum(2,B)+prices[1]*np.minimum(1,D)
    slack=chargeable-np.minimum(1,e.max(axis=0))
    assert min(slack)>=-1e-10
    controls.append(dict(test='random',scale=scale,worst_slack=min(slack)))
# Both arms get one unit in phase. Capping at a single bright count can hide it.
for cap in [2.,1.]:
    controls.append(dict(test='bright_cap',scale=cap,worst_slack=prices[0]*min(cap,2.)-1))
# If forewarned, send one whole energy unit to each prescribed winner on direct runs.
# Send equal aligned waves at all probed gates. Ideal independent fair records.
controls.append(dict(test='leak',scale=1,worst_slack=2*prices[0]-mean_need(1)))
save('bothlight-control',controls)
fig,(a,b)=figure('bothlight','Fluctuating pulse energy can restore cancellation only up to a limit')
es=np.linspace(0.,1.,301)
a.plot(es,[mean_need(x) for x in es],c=blue,label='Needed in marked arms')
a.axhline(1,c=orange,ls='--',label='Available at perfect cancellation')
a.axvline(2*(np.sqrt(2)-1),c=gray,ls=':')
a.set(xlabel='Probability of a single mark per gate',ylabel='Energy over two gates')
a.legend(fontsize=8,loc='upper left')
b.plot(es,[limit(mean_need(x))/2 for x in es],c=green)
b.scatter([z['eta'] for z in checks],[z['optimizer']/2 for z in checks],c=blue,s=22,label='Numerical allocation')
b.set(xlim=(.74,1.01),xlabel='Probability of a single mark per gate',ylabel='Minimum mean dark energy per gate')
b.legend(fontsize=8,loc='upper left')
finish(fig,'bothlight')
