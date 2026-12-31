"""Two runs, one starting reserve. Note 68H."""
from fractions import Fraction as Q
from itertools import groupby,product
from math import isqrt,log,ceil,exp,sqrt
from collections import defaultdict
from common import np,save,figure,finish,blue,green,orange,gray
rng=np.random.default_rng(68008)
eps=1e-9
lo,hi=Q(7999,10000),Q(8001,10000)
b=Q(2062,10000)
def root(x,up):
    v=10**15
    return Q(isqrt(x.numerator*v*v//x.denominator)+int(up),v)
g=(1-root(1-3*(1-hi)/4,True))/2
left=2*b-8*g
assert 2*left<2*(1-root(hi,True))
# Both rational transverse components and the exact angle bisector.
def costs(c,x,up):
    if x=='bisect':return (1-root(c,not up))/2
    v=Q(x,1000)
    y=root((1-c)*(1-v*v),up)-v*root(c,not up)
    assert y>0
    return y*y
def interval(size,x,h,k):
    # size adjustable axes, transverse component x/1000, h bisectors,
    # k changed adjustable settings
    base=(size-k)*Q(x,1000)**2
    return tuple(base+h*costs(c,'bisect',d)+k*costs(c,x,d)
                 for c,d in [(hi,False),(lo,True)])
K=Q(1,5)
t0=interval(8,104,0,0)
t1=interval(8,104,0,1)
u0=interval(3,103,1,0)
u1=interval(3,103,1,1)
r0=interval(4,100,3,0)
r1=interval(8,50,0,1)
assert u0[1]<t0[0] and u1[1]<t1[0] and t1[1]<K
assert r1[1]<r0[0] and r0[1]<K
save('carryover-bounds',[dict(group=s,lower=float(x),upper=float(y)) for s,(x,y)
    in zip(['eight low','eight single','seven cheap','seven expensive',
            'reverse first','reverse second single'],[t0,t1,u0,u1,r0,r1])])
settings=np.array(list(product(range(2),repeat=15)))
def build(reverse,cs):
    seq=([None]*3+[.1]*4+[.05]*8 if reverse else [.104]*8+[None]+[.103]*3+[0.]*3)
    cut=7 if reverse else 8
    states=[];axes=[]
    for j,(v,c) in enumerate(zip(seq,cs)):
        o=np.array([np.eye(2),[[sqrt(c),sqrt(1-c)],[-sqrt(1-c),sqrt(c)]]])
        lamp=int(j>=cut)
        y=o[:,lamp,:]
        if v is None:z=(y[0]+y[1])/np.linalg.norm(y[0]+y[1])
        else:z=sqrt(1-v*v)*y[0]+v*(y[1]-sqrt(c)*y[0])/sqrt(1-c)
        states.append(z);axes.append(o)
    return np.array(states),np.array(axes),cut
def propagate(z,U,cut,settings,initial=.20,refill=False):
    bank=np.zeros((len(settings),2));bank[:,0]=initial
    ok=np.ones(len(settings),dtype=bool)
    for t,pulse in enumerate(z):
        if t==cut and refill:bank[:]=[0,.2]
        q=abs(U[t,settings[:,t]]@pulse)**2
        assert abs(q.sum(1)-1).max()<eps
        bank+=q
        paid=bank>=1-eps
        ok&=(paid.sum(1)==1)&paid[:,int(t>=cut)]
        bank-=paid
    return ok
def check(reverse,cs,tag):
    z,U,cut=build(reverse,cs)
    ok=propagate(z,U,cut,settings)
    R=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
    assert np.array_equal(ok,propagate(z@R.conj(),U@R,cut,settings))
    q=abs(np.einsum('jsa,ja->js',U[np.arange(15),:,(np.arange(15)>=cut).astype(int),:],z))**2
    d=1-q[np.arange(15),settings]
    x=d[:,:cut].sum(1)
    y=d[:,cut:].sum(1)
    assert np.array_equal(ok,(x<=.2+eps)&(y<=x+eps))
    refill=propagate(z,U,cut,settings,refill=True)
    empty=propagate(z,U,cut,settings,0.)
    assert ok.sum()==(72 if reverse else 66) and refill.sum()==72 and not empty.any()
    return dict(case=tag,cut=cut,valid=ok.sum(),virtual=int(((x<=float(b))&(y<=x+eps)).sum()),
             forbidden_refill=refill.sum(),empty=empty.sum(),prob=ok.mean())
rows=[]
for r in [False,True]:
    for c in [.7999,.8,.8001]:rows.append(check(r,np.full(15,c),str(c)))
    rows.append(check(r,np.where(np.arange(15)%2,.8001,.7999),'alternating'))
save('carryover-data',rows)
trials=[]
for r in [False,True]:
    z,U,cut=build(r,np.full(15,.80))
    N=400000
    p=(72 if r else 66)/32768
    ok=propagate(z,U,cut,rng.integers(2,size=(N,15)))
    se=sqrt(p*(1-p)/N)
    assert abs(ok.mean()-p)<5*se
    trials.append(dict(cut=cut,N=N,count=ok.sum(),observed=ok.mean(),target=p,se=se))
save('carryover-trials',trials)
# Only the two oriented words of lengths (8,7) are changed.
lengths=defaultdict(int)
for w in product((0,1),repeat=15):
    lengths[tuple(len(list(v)) for _,v in groupby(w))]+=1
def cap(n):return min(2**n,max(8,n+1))
risk=[]
for sharp in [False,True]:
    counts=defaultdict(int)
    for L,freq in lengths.items():
        possible=1
        for r in L:possible*=cap(r)
        if sharp and L==(8,7):possible=66
        counts[Q(32768,int(possible))]+=freq
    p=Q(19,20)**15
    mean=p*sum(k*v for k,v in counts.items())/32768
    inv=(1-p)*Q(16,15)+p*sum(Q(v,32768)*16/(15+k) for k,v in counts.items())
    B=ceil(log(20000)/(-log(float(inv))))+1
    assert 20000*inv**B<1
    risk.append(dict(sharp=sharp,mean=float(mean),inverse=float(inv),blocks=B,launches=B*15,
                     miss=1000*float(inv)**B))
save('carryover-risk',risk)
fig,(a,z)=figure('carryover','The first run sets the budget for the next')
for ax,labels,x,low,high,title in [
 (a,['No change','One change'],[float(t0[0]),float(t1[0])],float(u0[1]),float(u1[1]),'Eight to A, then seven to B'),
 (z,['Any of eight patterns'],[float(r0[0])],.02,float(r1[1]),'Seven to A, then eight to B')]:
    ax.bar(np.arange(len(labels)),x,width=.55,color=blue,label='Saved at B')
    ax.axhline(low,color=green,ls='--',label='Cheapest B run')
    ax.axhline(high,color=orange,ls=':',label='Costliest selected B run')
    ax.set(xticks=np.arange(len(labels)),xticklabels=labels,title=title,ylim=(0,.27),ylabel='Energy units')
    ax.legend(fontsize=8,loc='upper left',ncol=2)
finish(fig,'carryover')
print(risk)
