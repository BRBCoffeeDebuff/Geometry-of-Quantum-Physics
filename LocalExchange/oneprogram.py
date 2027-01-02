"""Simultaneous feasibility of a run, fixed assembly of optical preparations."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import sqrt,ceil,log,comb,isqrt
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product,groupby
rng=np.random.default_rng(68007)
eps=1e-9
def choice(law,n,p):
    w=np.array([float(v) for v in law])
    pr=p**n*np.array(list(law.values()))/2**(n-1)
    mean=pr@w
    tilt=np.unique(np.r_[2.**(-np.arange(1,25)),np.arange(1,64)/64.])
    if mean<=1:return (mean, None)
    e=(1-p**n)/(1-tilt)+(1/(1+tilt[:,None]*(w[None,:]-1)))@pr
    i=int(e.argmin())
    B=ceil(log(20000)/-log(e[i]))+1
    return (mean,(n*B,n,B,tilt[i],e[i]))

b=Q(2062,10000)
assert (Q(1,5)+30*Q(2,10000))/Q(9999,10000)<b
R=10**12
def lower_f(x):
    t=1-4*Q(1999,10000)*x*(1-x)
    upper=isqrt((R*R*t.numerator)//t.denominator)+1
    return (1-Q(upper,R))/2
def price(t):return (1-sqrt(1-4*.1999*t*(1-t)))/2
dual=[]
for name,probes in [('two edges',[Q(1,2)]+[Q(1,4)]*4),
                    ('one edge',[Q(1,3)]*2+[Q(1,6)]*4)]:
    lower=sum(map(lower_f,probes))
    assert lower>b
    dual.append(dict(case=name,min_pay=float(lower),slack=float(lower-b),
                     numeric=sum(price(float(x)) for x in probes)))
save('oneprogram-dual',dual)
def cap(r):return min(2**r,max(8,r+1))
def basis(c):
    return np.array([np.eye(2),[[sqrt(c),sqrt(1-c)],[-sqrt(1-c),sqrt(c)]]])
def check(r,c):
    B=basis(c)[:,0,:]
    P=B[:,:,None]*B[:,None,:]
    if r<=7:
        z=np.tile(B[0],(r,1))
        z[:3]=np.linalg.eigh(P.sum(0))[1][:,-1]
    else:
        z=np.tile(np.linalg.eigh((r-1)*P[0]+P[1])[1][:,-1],(r,1))
    s=((np.arange(2**r)[:,None]>>np.arange(r))&1)
    q=abs(z@B.T)**2
    loss=(1-q[np.arange(r),s]).sum(1)
    ok=loss<=.20+eps
    assert ok.sum()==cap(r) and (loss<=float(b)+eps).sum()==cap(r)
    return dict(r=r,c=c,old=min(2**r,2*r) if r>=4 else 2**r,maximum=cap(r),
                at_original=ok.sum(),at_relaxed=(loss<=float(b)+eps).sum(),
                largest=loss[ok].max(),next_loss=loss[~ok].min() if not ok.all() else '')
save('oneprogram-data',[check(r,c) for r in range(1,16) for c in [.7999,.8,.8001]])

# Validate the two-edge obstruction using all mixtures of the four witness words
# on a denominator grid. Only an explicit lower bound is needed.
W=np.array([[1,1,0,0,0],[1,0,1,0,0],[0,0,0,1,0],[0,0,0,0,1]])
families=[]
for size in (2,4,8,16,32):
    weights=np.array([(i,j,k,size-i-j-k) for i in range(size+1)
        for j in range(size+1-i) for k in range(size+1-i-j)])/size
    T=weights@W
    vals=((1-np.sqrt(1-4*.1999*T*(1-T)))/2).sum(1)
    families.append(dict(denominator=size,best=vals.max(),points=len(vals)))
save('oneprogram-grid',families)
# Paid target directions fixed at c=.80. Each pair is feasible with its own
# preparation (bisect differing coordinates, align on equal ones).
assert max(abs(x-y).sum() for x,y in product(W,repeat=2))==3
assert 3*(1-sqrt(.8))/2<.20

def payoff(r,old=False):
    return Q(2**r,cap(r) if not old else (2*r if r>=4 else 2**r))
def by_lengths(n,old):
    a=[{Q(1):1}]
    for k in range(1,n+1):
        out=defaultdict(int)
        for r in range(1,k+1):
            for w,num in a[k-r].items():out[w*payoff(r,old)]+=num
        a.append(out)
    return a[-1]
def word(w,old=False):
    val=Q(1)
    for _,z in groupby(w):val*=payoff(len(list(z)),old)
    return val
risk=[]
for old in [True,False]:
    law=by_lengths(15,old)
    total=defaultdict(int)
    for w in product([0,1],repeat=15):total[word(w,old)]+=1
    assert total=={w:2*num for w,num in law.items()}
    mean,opt=choice(law,15,.95)
    p=Q(19,20)**15
    inv=(1-p)*Q(16,15)+p*sum(Q(num,32768)*16/(15+w) for w,num in total.items())
    B=ceil(log(20000)/-log(float(inv)))+1
    assert 20000*inv**B<1
    risk.append(dict(method='pairwise' if old else 'common',mean=mean,inverse=float(inv),
            blocks=B,launches=15*B,miss=1000*float(inv)**B,
            best_tilt=opt[3],grid_launches=opt[0]))
save('oneprogram-risk',risk)
print(risk)
# Actual field propagation. Correlated pairs of opposite runs require correct
# starting balance in the second lamp, which can fail even at the individual caps.
N=200000
B=basis(.80)
trials=[]
for label in ['photon','feedback','pair of runs']:
    valid=np.ones(N,dtype=bool)
    bank=.20*np.eye(2)[rng.integers(2,size=N)]
    if label=='pair of runs':bank[:]=[.20,0]
    outputs=[]
    for i in range(15):
        if label=='photon':
            valid&=rng.random(N)<.95
            paid=rng.integers(2,size=N)
        else:
            s=rng.integers(2,size=N)
            if label=='feedback':
                pulse=B[rng.integers(2,size=N),bank.argmax(1)]
            else:
                z=B[0,int(i>=8)]
                if i in [8,9,10]:
                    z=B[0,1]+B[1,1]
                    z/=np.linalg.norm(z)
                pulse=np.broadcast_to(z,(N,2))
            bank+=abs(np.einsum('ijk,ik->ij',B[s],pulse))**2
            hot=bank>=1-eps
            bank-=hot
            valid&=hot.sum(1)==1
            paid=hot.argmax(1)
        outputs.append(paid)
    key=np.stack(outputs,axis=1)@(2**np.arange(15))
    if label=='photon':
        vals=np.array([float(word(w)) for w in product(range(2),repeat=15)])
    # Reversing a word preserves the list of lengths in reverse order.
    stat=vals[key]*valid
    ref={'photon':.95**15,'feedback':1.,'pair of runs':8*8/32768}[label]
    assert abs(valid.mean()-ref)<=5*sqrt(ref*(1-ref)/N)+eps
    trials.append(dict(case=label,N=N,complete=valid.mean(),predicted=ref,score=stat.mean(),
        se=stat.std(ddof=1)/sqrt(N),target=vals.mean()*ref if label!='pair of runs' else 8/9))
save('oneprogram-trials',trials)
fig,(a,z)=figure('oneprogram','Can the same optical program serve every setting string?')
x=np.arange(1,16)
a.plot(x,[min(2**int(i),2*i) if i>=4 else 2**int(i) for i in x],color=gray,label='Pairwise upper bound')
a.plot(x,[cap(int(i)) for i in x],color=blue,marker='o',label='Common program')
a.set(title='A run of payments to one lamp',xlabel='Length of run',ylabel='Number of setting strings')
a.legend(fontsize=9)
points=[3*(1-sqrt(.8))/2]+[v['min_pay'] for v in dual]
z.scatter(range(3),points,color=[blue,orange,orange],s=54,zorder=4)
for i,y in enumerate(points):
    z.annotate(f'{y:.5f}',(i,y),xytext=(0,8),textcoords='offset points',ha='center',fontsize=9)
z.axhline(.2062,color=gray,ls='--',label='Relaxed allowance')
z.set(xticks=[0,1,2],xticklabels=['Farthest pair','Four strings','Five strings'],
      title='Necessary energy in reserve',ylabel='Lower bound',ylim=(.15,.223),xlim=(-.42,2.42))
z.legend(loc='center',fontsize=9)
finish(fig,'oneprogram')
