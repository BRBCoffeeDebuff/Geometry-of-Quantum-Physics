"""67E. Least total departure from an equal split on a three-lamp history."""
from common import np,save,figure,finish,blue,orange,green,gray,ROOT
from itertools import product
from functools import lru_cache
from scipy.optimize import linprog
from scipy import sparse
import csv

pair=np.array([[0,1],[0,2],[1,2]])
events=[(i,j,b) for i,j in pair for b in [-1,i,j]]
rng=np.random.default_rng(67005)


def load_records():
    with (ROOT/'paidpairs-records.csv').open() as f:
        rows=list(csv.DictReader(f))
    codes=[]
    for r in rows:
        record=[]
        for p,b in zip(r['setting'],r['photon']):
            k=int(p)
            hit={0:-1,4:0,2:1,1:2}[int(b)]
            assert hit==-1 or hit in pair[k]
            record.append(3*k+(0 if hit<0 else 1+int(hit==pair[k,1])))
        codes.append(record)
    return np.array(codes)


def draw(eta,B,n):
    return 3*rng.integers(3,size=(B,n))+(rng.random((B,n))<eta)*rng.integers(1,3,size=(B,n))


@lru_cache(None)
def tables(m):
    states=np.array(list(product(range(m+1),repeat=3)))
    dp=np.zeros((9,len(states),3),dtype=int)
    now=np.zeros((9,len(states)),dtype=int)
    outside=now.copy()
    need=now.copy()
    for e,(i,j,b) in enumerate(events):
        for k in [0,1,-1]:
            next_fill=states.copy()
            next_fill[:,i]+=1+k-2*(i==b)
            next_fill[:,j]+=1-k-2*(j==b)
            short=next_fill.min(axis=1)<0
            index=np.ravel_multi_index(np.clip(next_fill,0,m).T,(m+1,)*3)
            dp[e,:,k]=np.where(short,len(states),index)
            if k==0:
                outside[e]=index
                need[e]=short
        now[e]=np.where(need[e],dp[e,:,1 if i==b else -1],dp[e,:,0])
    return dp,now,outside,need


def compute(paths,m):
    dp,now,outside,need=tables(m)
    size,n=paths.shape
    base=dp.shape[1]
    cost=np.zeros((size,base+1),dtype=int)
    cost[:,-1]=2*n+1
    greedy=np.full(size,base-1,dtype=int)
    external=greedy.copy()
    g=np.zeros(size)
    h=g.copy()
    ix=np.arange(size)[:,None]
    for t in range(n):
        e=paths[:,t]
        g+=need[e,greedy]
        h+=need[e,external]
        greedy=now[e,greedy]
        external=outside[e,external]
        # For all starting fills solve suffixes backwards. The last column is infeasible.
        a=paths[:,-t-1]
        f=cost[ix,dp[a,:,0]]
        v=np.minimum(cost[ix,dp[a,:,1]],cost[ix,dp[a,:,2]])
        cost[:,:base]=np.minimum(f,1+v)
    out=np.column_stack((h,cost[:,base-1],g))/2
    assert (np.diff(out,axis=1)>=0).all()
    return out


