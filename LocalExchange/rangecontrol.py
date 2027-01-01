"""Interval notice on every launch. Full finite state flow LP and continuous rank implementation."""
from common import np,save,blue,green,gray,orange,figure,finish
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from itertools import product
from math import exp
name='rangecontrol'
rng=np.random.default_rng(79024)
D=6
thresholds=[1,2,4,5]
menus=[[[1,2,4,5]],[[1,2],[4,5]],[[1],[2],[4],[5]],[[1,4],[2,5]]]
def flow(groups,n,start):
    # Variables are conditional distributions at every public node, and
    # arbitrary transports to the next balance before learning the split.
    costs=[];I=[];J=[];V=[];rhs=[]
    def new(x):
        k=len(costs);costs.extend(x.ravel())
        return np.arange(k,len(costs)).reshape(x.shape)
    def equation(items,b=0):
        for j,v in items:
            I.append(len(rhs));J.append(j);V.append(v)
        rhs.append(b)
    r=np.arange(D+1)
    matrix=abs(r[:,None]-r[None,:])/D
    def node(m,wt,left):
        equation([(j,1.) for j in m],1.)
        if not left:return
        for group in groups:
            plan=new(matrix*wt*len(group)/len(thresholds))
            for i in r:equation([(j,1.) for j in plan[i]]+[(m[i],-1.)])
            for k in group:
                plus=new(np.zeros(D+1));minus=new(np.zeros(D+1))
                # An amount z can go to only one of the successor balances
                # except exactly at the threshold, where arbitrary splitting is allowed.
                for z in r:
                    terms=[(j,-1.) for j in plan[:,z]]
                    if z>=k:terms.append((plus[z-k],1-k/D))
                    if z<=k:terms.append((minus[z+D-k],k/D))
                    equation(terms)
                node(plus,wt*(1-k/D)/len(thresholds),left-1)
                node(minus,wt*(k/D)/len(thresholds),left-1)
    m=new(np.zeros(D+1))
    equation([(m[start],1.)],1.)
    node(m,1.,n)
    E=coo_matrix((V,(I,J)),shape=(len(rhs),len(costs))).tocsr()
    opt=linprog(costs,A_eq=E,b_eq=rhs,bounds=(0,None))
    assert opt.success and abs(E@opt.x-rhs).max()<1e-7
    return opt.fun,len(costs)
def ranks(groups,n,start):
    # Enumeration is exact in rank area. Every boundary is a multiple of D^-n.
    score=[]
    for path in product(thresholds,repeat=n):
        u=(np.arange(D**n)+.5)/D**n
        r=np.full(u.size,start);price=np.zeros_like(u)
        for j in path:
            group=next(g for g in groups if j in g)
            cuts=np.array([0]+group+[D])
            idx=np.searchsorted(cuts,D*u)
            z=np.clip(r,cuts[idx-1],cuts[idx])
            price+=abs(z-r)/D
            pay=u>j/D
            r=z-j+(~pay)*D
            assert (r>=0).all() and (r<=D).all()
            u=np.where(pay,(u*D-j)/(D-j),u*D/j)
        score.append(price.mean())
    return np.mean(score)
table=[]
for n,start,menu in product([2,3],[0,3],range(4)):
    groups=menus[menu]
    optimum,variables=flow(groups,n,start)
    v=ranks(groups,n,start)
    assert abs(v-optimum)<1.e-7
    table.append(dict(n=n,start=start/D,partition=menu,variables=variables,lp=optimum,policy=v,error=v-optimum))
save(name+'-tree',table)
def move(r,u,t,m):
    if m==0:lo=hi=t
    else:
        lo=np.floor(t*m)/m;hi=lo+1/m
    return np.where(u<lo,np.minimum(r,lo),np.where(u>=hi,np.maximum(r,hi),u))
