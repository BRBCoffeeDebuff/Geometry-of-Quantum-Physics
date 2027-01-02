"""Whole-run score. The proposed three-letter bonus fails a physical check."""
from collections import defaultdict
from math import sqrt,log,ceil,exp
from fractions import Fraction as Q
from itertools import product,groupby
from scipy.optimize import brentq
from common import np,save,figure,finish,blue,orange,green,gray
rng=np.random.default_rng(68006)
def score(r,full):
    return (Q(2**r,2*r) if r>=4 else Q(1)) if full else Q(2**(r//4))
def laws(full):
    tables=[{Q(1):1}]
    for n in range(1,28):
        cur=defaultdict(int)
        for r in range(1,n+1):
            s=score(r,full)
            for z,a in tables[n-r].items():cur[z*s]+=a
        assert sum(cur.values())==2**(n-1)
        tables.append(dict(cur))
    return tables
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

eps=1e-9
U=np.array([np.eye(2),[[sqrt(.8),sqrt(.2)],[-sqrt(.2),sqrt(.8)]]])
bis=(U[0]+U[1])/np.linalg.norm(U[0]+U[1],axis=1,keepdims=True)
# Virtual energy, labels and diameter, using strict rational margins.
assert (Q(1,5)+54*Q(2,10000))/Q(9999,10000)<Q(211,1000)
assert Q(2001,10000)<(1-2*Q(211,1000))**2
assert Q(8001,10000)<(1-Q(211,2000))**2

def value(w,proposed=False):
    total=Q(1)
    for _,block in groupby(w):
        r=len(list(block))
        total*=Q(2**r,min(2*r,2**r)) if proposed else score(r,True)
    return total
def fields(Z,bank,change):
    n=len(Z)
    s=np.array(list(product(range(2),repeat=n)))
    q=abs((Z@change.conj())@(U@change)[:,0,:].T)**2
    assert abs(q-abs(Z@U[:,0,:].T)**2).max()<eps
    t=bank+q[np.arange(n),s].cumsum(axis=1)
    filled=np.floor(t+1e-10)
    ok=(t-filled<=.20+eps).all(1)
    records=np.diff(filled[ok],prepend=0,axis=1).astype(int)
    if len(records):
        assert np.all(records==records[0])
        w=records[0]
        result=value(w)*Q(len(records),len(s))
        naive=value(w,True)*Q(len(records),len(s))
        assert result<=1
    else:
        result=naive=0
    return dict(n=n,valid=ok.sum(),strings=len(s),mean=float(result),naive=float(naive))
R=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
tests=[]
for n in (3,4,8,12):
    z=np.array([bis[j//3%2] for j in range(n)])
    tests.append(dict(case='bisector triples',**fields(z,.20,R)))
    z=np.array([(U[0] if j%4==0 else bis)[j//4%2] for j in range(n)])
    row=fields(z,.20,R)
    if n%4==0:assert abs(row['mean']-1)<eps
    tests.append(dict(case='tight fours',**row))
    for j in range(16):
        out=z+.025j*rng.normal(size=(n,2))
        out/=np.linalg.norm(out,axis=1,keepdims=True)
        tests.append(dict(case='complex '+str(j),**fields(out,.20,R)))
assert tests[0]['naive']>1
save('wholeword-check',tests)
full=laws(True)
# All 2^15 fair records with the two initial labels. Compare exact counts.
direct=defaultdict(int)
for w in product(range(2),repeat=15):direct[value(w)]+=1
assert direct=={w:2*t for w,t in full[15].items()}
save('wholeword-count',[dict(num=w.numerator,den=w.denominator,strings=direct[w])
                          for w in sorted(direct)])
rows=[]
design=[]
for m,D in [('whole',full),('fours',laws(False))]:
    for p in [.95,.90,.97,.99]:
        good=[]
        for n in range(4,28):
            mean,pick=choice(D[n],n,p)
            gates,_,blocks,t,inv=pick or ('','','','','')
            row=dict(method=m,p=p,n=n,mean=mean,gates=gates,blocks=blocks,
                     tilt=t,inverse=inv,miss=1000*exp(blocks*log(inv)) if pick else '')
            rows.append(row)
            if pick:good.append(row)
        if good:design.append(min(good,key=lambda r:r['gates']))
save('wholeword-data',rows)
save('wholeword-design',design)
pick=design[0]
assert pick['n']==15 and pick['blocks']==508 and pick['tilt']==1/16
q=Q(19,20)**15
inverse=(1-q)*Q(16,15)+q*sum(Q(n,32768)*16/(15+w) for w,n in direct.items())
assert 20000*inverse**508<1
threshold=brentq(lambda t:-.5*log(1-t)-t**3/24-1,.6,.96)
print(pick,threshold)
# Independent physical trajectories, including broken control and the original triple score.
def sim(case,N=150000):
    n=15 if case not in ('tight','triples') else 12
    bank=np.zeros((N,2))
    bank[:,0]=.2
    if case=='feedback':bank=.2*np.eye(2)[rng.integers(2,size=N)]
    valid=np.ones(N,dtype=bool)
    run=np.zeros(N,int)
    last=np.zeros(N,int)
    first=np.zeros(N,int)
    four=np.ones(N,dtype=bool)
    weight=np.ones(N)
    naive=np.ones(N)
    def pay(index):
        x=run[index]
        weight[index]*=np.where(x>=4,2.**x/(2*x),1)
        naive[index]*=np.maximum(1,2.**x/(2*x))
    for j in range(n):
        s=rng.integers(2,size=N)
        if case in ('photon','photon loss'):
            letter=rng.integers(2,size=N)
            if case=='photon loss':valid&=rng.random(N)<.95
        else:
            if case=='feedback':z=U[rng.integers(2,size=N),bank.argmax(1)]
            elif case=='tight':
                z=np.broadcast_to((U[0] if j%4==0 else bis)[j//4%2],(N,2))
            else:z=np.broadcast_to(bis[j//3%2],(N,2))
            power=abs(np.einsum('ijk,ik->ij',U[s],z))**2
            bank+=power
            paid=bank>=1-1e-10
            valid&=paid.sum(1)==1
            bank-=paid
            letter=paid.argmax(1)
        if j==0:first=letter
        if j<4:four&=letter==first
        new=(letter!=last)&(run>0)
        pay(new)
        run[new]=0
        run+=1
        last=letter
    pay(run>0)
    weight*=valid
    naive*=valid
    p={'tight':.125,'photon loss':.95**15}.get(case,1.)
    expected=(p*sum(float(w)*v for w,v in direct.items())/32768
              if n==15 else 1.)
    if n==15:
        assert abs((four&valid).mean()-p/8)<5*sqrt((p/8)*(1-p/8)/N)
    assert abs(valid.mean()-p)<5*sqrt(p*(1-p)/N)+eps
    se=weight.std(ddof=1)/sqrt(N)
    return dict(case=case,N=N,complete=valid.mean(),expected_complete=p,
        first_four_and_valid=(four&valid).mean(),score=weight.mean(),
        expected=expected,se=se,proposed=naive.mean())
trials=[sim(s) for s in ('photon','photon loss','feedback','tight','triples')]
save('wholeword-trials',trials)
fig,(a,b)=figure('wholeword','Use the entire run, including the last payment')
for name,col,label in [('whole',blue,'Whole run'),('fours',orange,'Groups of four')]:
    points=[r for r in rows if r['p']==.95 and r['method']==name]
    a.plot([r['n'] for r in points],[r['mean'] for r in points],label=label,color=col)
a.axhline(1,ls=':',color=gray)
a.set(title='95% good photon gates',xlabel='Launches per block',ylabel='Mean score')
a.legend()
for p,col in [(.95,blue),(.97,green),(.99,orange)]:
    points=[r for r in rows if r['p']==p and r['method']=='whole' and r['gates']]
    b.plot([r['n'] for r in points],[r['gates'] for r in points],label=f'{p:.0%}',color=col)
b.set(yscale='log',title='Fixed error targets',xlabel='Launches per block',ylabel='Total launches sufficient')
b.legend()
finish(fig,'wholeword')