def continuous(path,K,scale=1.):
    # End-of-step balance inequalities. All inputs, costs and fills continuous.
    n=len(path)
    delta=np.zeros((n,3))
    supply=np.zeros((n,3))
    for t,e in enumerate(path):
        i,j,b=events[e]
        delta[t,i]=1
        delta[t,j]=-1
        supply[t,[i,j]]=.5
        if b>=0:
            supply[t,b]-=1.
    supply[0]+=K
    delta=sparse.csr_matrix((delta.ravel(),(np.arange(3*n),np.arange(3*n)//3)),shape=(3*n,n))
    evolution=sparse.eye(3*n)-sparse.eye(3*n,k=-3)
    mat=sparse.hstack([evolution,-delta,delta])
    ans=linprog(np.r_[np.zeros(3*n),np.ones(2*n)],A_ub=mat,b_ub=supply.ravel()*scale,
                bounds=[(0,K*scale)]*(3*n)+[(0,.5*scale)]*(2*n),method='highs')
    assert ans.success
    return ans.fun


def direct(path,m):
    best=10**5
    for choices in product([-1,0,1],repeat=len(path)):
        x=[m]*3
        for e,k in zip(path,choices):
            i,j,b=events[e]
            x[i]=min(m,x[i]+1+k-2*(i==b))
            x[j]=min(m,x[j]+1-k-2*(j==b))
            if min(x)<0:
                break
        else:
            best=min(best,sum(abs(k) for k in choices))
    return best/2


def label(path):
    return ' '.join('ABC'[i]+'ABC'[j]+'/'+('-' if b<0 else 'ABC'[b]) for i,j,b in
                    (events[e] for e in path))


def summarize(paths,eta,m,tag):
    results=compute(paths,m)/paths.shape[1]
    x,y,z=results.T
    return dict(case=tag,eta=eta,K=m/2,n=paths.shape[1],N=len(y),outside=x.mean(),
                minimum=y.mean(),now=z.mean(),sd=y.std(ddof=1),se=y.std(ddof=1)/np.sqrt(len(y)),
                positive=np.mean(y>0),external_gap=np.mean(y>x),greedy_gap=np.mean(z>y)),y


examples=[]
for n in [3,4,5]:
    paths=np.array(list(product(range(9),repeat=n)))
    costs=compute(paths,1)
    if n==3:
        assert max(abs(direct(p,1)-c[1]) for p,c in zip(paths,costs))<1e-9
    for name,condition in [('greedy',costs[:,1]<costs[:,2]),('external',costs[:,0]<costs[:,1])]:
        for w in np.flatnonzero(condition)[:1]:
            ans=continuous(paths[w],.5)
            assert abs(ans-costs[w,1])<1e-8
            examples.append(dict(which=name,n=n,path=label(paths[w]),outside=costs[w,0],
                            minimum=ans,now=costs[w,2],number=sum(condition)))
old=load_records()
checks=[]
for i,(z,details) in enumerate(zip(old[:18],compute(old[:18],2))):
    opt=continuous(z,1)
    other=continuous(z,1,3.5)
    assert max(abs(opt-details[1]),abs(other/3.5-opt))<1e-8
    checks.append(dict(block=i,external=details[0],minimum=details[1],immediate=details[2],
                       fractional=opt,rescaled=other))
trials=[]
for src,paths in [('saved',old),('primary',draw(.5,20000,64))]:
    row,v=summarize(paths,.5,2,src)
    trials.append(row)
grid=[]
for eta in [0.,.25,.5,1.,.6]:
    paths=draw(eta,1000,64)
    for m in [0,1,2,4,3]:
        row,_=summarize(paths,eta,m,'scan')
        grid.append(row)
save('tiltbudget-data',grid)
save('tiltbudget-cost',checks)
save('tiltbudget-examples',examples)
save('tiltbudget-trials',trials)
save('tiltbudget-hist',[dict(half_units=j,blocks=count)
                       for j,count in enumerate(np.bincount(np.rint(v*128).astype(int)))])
fig,(a,b)=figure('tiltbudget','An extra half at one lamp can leave another short later')
u,counts=np.unique(v*64,return_counts=True)
a.bar(u,counts/len(v),width=.41,color=blue)
a.set(xlabel='Least energy diverted in 64 launches',ylabel='Fraction of blocks')
for key,lab,c,ls in [('now','Only when short',orange,'-'),('minimum','Best in hindsight',blue,'--'),
                    ('outside','External supply',green,':')]:
    rows=sorted([r for r in grid if r['K']==.5],key=lambda r:r['eta'])
    b.plot([r['eta'] for r in rows],[r[key] for r in rows],c=c,ls=ls,marker='o',ms=4,label=lab)
b.set(xlabel='Efficiency with a half-unit store',ylabel='Energy per launch')
b.legend(fontsize=8)
finish(fig,'tiltbudget')
