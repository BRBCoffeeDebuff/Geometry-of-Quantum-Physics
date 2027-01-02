"""67D. Can local readers afford the complete sequence of recorded marks?"""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
from collections import defaultdict
from scipy.optimize import linprog
from functools import lru_cache
rng=np.random.default_rng(67004)
pairs=[(0,1),(0,2),(1,2)]


@lru_cache(None)
def steps(m):
    # Half units. Negative next states mean external support was essential.
    rows=[]
    for a,b in pairs:
        for hit in [-1,a,b]:
            w=np.zeros(3,dtype=int)
            w[[a,b]]=1
            if hit>=0:
                w[hit]-=2
            rows.append((hit>=0,w))
    source=np.array(list(product(range(m+1),repeat=3)))
    moves=[]
    for event,w in rows:
        v=source+w
        low=-np.minimum(v,0).sum(axis=1)
        dest=np.ravel_multi_index(np.clip(v,0,m).T,(m+1,)*3)
        moves.append((event,low,dest))
    return source,moves


def propagate(m,eta,end):
    src,trans=steps(m)
    dim=len(src)
    P=np.zeros((dim,dim))
    Q=np.zeros_like(P)
    charge=np.zeros(dim)
    for active,low,u in trans:
        prob=(eta/2 if active else 1-eta)/3
        P[np.arange(dim),u]+=prob
        Q[np.arange(dim),u]+=prob*(low==0)
        charge+=prob*low/2
    assert np.max(abs(P.sum(axis=1)-1))<1e-12
    alive=np.eye(1,dim,dim-1)[0]
    law=alive.copy()
    total=0.
    out={}
    for g in range(1,end+1):
        total+=law@charge
        law=law@P
        alive=alive@Q
        out[g]=(max(0.,1-sum(alive)),total/g,law@charge)
    return out


def rate(m,eta):
    p=eta/2
    if not p:
        return 0.
    return p/sum(((1-p)/p)**i for i in range(m+1))


def exhaustive(m,eta,n=4):
    # Enumerate the individual named instructions and the settings.
    P,Q=defaultdict(float),defaultdict(float)
    choices=[(-1,1-1.5*eta)]+[(i,eta/2) for i in range(3)]
    for trial in product(range(12),repeat=n):
        path=1.
        pre,post=[],[]
        fill=[m]*3
        for row in trial:
            k,j=divmod(row,4)
            tag,w=choices[j]
            path*=w/3
            marked=tag if tag in pairs[k] else -1
            pre.append((k,marked))
            paid=marked>=0 and fill[marked]>=1
            for i in pairs[k]:
                fill[i]=min(m,fill[i]+1-2*int(paid and marked==i))
            post.append((k,marked if paid else -1))
        P[tuple(pre)]+=path
        Q[tuple(post)]+=path
    return .5*sum(abs(P[key]-Q[key]) for key in set(P)|set(Q))


def interval(settings,hits):
    # Test all possible end times against the smallest earlier cumulative deficit.
    income=(np.array([[1,1,0],[1,0,1],[0,1,1]])[settings])
    diff=2*hits.astype(int)-income
    prefix=np.concatenate([np.zeros_like(diff[:,:1]),np.cumsum(diff,axis=1)],axis=1)
    return (prefix-np.minimum.accumulate(prefix,axis=1)).max(axis=(1,2)),diff


def funding_lp(terms,m):
    # End fills and arbitrary extra income. Only inequalities, so disposal is free.
    n=len(terms)
    b=-terms.copy()
    b[0]+=m
    mat=np.c_[np.eye(n)-np.eye(n,k=-1),-np.eye(n)]
    ans=linprog(np.r_[np.zeros(n),np.ones(n)],A_ub=mat,b_ub=b,
                bounds=[(0,m)]*n+[(0,None)]*n,method='highs')
    assert ans.success
    return ans.fun/2


def strings(arr):
    return ''.join(str(int(x)) for x in arr)


