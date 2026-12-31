"""67K. Optimize one experimental control and charge the starting reserve."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import minimize_scalar
from collections import defaultdict
rng=np.random.default_rng(67011)


def rates(e=.99,V=.996,ideal=False):
    d=0. if ideal else .00001
    G=lambda t:t if ideal else .001+.998*t+.001*t*t
    def patterns(w):
        x=(1-d)*G(1-e*w)
        y=(1-d)*G(1-e*(1-w))
        z=(1-d)**2*G(1-e)
        return np.array([z,x-z,y-z,1-x-y+z])
    return patterns(.5),patterns((1+V)/2)


def common(K):
    m=int(K*2)
    f=K*2-m
    return .5*(1+(1-f)/(1+m)+f/(2+m))


def ceiling(p):
    return .5+.5*np.hypot(p,1-p)


def optimize(a,b):
    delta=a-b
    if abs(delta)>=.5:
        return float(delta>0)
    return .5*(1+delta/np.sqrt(.5-delta*delta))


def gap(p,a,b):
    return p*a+(1-p)*b-ceiling(p)


def scan(label,K,e,V,ideal=False):
    direct,mix=rates(e,V,ideal)
    a=common(K)*sum(direct[1:3])
    b=sum(mix[2:])
    p=optimize(a,b)
    g=gap(p,a,b)
    val=minimize_scalar(lambda x:-gap(x,a,b),bounds=(0,1),method='bounded',options={'xatol':1e-13})
    other=max(-val.fun,a-1,b-1)
    grid=np.linspace(0,1,8193)
    mesh=max(gap(grid,a,b))
    test=max(0,2*a-1)**2+max(0,2*b-1)**2
    assert abs(other-g)<1e-8 and abs(mesh-g)<1e-8
    assert (test>1+1e-11)==(g>1e-11)
    return dict(case=label,K=K,a=a,b=b,p=p,margin=g,third=gap(1/3,a,b),radius2=test,
                optimize=other,grid=mesh)


def finite(n,p,q,b):
    t=p*q
    correction=-(1+7/9)-(2/9)*(1-1.5*t)**n+(1-t)**n
    return gap(p,2*q/3,b)+correction/n


def check(n,p,q,b):
    prob={(1,1):1.}
    amount=-1.
    for t in range(n):
        nxt=defaultdict(float)
        for (x,y),w in prob.items():
            nxt[x,y]+=w*(1-p*q)
            for i in range(2):
                u=1-(x,y)[i]
                nxt[min(1,x+u-(i==0)),min(1,y+u-(i==1))]+=w*p*q/2
                amount+=u*w*p*q/2
        prob=nxt
    return amount/n+(1-p)*b-ceiling(p)


D,M=rates()
q=sum(D[1:3])
b=sum(M[2:])
p=optimize(2*q/3,b)
rows=[]
for K in [0.,.5,1.,1.5,2.,.75,1.25,4.]:
    for setting in [('primary',.99,.996,False),('ideal',1.,1.,True),('loss',.95,.996,False),
                    ('incoherent',.99,0.,False)]:
        rows.append(scan(setting[0],K,*setting[1:]))
save('switchcurve-data',rows)
finite_rows=[]
for n in [4,192,2048]:
    step=2**-19
    grid=np.arange(2**19+1)*step
    g=finite(n,grid,q,b)
    j=np.argmax(g)
    err=(1.5*(n-1)+np.sqrt(2))*step**2/8
    opt=minimize_scalar(lambda x:-finite(n,x,q,b),bounds=(0,1),method='bounded')
    other=max(-opt.fun,g[0],g[-1])
    prediction=finite(n,p,q,b)
    state=check(n,p,q,b)
    assert abs(prediction-state)<1e-9 and abs(other-g[j])<1e-8
    finite_rows.append(dict(n=n,p=p,score=prediction+ceiling(p),limit=ceiling(p),margin=prediction,
                markov=state,third=finite(n,1/3,q,b),grid_best=grid[j],lower=g[j],upper=g[j]+err+1e-12))
save('switchcurve-finite',finite_rows)


def sample(n,B):
    # Sample the full setting/flag table per block, deferring the fair sole names.
    counts=rng.multinomial(n,[D[0]*p,q*p,D[3]*p,*((1-p)*M)],size=B)
    sole=counts[:,1]
    energy=np.zeros(B,dtype=int)
    names=np.zeros(B,dtype=int)
    fills=np.ones((2,B),dtype=int)
    for j in range(max(sole)):
        idx=np.flatnonzero(sole>j)
        side=rng.integers(2,size=len(idx))
        names[idx]+=side
        need=1-fills[side,idx]
        energy[idx]+=need
        fills[:,idx]=np.minimum(1,fills[:,idx]+need)
        fills[side,idx]-=1
    total=energy+counts[:,5]+counts[:,6]-1
    tally=counts.sum(axis=0)
    all_counts=[tally[0],tally[1]-sum(names),sum(names),*tally[2:]]
    assert sum(all_counts)==n*B
    return total/n,all_counts


def direct(n,B):
    energy=np.zeros(B)
    x=y=np.ones(B,dtype=int)
    for _ in range(n):
        choice=rng.random(B)<p
        number=rng.choice(3,B,p=[.001,.998,.001])
        flags=rng.random((B,2))<.00001
        for k in [0,1]:
            idx=np.flatnonzero((number>k)&(rng.random(B)<.99))
            dest=rng.random(len(idx))>=np.where(choice[idx],.5,.998)
            flags[idx,dest.astype(int)]=True
        pay=choice&(flags[:,0]^flags[:,1])
        use1=pay&flags[:,0]
        use2=pay&flags[:,1]
        u=np.where(use1,1-x,np.where(use2,1-y,0))
        x=np.minimum(1,x+u-use1)
        y=np.minimum(1,y+u-use2)
        energy+=u+(~choice&flags[:,0])
    return (energy-1)/n


runs=[]
for n,N in [(16,50000),(2048,200000)]:
    s,count=sample(n,N)
    exact=finite(n,p,q,b)+ceiling(p)
    runs.append(dict(engine='ordered',n=n,N=N,exact=exact,mean=s.mean(),se=s.std(ddof=1)/np.sqrt(N)))
    if n==16:
        w=direct(n,N)
        runs.append(dict(engine='explicit',n=n,N=N,exact=exact,mean=w.mean(),se=w.std(ddof=1)/np.sqrt(N)))
    else:
        save('switchcurve-counts',[dict(code=i,events=v) for i,v in enumerate(count)])
        save('switchcurve-hist',[dict(net=int(k),blocks=int(v)) for k,v in
                zip(*np.unique(np.rint(n*s),return_counts=True))])
save('switchcurve-trials',runs)
fig,(a,c)=figure('switchcurve','A larger store changes the best frequency of direct readings')
xx=np.linspace(0,1,500)
a.plot(xx,np.sqrt(1-xx**2),c=gray)
a.fill_between(xx,0,np.sqrt(1-xx**2),color='#eaf1f7')
for K,col in [(.5,green),(1.,blue),(1.5,orange)]:
    x=2*common(K)*q-1
    y=2*b-1
    a.scatter([x],[y],c=col,label=f'Capacity {K:g}')
    c.plot(xx,gap(xx,common(K)*q,b),c=col,label=f'Capacity {K:g}')
    best=optimize(common(K)*q,b)
    c.scatter([best],[gap(best,common(K)*q,b)],c=col,zorder=4)
a.set(xlim=(0,.6),ylim=(.79,1.01),xlabel='Twice the direct rate minus one',ylabel='Twice the bright rate minus one')
a.legend(fontsize=8,loc='lower left')
c.set(xlim=(0,.62),ylim=(-.07,.04),xlabel='Chance of reading directly',ylabel='Long-run score above wave bound')
c.axhline(0,ls=':',c=gray)
c.legend(fontsize=8,loc='lower left')
finish(fig,'switchcurve')
