"""Pack counterfactual settings for repeated four-payment runs."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
from collections import defaultdict
from fractions import Fraction as Q
from math import sqrt,ceil,exp,log,comb
rng=np.random.default_rng(68005)
def exact(maxlen):
    # A fresh run has count 0. Reset at the fourth equal letter.
    cur={(0,0):1}
    out=[]
    for n in range(maxlen+1):
        totals=[0]*(n//4+1)
        nxt=defaultdict(int)
        for (j,last),w in cur.items():
            totals[j]+=w
            if last==0:
                nxt[j,1]+=2*w
            else:
                nxt[j,1]+=w
                nxt[(j+1,0) if last==3 else (j,last+1)]+=w
        assert sum(totals)==2**n
        out.append(totals)
        cur=nxt
    return out
def evaluate(n,p,counts,den):
    w=np.asarray([a/den for a in counts])
    x=2.**np.arange(len(w))
    prob=p**n
    mean=prob*(w@x)
    cost=None
    if mean>1:
        t=2.**(-np.arange(1,25))
        z=(1-prob)/(1-t)+(1/(1+t[:,None]*(x[None,:]-1)))@(prob*w)
        i=int(z.argmin())
        assert z[i]<1
        blocks=ceil(log(20000)/-log(z[i]))+1
        cost=(blocks*n,blocks,float(t[i]),float(z[i]))
    return mean,cost


def runs(word):
    j=0
    for k,x in enumerate(word):
        j=j+1 if k and word[k-1]==x else 1
        if j==4:
            yield k-3
            j=0

def fixed(n):
    k=n//4
    return [comb(k,i)*7**(k-i) for i in range(k+1)],8**k
# Second count: choose the first maximal run. Its contribution is floor(r/4).
def compositions(N):
    t=[[1]]
    for n in range(1,N+1):
        row=[0]*(n//4+1)
        for r in range(1,n+1):
            for j,val in enumerate(t[n-r]):row[j+r//4]+=val
        t.append(row)
    return t
a=exact(128)
b=compositions(128)
for j in range(1,129):assert a[j]==[2*x for x in b[j]]
for j in range(4,15):
    direct=[0]*(j//4+1)
    for word in product(range(2),repeat=j):direct[len(list(runs(word)))]+=1
    assert a[j]==direct
save('runpacking-count',[dict(n=n,runs=j,strings=v) for n,row in enumerate(a) for j,v in enumerate(row)])
data=[]
choices=[]
for p in (.95,.90,.97,.99):
    for method in ('greedy','fixed'):
        options=[]
        for n in range(4,129):
            counts,den=(a[n],2**n) if method=='greedy' else fixed(n)
            mu,cost=evaluate(n,p,counts,den)
            z,blocks,t,inv=cost or ('','','','')
            row=dict(method=method,p=p,n=n,mean=mu,gates=z,blocks=blocks,
                     tilt=t,inverse=inv,miss=1000*exp(blocks*log(inv)) if cost else '')
            data.append(row)
            if cost:options.append(row)
        if options:choices.append(min(options,key=lambda e:e['gates']))
save('runpacking-data',data)
save('runpacking-design',choices)
pick=choices[0]
n=pick['n']
assert n==45 and pick['tilt']==1/512
# Exact independent rational upper bound on the reciprocal test moment.
p=Q(19,20)**n
inv=(1-p)*Q(512,511)+p*sum(Q(m*512,2**n*(511+2**j)) for j,m in enumerate(a[n]))
assert ((1-inv)+(1-inv)**2/2)*pick['blocks']>Q(99035,10000)
assert (Q(4,100)+256*Q(1,10**6))/Q(1999999,2000000)<Q(403,10000)
assert Q(96001,100000)<(1-Q(403,20000))**2

U=np.array([np.eye(2),[[sqrt(.96),.2],[-.2,sqrt(.96)]]])
half=(U[0]+U[1])/np.linalg.norm(U[0]+U[1],axis=1,keepdims=True)
def program(n):
    return np.array([(half if k%4 else U[0])[k//4%2] for k in range(n)])
def pack(z,bank,flipped=False):
    S=np.array(list(product(range(2),repeat=len(z))))
    n=len(z)
    q=abs(z@U[:,0,:].T)**2
    x=bank+np.cumsum(q[np.arange(n),S],axis=1)
    out=np.floor(x+1e-10)
    good=(x-out<=.04+1e-10).all(axis=1)
    marks=np.diff(out,axis=1,prepend=0).astype(int)
    if flipped:marks^=np.arange(n)%2
    union=set()
    objects=0
    for s,w in zip(S[good],marks[good]):
        positions=list(runs(w))
        for flips in product(range(2),repeat=len(positions)):
            y=s.copy()
            objects+=1
            for k,m in zip(positions,flips):y[k:k+4]^=m
            union.add(y.tobytes())
    if not flipped:assert objects==len(union)<=len(S)
    return dict(length=n,valid=int(good.sum()),pairs=objects,images=len(union),settings=len(S))
checked=[]
for n in (4,8,12):
    c=pack(program(n),.04)
    assert c['pairs']==2**n and c['valid']==2**(n-n//4)
    checked.append(dict(case='saturate',**c))
    z=half[np.arange(n)%2]
    checked.append(dict(case='alternating',**pack(z,.04)))
    checked.append(dict(case='rename every second',**pack(z,.04,True)))
    for k in range(8):
        z=program(n)+.02j*rng.normal(size=(n,2))
        z/=np.linalg.norm(z,axis=1,keepdims=True)
        checked.append(dict(case='complex '+str(k),**pack(z,.04)))
save('runpacking-check',checked)
N=120000
trials=[]
def trial(name,n):
    marks=np.zeros((N,n),int)
    ok=np.ones(N,dtype=bool)
    bank=np.zeros((N,2))
    bank[:,0]=.04
    if name=='feedback':bank=.04*np.eye(2)[rng.integers(2,size=N)]
    seq=program(n)
    for j in range(n):
        s=rng.integers(2,size=N)
        if name.startswith('photon'):
            marks[:,j]=rng.integers(2,size=N)
            if name=='photon loss':ok&=rng.random(N)<.95
            continue
        if name=='feedback':
            z=U[rng.integers(2,size=N),bank.argmax(axis=1)]
        else:z=np.broadcast_to(seq[j],(N,2))
        q=abs(np.einsum('ijk,ik->ij',U[s],z))**2
        bank+=q
        paid=bank>=1-1e-10
        ok&=paid.sum(1)==1
        bank-=paid
        marks[:,j]=paid.argmax(axis=1)
    count=np.zeros(N,int)
    last=np.zeros(N,int)
    for j in range(n):
        last=np.where(marks[:,j]==marks[:,j-1],last+1,1)
        count+=last==4
        last[last==4]=0
    value=ok*2.**count
    ref=(.95**n if name=='photon loss' else 1.) if name!='saturate' else .5**(n//4)
    mean=ref*sum(m*2**j for j,m in enumerate(a[n]))/2**n if name!='saturate' else 1.
    assert abs(ok.mean()-ref)<=5*sqrt(ref*(1-ref)/N)+1e-9
    se=value.std(ddof=1)/sqrt(N)
    assert abs(value.mean()-mean)<=5*se+1e-9
    trials.append(dict(case=name,n=n,blocks=N,complete=ok.mean(),expected_complete=ref,
                       estimate=value.mean(),mean=mean,se=se))
for name in ('photon','photon loss','feedback','saturate'):trial(name,12 if name=='saturate' else pick['n'])
save('runpacking-trials',trials)
fig,(a,b)=figure('runpacking','Find four in a row, then start again')
for m,col in [('fixed',gray),('greedy',blue)]:
    rows=[r for r in data if r['p']==.95 and r['method']==m]
    a.plot([r['n'] for r in rows],[r['mean'] for r in rows],label=m.capitalize(),color=col)
a.axhline(1,color=orange,ls=':',label='Wave bound')
a.set(xlabel='Gates per block',ylabel='Mean weight, including misses',title='95% good photon gates')
a.legend(fontsize=9)
selected=[r for r in data if r['p']==.95 and r['method']=='greedy' and r['gates']]
b.plot([r['n'] for r in selected],[r['gates'] for r in selected],color=blue)
b.scatter([pick['n']],[pick['gates']],color=orange)
b.set(yscale='log',title='Cost of the greedy rule',xlabel='Gates per block',ylabel='Total launches sufficient')
finish(fig,'runpacking')
print(pick)