def blocks():
    size,n=1000,64
    settings=rng.integers(0,3,(size,n))
    tag=rng.integers(0,4,(size,n))
    active=np.array([[1,1,0],[1,0,1],[0,1,1]],dtype=int)[settings]
    wanted=(tag[:,:,None]==np.arange(3))&(active>0)
    paid=np.zeros_like(wanted)
    full=np.full((size,3),2)
    cover=full.copy()
    support=np.zeros(size)
    for t in range(n):
        paid[:,t]=wanted[:,t]&(full+active[:,t]>=2)
        full=np.minimum(2,full+active[:,t]-2*paid[:,t])
        cover+=active[:,t]-2*wanted[:,t]
        support+=-np.minimum(cover,0).sum(axis=1)/2
        cover=np.clip(cover,0,2)
    gap,diff=interval(settings,wanted)
    gap2,_=interval(settings,paid)
    assert max(gap2)<=2 and np.array_equal(gap>2,np.any(wanted!=paid,axis=(1,2)))
    # Independent one-photon sampling, with routing and inefficiency separate.
    route=rng.integers(0,2,(size,n))
    dest=np.array(pairs)[settings,route]
    direct=(dest[:,:,None]==np.arange(3))&(rng.random((size,n,1))<.5)
    g3,_=interval(settings,direct)
    rows=[]
    for j in range(size):
        rows.append(dict(block=j,setting=strings(settings[j]),raw=strings(wanted[j]@[4,2,1]),
                         paid=strings(paid[j]@[4,2,1]),photon=strings(direct[j]@[4,2,1]),
                         raw_gap=gap[j]/2,paid_gap=gap2[j]/2,photon_gap=g3[j]/2,
                         extra=support[j]))
    checks=[]
    for j in range(18):
        for channels,key in [(direct,'photon'),(paid,'paid'),(wanted,'raw')]:
            net=2*channels[j]-active[j]
            # Direct contiguous sums to check the running-minimum method.
            brute=max(np.cumsum(net[t:],axis=0).max() for t in range(n))
            assert rows[j][key+'_gap']==max(0,brute)/2
        cost=sum(funding_lp(diff[j,:,i],2) for i in range(3))
        assert abs(cost-support[j])<1e-9
        checks.append(dict(block=j,greedy=support[j],lp=cost))
    return rows,checks


# Independent single-trial marginal feasibility for all repeated active inputs.
assign=np.array(list(product([0,1],repeat=3)))
mat=[np.ones(8),*assign.T]
mat.extend([assign[:,i]*assign[:,j] for i,j in pairs])
for eta in [.5,2/3,.67,1.]:
    sol=linprog(np.zeros(8),A_eq=mat,b_eq=[1.,eta/2,eta/2,eta/2,0,0,0],
                bounds=(0,None),method='highs')
    assert sol.success==(eta<=2/3)

table,small=[],[]
fig,(a,b)=figure('paidpairs','A fair count table can hide an unpaid sequence')
for eta in [0.,.25,.5,2/3,.6]:
    for m in [0,1,2,4,3]:
        run=propagate(m,eta,512)
        limit=rate(m,eta)
        assert abs(run[512][2]-limit)<1e-9
        if m in [1,2] or eta==.5:
            tv=exhaustive(m,eta)
            assert abs(tv-run[4][0])<1e-9
            small.append(dict(eta=eta,K=m/2,TV4=tv,forbidden4=run[4][0]))
        for n in [1,2,3,4,8,16,32,64,128,256,512]:
            gap,aid,latest=run[n]
            table.append(dict(eta=eta,K=m/2,n=n,TV=gap,mean_extra=aid,next_extra=latest,limit=limit))
        if eta==.5 and m in [1,2,4]:
            a.plot(np.arange(1,129),[run[i][0] for i in range(1,129)],
                   c={1:orange,2:blue,4:green}[m],label=f'Capacity {m/2:g}')
for m,c in [(1,orange),(2,blue),(4,green)]:
    rates=np.linspace(0,2/3,200)
    b.plot(rates,[rate(m,w) for w in rates],c=c,label=f'Capacity {m/2:g}')
a.set(xlabel='Launches at 50% efficiency',ylabel='Chance of an impossible block',ylim=(-.03,1.03))
a.legend(fontsize=8)
b.set(xlabel='Detection efficiency',ylabel='Minimum extra energy per launch')
b.legend(fontsize=8)
finish(fig,'paidpairs')
records,checks=blocks()
save('paidpairs-data',table)
save('paidpairs-small',small)
save('paidpairs-cost',checks)
save('paidpairs-records',records)
save('paidpairs-trials',[dict(model=k,blocks=len(records),failures=sum(r[k+'_gap']>1 for r in records),
                              marks=sum(sum(ch!='0' for ch in r[k]) for r in records),
                              extra_per_gate=sum(r['extra'] for r in records)/64000 if k=='raw' else '')
                         for k in ['photon','raw','paid']])
