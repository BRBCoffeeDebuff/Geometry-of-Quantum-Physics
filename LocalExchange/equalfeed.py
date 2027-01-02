"""67H. Equal funding and one surprise interferometric observation."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
from collections import defaultdict
from scipy.optimize import brentq,linprog
rng=np.random.default_rng(67008)


def topup(x,y,a,K):
    if not a:
        return x,y,0.
    p=max(0.,1-(x if a==1 else y))
    return min(K,x+p-(a==1)),min(K,y+p-(a==2)),p


def path(marks,K):
    x=y=K
    cost=0.
    for a in marks:
        x,y,p=topup(x,y,a,K)
        cost+=p
    return cost


def reflected(marks,K):
    z=0.
    spill=0.
    for a in marks:
        raw=z+int(a==1)-int(a==2)
        z=max(-K,min(K,raw))
        spill+=abs(z-raw)
    return max(0.,(sum(a>0 for a in marks)+abs(z)+spill)/2-K)


def intervals(marks,K):
    n=len(marks)
    best=[0.]
    for t in range(n):
        value=best[-1]
        counts=[0]*3
        for s in range(t,-1,-1):
            counts[marks[s]]+=1
            value=max(value,best[s]+max(counts[1:])-K)
        best.append(value)
    return best[-1]


def continuous(marks,K):
    n=len(marks)
    # Variable common income then two sets of terminal fills.
    lag=np.eye(n)-np.eye(n,k=-1)
    A=np.c_[-np.vstack((np.eye(n),np.eye(n))),np.kron(np.eye(2),lag)]
    b=-np.array([np.array(marks)==j for j in [1,2]],dtype=float)
    b[:,0]+=K
    result=linprog(np.r_[np.ones(n),np.zeros(2*n)],A_ub=A,b_ub=b.ravel(),
                   bounds=[(0,None)]*n+[(0,K)]*(2*n),method='highs')
    assert result.success
    return result.fun


def rate(K):
    m=int(2*K)
    f=2*K-m
    return .5*(1+(1-f)/(m+1)+f/(m+2))


def means(n,K,eta):
    prob={(K,K):1.}
    total=0.
    out={}
    for t in range(1,n+1):
        nxt=defaultdict(float)
        for (x,y),weight in prob.items():
            for a,r in enumerate((1-eta,eta/2,eta/2)):
                X,Y,b=topup(x,y,a,K)
                nxt[X,Y]+=r*weight
                total+=r*weight*b
        prob=nxt
        out[t]=total/t
        if K==.5:
            assert abs(out[t]-(.75*eta-(1-(1-eta)**t)/(4*t)))<1e-9
    return out


def threshold(n,K):
    if means(n,K,1.)[n]<=.5:
        return 1.
    return brentq(lambda eta:means(n,K,eta)[n]-.5,0,1)


def channels(e,V,probe):
    efficiency=.95 if probe else e
    pr=(1+V)/2 if probe else .5
    weights=[1-efficiency,efficiency*pr,efficiency*(1-pr)]
    law=np.zeros(6 if probe else 4)
    for n,p in enumerate([.005,.99,.005]):
        for choices in product(range(3),repeat=n):
            for i,j in product(range(2),repeat=2):
                w=p*np.prod([weights[c] for c in choices])*.0001**(i+j)*.9999**(2-i-j)
                u=min(1+int(probe),choices.count(1)+i)
                v=min(1,choices.count(2)+j)
                law[u*2+v]+=w
    assert abs(law.sum()-1)<1e-12
    return law


def probe_score(code):
    return (.55*(code//2)+5.5*(code%2))/.95


def simulate():
    n,B=16,1500000
    direct=channels(.9,.988,False)
    probe=channels(.9,.988,True)
    size=30000
    T=np.zeros((n+1,6),int)
    flags=np.zeros((n+1,4),int)
    costs=np.zeros(2*n+1,int)
    sizeby=np.zeros(n+1,int)
    total=squares=0.
    for _ in range(B//size):
        x=y=np.full(size,.5)
        running=np.zeros(size)
        live=np.ones(size,dtype=bool)
        result=np.zeros(size)
        stop=np.zeros(size,dtype=int)
        # Use conditional probabilities, without generating a future choice list.
        counts=np.zeros((size,4),int)
        for t in range(n):
            ids=np.flatnonzero(live)
            idx=ids[rng.random(len(ids))<1/(2*n-t)]
            stop[idx]=t+1
            live[idx]=False
            response=rng.choice(6,size=len(idx),p=probe)
            T[t+1]+=np.bincount(response,minlength=6)
            result[idx]=-2*probe_score(response)
            inds=np.flatnonzero(live)
            flag=rng.choice(4,len(inds),p=direct)
            counts[inds,flag]+=1
            a=np.zeros(size,int)
            a[inds]=flag
            # Codes 1 and 2 exchange the arm names. Use either convention throughout.
            extra=np.where(a==1,1-x,np.where(a==2,1-y,0))
            running+=extra
            x=np.minimum(.5,x+extra-(a==1))
            y=np.minimum(.5,y+extra-(a==2))
        result[live]=2*running[live]/n
        costs+=np.bincount(np.rint(2*running[live]).astype(int),minlength=2*n+1)
        sizeby+=np.bincount(stop,minlength=n+1)
        for t in range(n+1):
            flags[t]+=counts[stop==t].sum(axis=0)
        total+=result.sum()
        squares+=(result**2).sum()
    assert all(sum(flags[t])==sizeby[t]*(t-1 if t else n) for t in range(n+1))
    assert all(sum(T[t])==sizeby[t] for t in range(1,n+1))
    mean=total/B
    save('equalfeed-trials',[dict(N=B,direct_blocks=sizeby[0],mean=mean,
                se=np.sqrt((squares/B-mean**2)/(B-1)),direct_cost=np.arange(len(costs))@costs/(2*n*sizeby[0]))])
    save('equalfeed-probes',[dict(stop=t,blocks=sizeby[t],**{f'flags{i}':v for i,v in enumerate(flags[t])},
                **{f'mix{i}':v for i,v in enumerate(T[t])}) for t in range(n+1)])
    save('equalfeed-bills',[dict(half_units=i,blocks=count) for i,count in enumerate(costs)])


# Post-run falsification check. Keep the registered comparison above unchanged.
def capped_control():
    marks=[1]*3+[2]*3+[1]*3+[0]*7
    powers=[.5,1.5,.5]*2+[.5,2.,.5]+[0.]*7
    x=y=.5
    rows=[]
    for t,(a,power) in enumerate(zip(marks,powers)):
        x=min(.5,x+power-int(a==1))
        y=min(.5,y+power-int(a==2))
        assert min(x,y)>=0
        rows.append(dict(gate=t+1,mark=a,each=power,bright=2*power,fillA=x,fillB=y,
                         cost=path(marks[:t+1],.5),charged=.55*min(2,2*power)))
    score=(path(marks,.5)-sum(r['charged'] for r in rows))/16
    assert 2*sum(powers)==16 and abs(score-.05625)<1e-10
    save('equalfeed-failure',rows)


capped_control()
grid,curves,checks=[],[],[]
for K in [0.,.5,1.,2.,.75,1.25]:
    for n in [2,4,16,64]:
        curves.append(dict(n=n,K=K,threshold=threshold(n,K),infinite=.5/rate(K)))
    for eta in [0.,.5,.9,1.,.8]:
        m=means(1024,K,eta)
        for n in [2,4,16,64,1024]:
            grid.append(dict(K=K,eta=eta,n=n,minimum=m[n],limit=eta*rate(K)))
    for marks in product(range(3),repeat=6):
        a=path(marks,K)
        assert abs(a-reflected(marks,K))<1e-8 and abs(a-intervals(marks,K))<1e-8
    for label,marks in [('same',[1]*16),('alternating',[1,2]*8),('blank',[0]*16),
                        ('random',rng.integers(0,3,size=34))]:
        a=path(marks,K)
        b=continuous(marks,K)
        assert max(abs(a-reflected(marks,K)),abs(a-intervals(marks,K)),abs(a-b))<1e-8
        checks.append(dict(K=K,case=label,greedy=a,lp=b,intervals=intervals(marks,K),
                           reflected=reflected(marks,K)))
save('equalfeed-check',checks)
save('equalfeed-data',grid)
save('equalfeed-threshold',curves)
test=[]
for e,V,K,n in [(.9,.988,.5,16),(.9,.988,.5,2),(.9,.95,.5,16),(.5,.988,.5,16),
                (.97,.988,.5,16),(.9,.988,1.,16)]:
    pi=channels(e,V,False)
    cost=means(n,K,pi[1]+pi[2])[n]
    meter=channels(e,V,True)@probe_score(np.arange(6))
    test.append(dict(e=e,V=V,K=K,n=n,sole=pi[1]+pi[2],cost=cost,meter=meter,score=cost-meter))
save('equalfeed-scores',test)
simulate()
fig,(a,b)=figure('equalfeed','Longer records tighten the test even if each pulse can vary')
for K,c in [(.5,blue),(1.,orange),(2.,green)]:
    rows=[r for r in curves if r['K']==K]
    a.semilogx([r['n'] for r in rows],[r['threshold'] for r in rows],marker='o',c=c,label=f'Capacity {K:g}')
    a.axhline(rows[0]['infinite'],ls=':',c=c,lw=1)
a.set(xlabel='Number of gates',ylabel='Largest compatible report probability',ylim=(.6,1.04))
a.legend(fontsize=8)
for j,case in enumerate(['alternating','same']):
    marks=[1,2]*8 if not j else [1]*16
    b.plot(range(17),[path(marks[:i],.5) for i in range(17)],c=[blue,orange][j],
           label=['Alternating','Same lamp'][j])
b.plot(range(17),np.arange(17)/2,ls='--',c=gray,label='Equal half per gate')
b.set(xlabel='Number of gates',ylabel='Common energy needed per lamp')
b.legend(fontsize=8)
finish(fig,'equalfeed')
