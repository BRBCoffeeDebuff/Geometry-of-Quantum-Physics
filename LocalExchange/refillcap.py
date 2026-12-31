"""67I. A bright wave both fills a store and pays a mark."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import minimize_scalar
from itertools import product
from math import factorial
rng=np.random.default_rng(67009)
alpha,beta=.55,5.5
M=np.array([[1,1],[1,-1]],dtype=float)/np.sqrt(2)


def price(x,y,B,D):
    u,v=abs(M@np.array([x,y]))**2
    return alpha*min(u,B)+beta*min(v,D)


def numeric(q,B,D):
    # Phase extrema suffice by concavity in the real overlap.
    # Scan amplitude and optimize separately around each sampled minimum.
    s=np.sqrt(q)
    grid=np.linspace(-s,s,251)
    cost=[price(s,y,B,D) for y in grid]
    values=[cost[0],cost[-1]]
    for i in range(1,len(grid)-1):
        if cost[i]<=min(cost[i-1],cost[i+1]) and cost[i]<max(cost[i-1],cost[i+1]):
            ans=minimize_scalar(lambda y:price(s,y,B,D),bounds=(grid[i-1],grid[i+1]),method='bounded')
            values.append(ans.fun)
    return min(values)


def stress(K,caps,dark):
    n=max(1,int(np.ceil(K)))
    drain=[0.]*(n-1)+[n-K]
    charges=drain+[1+K]+drain
    x=K
    score=0.
    for t,q in enumerate(charges):
        x=min(K,x+q-1)
        assert x>=-1e-9
        a=np.sqrt(q)
        b=a*((-1 if dark else 1) if t==n else (beta-alpha)/(beta+alpha))
        score+=price(a,b,*caps)
    return 2*n+1-K-score


def replay(B):
    lamps=[1]*3+[2]*3+[1]*3+[0]*7
    inc=[.5,1.5,.5]*2+[.5,2.,.5]+[0.]*7
    x=np.ones(2)/2
    total=0.
    for k,q in zip(lamps,inc):
        x+=q
        if k:
            x[k-1]-=1
        assert min(x)>=0
        x=np.minimum(x,.5)
        total+=price(np.sqrt(q),np.sqrt(q),B,1)
    return total,(7.5-total)/16


def poisson_clipped(x,k):
    z=.95*x
    return k-np.exp(-z)*sum((k-i)*z**i/factorial(i) for i in range(k))


grid,checks=[],[]
for K in [0.,.5,1.,.75,1.25]:
    for dark in [False,True]:
        for scale in [.99,1.,1.01]:
            caps=[(1+K)/alpha,(1+K)/beta]
            caps[int(dark)]*=scale
            gap=stress(K,caps,dark)
            assert abs(gap-(1-scale)*(1+K))<1e-9
            grid.append(dict(K=K,channel='dark' if dark else 'bright',scale=scale,
                        bright_max=caps[0],dark_max=caps[1],excess=gap))
for B,D in [(2,1),(3,1),(3,.25),(3,.3)]:
    for q in [.2,.75,1.,1.5,3.,12.]:
        expected=min(q,alpha*B,beta*D)
        opt=numeric(q,B,D)
        assert abs(expected-opt)<1e-7
        checks.append(dict(B=B,D=D,q=q,least=expected,optimized=opt))
save('refillcap-data',grid)
save('refillcap-minimum',checks)
save('refillcap-control',[dict(cap=k,registered=replay(k)[0],score=replay(k)[1],
              atcap_poisson=poisson_clipped(k,k),needed=.95*k) for k in [1,2,3]])

# Compare actual local fill evolution and the bill on random inputs.
def random_histories():
    rows=[]
    for K in [0.,.5,1.,.75,1.25]:
        x=np.full((2,4000),K)
        common=x.copy()
        margin=np.zeros(4000)
        for _ in range(50):
            wave=(rng.normal(size=x.shape)+1j*rng.normal(size=x.shape))*10**rng.uniform(-3,1,(1,4000))
            true=abs(wave)**2
            B,D=abs(M@wave)**2
            p=alpha*np.minimum(B,(1+K)/alpha)+beta*np.minimum(D,(1+K)/beta)
            x+=true
            pick=rng.integers(2,size=4000)
            one=np.arange(4000)
            marks=np.zeros_like(x)
            marks[pick,one]=x[pick,one]>=1
            x=np.minimum(K,x-marks)
            need=np.maximum(0,(marks-common).max(axis=0))
            common=np.minimum(K,common+need-marks)
            margin+=p-need
            assert min(margin)>-1e-8
        rows.append(dict(K=K,smallest_margin=min(margin),mean=np.mean(margin)))
    save('refillcap-paths',rows)


def channels(V):
    prob=np.zeros(8)
    p=[.05,.95*(1+V)/2,.95*(1-V)/2]
    for n,weight in enumerate([.005,.99,.005]):
        for inputs in product(range(3),repeat=n):
            for l,r in product([0,1],repeat=2):
                idx=2*(l+inputs.count(1))+min(1,r+inputs.count(2))
                prob[idx]+=weight*np.prod([p[i] for i in inputs])*.0001**(l+r)*.9999**(2-l-r)
    return prob


def charge(j):
    return (alpha*(j//2)+beta*(j%2))/.95


def predicted(V):
    law=channels(V)
    def g(t):
        return .005+.99*t+.005*t*t
    eta=2*(.9999*g(.55)-.9999**2*g(.1))
    common=.75*eta-(1-(1-eta)**16)/64
    probe=law@charge(np.arange(8))
    simple=(alpha*(.95*(1+V)/2+.0001)+beta*(1-.9999*g(1-.95*(1-V)/2)))/.95
    assert abs(simple-probe)<1e-10
    return dict(V=V,eta=eta,common=common,probe=probe,score=common-probe,
                **{f'p{i}':v for i,v in enumerate(law)})


def sample(n,mixer):
    m=rng.choice(3,n,p=[.005,.99,.005])
    out=(rng.random((n,2))<.0001).astype(np.int8)
    for j in range(2):
        ids=np.flatnonzero((m>j)&(rng.random(n)<(.95 if mixer else .9)))
        out[ids,(rng.random(len(ids))>=(.994 if mixer else .5)).astype(int)]+=1
    return 2*np.minimum(out[:,0],3 if mixer else 1)+np.minimum(out[:,1],1)


def experiments():
    n=1500000
    sums=np.zeros(2)
    hist=np.zeros((17,8),int)
    records=np.zeros(33,int)
    flags=np.zeros((17,4),int)
    for _ in range(n//30000):
        # Pre-sampling an independent stop is equivalent here because the simulated
        # source receives no input from the switch. Gate zero means all direct.
        t=rng.integers(0,32,size=30000)
        t[t>16]=0
        score=np.zeros(len(t))
        bill=np.zeros(len(t),int)
        prev=np.zeros(len(t),int)
        for u in range(1,17):
            idx=np.flatnonzero(t==u)
            code=sample(len(idx),True)
            hist[u]+=np.bincount(code,minlength=8)
            score[idx]=-2*charge(code)
            idx=np.flatnonzero((t>u)|(t==0))
            direct=sample(len(idx),False)
            np.add.at(flags,(t[idx],direct),1)
            valid=(direct==1)|(direct==2)
            k=idx[valid]
            bill[k]+=1+(prev[k]==direct[valid]).astype(int)
            prev[k]=direct[valid]
        score[t==0]=bill[t==0]/16
        records+=np.bincount(bill[t==0],minlength=33)
        sums+=[score.sum(),score@score]
    N=sum(records)
    assert N+hist.sum()==n and 16*N==flags[0].sum()
    assert all(sum(flags[i])==(i-1)*sum(hist[i]) for i in range(1,17))
    save('refillcap-counts',[dict(t=i,N=N if i==0 else sum(hist[i]),**{f'p{j}':u for j,u in enumerate(hist[i])},
                        **{f'd{j}':u for j,u in enumerate(flags[i])}) for i in range(17)])
    save('refillcap-bills',[dict(half_units=i,N=u) for i,u in enumerate(records)])
    mean=sums[0]/n
    save('refillcap-trials',[dict(N=n,direct=N,score=mean,se=np.sqrt((sums[1]/n-mean**2)/(n-1)),
          direct_charge=records@np.arange(33)/(32*N),probe_charge=hist.sum(axis=0)@charge(np.arange(8))/(n-N))])


save('refillcap-scores',[predicted(v) for v in [.988,.95]])
random_histories()
experiments()
fig,(a,b)=figure('refillcap','A pulse can pay now and leave enough for the next mark')
x=np.arange(1,4)
a.bar(x,[.5,1,.5],color=blue,label='Incoming used now')
a.bar(x,[0,.5,0],bottom=[.5,1,.5],color=green,label='Incoming saved')
a.bar(x,[.5,0,.5],bottom=[.5,1,.5],color='#c1d3df',label='From store')
a.set(xticks=x,xlabel='Three consecutive marks at one lamp',ylabel='Units spent or saved',ylim=(0,2.35))
a.legend(fontsize=8,ncol=2)
xs=np.linspace(0,2,151)
b.plot(xs,(1+xs)/alpha,color=blue,label='Minimum bright range')
b.axhline(2,c=orange,ls='--',label='Old cap')
b.axhline(3,c=green,ls=':',label='Revised cap')
b.scatter([.5],[1.5/alpha],c=blue)
b.set(xlabel='Capacity per lamp',ylabel='Bright meter range in payment units')
b.legend(fontsize=8,loc='upper left')
finish(fig,'refillcap')