def stats(q):return q.mean(),q.std(ddof=1)/np.sqrt(q.size)
# Long runs: equivalent offline sampler of the exact joint law. Generate the
# rank backwards using the observed branch, then operate forward on balances.
N=18000;n=256
t=rng.random((n,N))
A=rng.random((n,N))>=t
us=np.empty((n+1,N));us[n]=rng.random(N)
for i in reversed(range(n)):
    us[i]=np.where(A[i],t[i]+(1-t[i])*us[i+1],t[i]*us[i+1])
assert np.array_equal(us[:-1]>t,A)
data=[];hist=[]
for m in [1,2,4,8,16,0]:
    r=np.full(N,.5);total=np.zeros(N);tail=np.zeros(N);ties=0
    for i in range(n):
        z=move(r,us[i],t[i],m)
        charge=abs(z-r)
        total+=charge
        if i>=128:tail+=charge
        ties+=np.count_nonzero(z==t[i])
        r=z-t[i]+(~A[i])
        assert r.min()>=-1e-11 and r.max()<=1+1e-11
        if i+1 in [1,2,4,8,16,32,64,128,256]:
            c,se=stats(total/(i+1))
            hist.append(dict(bins=m,steps=i+1,cost=c,se=se))
    est,se=stats(total/n);late,ls=stats(tail/128)
    data.append(dict(bins=m,n=n,trains=N,flow=est,se=se,late=late,late_se=ls,tie_fraction=ties/(N*n)))
    if m in [1,0]:assert abs(late-(1/6 if m else .1145516061323))<.003
save(name+'-data',data);save(name+'-history',hist)
# Genuine forward control. Threshold t is used for its interval only in move().
# The hidden and one-bit controllers are paired on identical inputs and initial ranks.
P=160000
u=rng.random(P)
old=u.copy()
r=np.full((2,P),.5)
charge=np.zeros_like(r)
trials=[];prev=None
for i in range(32):
    t=rng.random(P);z=np.array([move(r[j],u,t,j+1) for j in range(2)])
    A=u>t
    assert np.all((z>=t)==A)
    charge+=abs(z-r)
    r=z-t+(~A)
    if prev is not None:
        trials.append(dict(gate=i+1,n=P,yes=A.mean(),repeat=(A==prev).mean(),stale_repeat=((old>t)==past).mean(),
                           hidden=charge[0].mean()/(i+1),two=charge[1].mean()/(i+1)))
    prev=A;past=(old>t)
    u=np.where(A,(u-t)/(1-t),u/t)
assert abs(np.mean([d['repeat'] for d in trials])-.5)<.005
assert abs(np.mean([d['stale_repeat'] for d in trials])-2/3)<.005
save(name+'-trials',trials)
diff,se=stats((charge[0]-charge[1])/32)
risk=exp(-P*.008**2/2)
assert risk<.01
save(name+'-test',[dict(n=P,hidden=charge[0].mean()/32,two=charge[1].mean()/32,saving=diff,se=se,
                      target=.02,threshold=.01,risk=risk)])
fig,(p,b)=figure(name,'One rule for a whole train of settings',(11.5,4.45))
u=np.linspace(.00001,.99999,2000)
for x,col in zip([.13,.38,.84],[orange,blue,green]):
    z=move(x,u,.37,4)
    p.plot(u,z,color=col,lw=2.4,label=f'Start at {x:.2f}')
p.axvspan(.25,.5,alpha=.11,color=gray)
p.set(title='The next threshold lies between .25 and .50',xlabel='Conditional rank',ylabel='Balance after crossing',ylim=(0,1))
p.legend(loc='upper left',fontsize=8)
y=np.array([d['late'] for d in data])
err=np.array([d['late_se'] for d in data])
x=np.arange(len(data))
b.plot(x,y,marker='o',lw=2,color=blue,label='Simulated late gates')
b.errorbar(x,y,yerr=2*err,fmt='none',color=gray,capsize=4)
b.axhline(.1145516061323,color=orange,ls='--',label='Exact-setting limit')
b.set(xticks=x,xticklabels=['1','2','4','8','16','Exact'],ylim=(.105,.176),title='Early notice over many launches',
      xlabel='Number of announced intervals',ylabel='Mean crossing per launch')
b.legend(fontsize=8)
finish(fig,name)
