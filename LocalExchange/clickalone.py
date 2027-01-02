"""Outcome-only back action. Actual cut programs, then a separate virtual policy."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
name='clickalone'
def population(mode,m,n):
    if mode=='leak':
        return np.c_[np.repeat(np.arange(8),3),np.zeros(24,dtype=int),np.tile(np.arange(3),8)],np.repeat([1,1,1,1,2,1,1,1],3)
    S=np.array(list(product(range(m),repeat=n)))
    if mode=='missing':S=S[1:]
    if mode=='weighted':
        w=np.prod(np.array([1,2,3])[S],axis=1)
    else:w=np.ones(len(S),dtype=int)
    return S,w
def step(mode,S,t,history,prior,m):
    if mode=='leak' and t<2:
        rank=np.array([0,0,0,1,1,2,2,2])
        if t==0:return rank[S[:,0]]
        P=np.array([[0,3,5,1,4,2,6,7],[0,1,5,6,3,2,4,7]])
        return rank[P[prior-1,S[:,0]]]
    if mode=='weighted':
        # Two equal-law unseen coordinates may be swapped using the first label.
        if t in (1,2):return np.where((history//(2**(t-1)))>0,S[:,3-t],S[:,t])
        return S[:,t]
    return (S[:,t]+history)%m
def record(mode,S,n,m,settings=None):
    history=np.zeros(len(S),dtype=int);word=history.copy();cut=None
    for t in range(n):
        y=step(mode,S,t,history,cut,m)
        cut=settings[t] if settings is not None else np.minimum(y+1,m-1)
        word=m*word+y
        history=2*history+(y<cut)
    return history if settings is not None else word
def invert(table,m,n):
    # Each column uses one program and a specified observed label at each time.
    response=[(i,1) for i in range(1,m)]+[(m-1,0)]
    f=[]
    for query in product(response,repeat=n):
        cuts=tuple(a for a,b in query)
        obs=sum(b*2**(n-1-t) for t,(a,b) in enumerate(query))
        f.append(table[cuts][obs])
    A=np.eye(m,dtype=int);A[np.arange(1,m-1),np.arange(m-2)]=-1
    power=A
    for _ in range(n-1):power=np.kron(power,A)
    return power@np.array(f)
def experiment(mode,m,n,rng):
    S,w=population(mode,m,n)
    observed={};raw=[];sampled={};trials=1400000;errors=0
    census=np.zeros(m**n,dtype=int)
    np.add.at(census,record(mode,S,n,m),w)
    for cuts in product(range(1,m),repeat=n):
        v=np.zeros(2**n,dtype=int)
        y=record(mode,S,n,m,cuts)
        np.add.at(v,y,w)
        observed[cuts]=v
        if mode=='full' and (m,n)==(3,3):
            # Independent launches at each program, sampled by their start indices.
            hits=np.bincount(rng.integers(len(S),size=trials),minlength=len(S))
            sv=np.zeros(2**n,dtype=int);np.add.at(sv,y,hits)
            sampled[cuts]=sv
            for a in range(len(v)):raw.append(dict(cuts=''.join(map(str,cuts)),labels=f'{a:03b}',N=trials,hits=sv[a],units=v[a]))
        for a,count in enumerate(v):
            prob=1.
            for j,c in enumerate(cuts):
                p=c*(c+1)/12 if mode=='weighted' else c/m
                prob*=p if (a>>(n-1-j))&1 else 1-p
            errors=max(errors,abs(count/w.sum()-prob))
    est=invert(observed,m,n)
    if mode!='leak':assert np.array_equal(census,est)
    else:assert not np.array_equal(census,est)
    if mode!='missing':assert errors<1.e-10
    if sampled:
        b=.0003+np.sqrt(np.log(2*64/.01)/(2*trials))
        sample=invert(sampled,m,n)/trials
        save(name+'-data',raw)
        save(name+'-cells',[dict(rank_word=w,estimate=x,lower=x-(2**w.count('2'))*b) for w,x in
                         zip((''.join(map(str,t)) for t in product(range(1,m+1),repeat=n)),sample)])
    return dict(model=mode,m=m,n=n,starts=len(S),inferred=int(sum(est>0)),actual=int(sum(census>0)),
                total_variation=np.sum(abs(est-census))/(2*w.sum()),max_label_error=errors),est/w.sum(),census/w.sum()
def run():
    rng=np.random.default_rng(8704)
    rows=[];cells=[]
    fig,(a,b)=figure(name,'Can a click feed the next choice?',(11,4.3))
    for mode,m,n in [('full',3,3),('missing',3,3),('leak',3,3),('weighted',3,4),('full',4,4),('full',2,6)]:
        row,est,actual=experiment(mode,m,n,rng);rows.append(row)
        if n==3:
            cells.extend(dict(model=mode,cell=j+1,inferred=x,actual=y) for j,(x,y) in enumerate(zip(est,actual)))
        if n==3 and mode!='missing':
            ax=a if mode=='full' else b
            x=np.arange(1,28)
            ax.bar(x,100*actual,color=blue,label='Direct state tally')
            ax.scatter(x,100*est,s=20,color=orange,label='From binary records',zorder=3)
            ax.set(xlabel='Three-bin word index',ylabel='Probability (%)',ylim=(0,10.65),xlim=(0,28),
                   title='Only the click returns' if mode=='full' else 'The first setting also returns')
            ax.legend(ncol=2,fontsize=9,loc='upper center')
    save(name+'-trials',rows);save(name+'-truth',cells);finish(fig,name)
if __name__=='__main__':run()
