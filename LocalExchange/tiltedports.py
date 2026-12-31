"""Fixed connections, slightly unequal optical overlaps. Count all blocks."""
from common import np, save, figure, finish, blue, orange, green, gray
from math import sqrt,log,exp
from itertools import product
from fractions import Fraction as Q
rng=np.random.default_rng(68004)
b=.501
lo,hi=.5595,.5605
n=10
tol=1e-9
# Rational sufficient inequalities at worst calibration. sqrt(.5605)<.7487.
assert Q(7487,10000)**2>Q(5605,10000)
assert 4*(1-Q(7487,10000)-2*Q(501,1000)/8)>Q(499,1000)
assert 4*(1-Q(7487,10000))>2*Q(501,1000)
assert (Q(1,2)+28*Q(2,100000))/Q(99999,100000)<Q(501,1000)
assert Q(747,1000)**2<Q(5595,10000)*Q(998,1000)
assert Q(30,1000)**2>Q(4405,10000)*Q(2,1000)
assert Q(717,1000)**2>Q(503,1000)

variants=[]
for m in range(8,15):
    gain=1-sqrt(hi)-2*b/(m-2)
    k=min(j for j in range(1,m-1) if j*gain>=1-b)
    cost=2*m*2.**(k+1-m)
    p=.9999**m
    variants.append(dict(n=m,flips=k,width=k*gain,hot_upper=2*m/2**m,
                  failure_lower=.5**(k+1),cost=cost,photon_mean=p*2**(1-m)-(1-p)*cost,
                  break_even=(cost/(cost+2**(1-m)))**(1/m)))
save('tiltedports-data',variants)
C=5/8
assert abs(variants[2]['cost']-C)<tol
def risk(p,cost=C):
    r=p**n/512
    f=1-p**n
    t=3/8
    inv=1-r*t/(1+t)+f*cost*t/(1-t*cost) if t*cost<1 else None
    return dict(p=p,penalty=cost,run=r,defect=f,mean=r-cost*f,
                inverse=inv,miss=min(1.,1000*exp(44000*log(inv))) if inv and inv<1 else 1.)
save("tiltedports-risk",[risk(p,cost) for cost in (C,1,16) for p in (1.,.9999,.999,.95)])

def axes(c):
    return np.array([np.eye(2),[[sqrt(c),sqrt(1-c)],[-sqrt(1-c),sqrt(c)]]])
checks=[]
for c in [.5,lo,.56,hi,.60]:
    U=axes(c)
    change=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
    a=np.linspace(0,2*np.pi,16385)
    Z=np.vstack([np.cos(a),np.sin(a)]).T
    random=rng.normal(size=(10000,2))+1j*rng.normal(size=(10000,2))
    Z=np.vstack([Z,random/np.linalg.norm(random,axis=1,keepdims=True)])
    q=abs(Z@U[:,0,:].T)**2
    assert abs(q-abs((Z@change.conj())@(U@change)[:,0,:].T)**2).max()<tol
    d=abs(q[:,0]-q[:,1])
    maximum=q.max(axis=1)
    assert (maximum-(1+sqrt(c))/2-np.minimum(d,1-d)/2).max()<tol
    # The analytic bounds on the other fraction given q0>=.998.
    z=(sqrt(c*.998)-sqrt((1-c)*.002))**2
    w=(sqrt(c*.998)+sqrt((1-c)*.002))**2
    m=q[q[:,0]>=.998,1]
    assert m.min()>=z-tol and m.max()<=w+tol
    checks.append(dict(c=c,angle_deg=np.degrees(np.arccos(sqrt(c))),
        observed_min=m.min(),min_bound=z,observed_max=m.max(),max_bound=w,
        sum_max=q.sum(1).max(),difference_max=d.max(),margin_four=4*(1-sqrt(c)-2*b/8)-(1-b),
        margin_other=z-.503))
save("tiltedports-check",checks)

S=np.array(list(product([0,1],repeat=n)))
def possible(q,x):
    # Every potentially successful history under the relaxed reserve.
    a=q[np.arange(n),S]
    values=x+a.cumsum(axis=1)
    out=np.floor(values+1e-11)
    valid=np.all(values-out<=b+tol,axis=1)
    hits=valid&((out[:,-1]==n)|(out[:,-1]==0))
    indices=S[hits]
    size=len(indices)
    diameter=int((indices[:,None,:]!=indices[None,:,:]).sum(2).max()) if size else 0
    assert size<=20 and diameter<=3
    if size:assert (~valid).sum()>=32
    return int(size),int((~valid).sum()),diameter

attacks=[]
for c in [lo,.56,hi]:
    U=axes(c)
    for scale in (0,.025,.085,.15):
        outcomes=[]
        for trial in range(160):
            theta=rng.normal(0,scale,n)
            choose=rng.integers(2,size=n)
            z=np.cos(theta[:,None])*U[choose,0]+np.sin(theta[:,None])*U[choose,1]*np.exp(2j*np.pi*rng.random((n,1)))
            q=abs(z@U[:,0,:].T)**2
            x=rng.choice([.5,b,rng.random()*b])
            outcomes.append(possible(q,x))
        active=[p for p in outcomes if p[0]]
        attacks.append(dict(overlap=c,spread=scale,programs=len(outcomes),
            possible_runs=len(active),max_hot=max([p[0] for p in outcomes]),
            min_bad_when_hot=min([p[1] for p in active],default=None),
            max_diameter=max(p[2] for p in outcomes)))
save('tiltedports-attacks',attacks)

N=150000
U=axes(.56)
def experiment(name):
    # Pay all locally possible withdrawals. Stop scoring on the first failure.
    bank=np.zeros((N,2))
    x=.44 if name=='feedback' else (0. if name=='zero' else .50)
    bank[:,0]=x
    if name=='feedback':bank=.44*np.eye(2)[rng.integers(2,size=N)]
    valid=np.ones(N,dtype=bool)
    count=np.zeros(N,int)
    for j in range(n):
        s=rng.integers(2,size=N)
        if name.startswith('photon'):
            paid=np.eye(2)[rng.integers(2,size=N)]
            if name=='photon loss':valid&=rng.random(N)<.9999
        else:
            if name=='feedback':
                pulse=U[rng.integers(2,size=N),bank.argmax(1)]
            else:
                pulse=np.broadcast_to(U[0,0],(N,2))
            q=abs(np.einsum('ijk,ik->ij',U[s],pulse))**2
            bank+=q
            paid=bank>=1-1e-10
            valid&=paid.sum(1)==1
            bank-=paid
            if name=='forced miss' and j==9:valid[:]=False
        count+=paid[:,0].astype(int)
    run=valid&((count==n)|(count==0))
    fail=~valid
    if name in ['feedback','photon','photon loss']:
        good=.9999**10 if name=='photon loss' else 1.
        r,f=good/512,1-good
    else:
        r={'zero':1,'fixed':11,'forced miss':0}[name]/1024
        f=1-r
    for o,ref in [(run,r),(fail,f)]:
        assert abs(o.mean()-ref)<=5*sqrt(ref*(1-ref)/N)+tol
    return dict(case=name,blocks=N,runs=run.sum(),failures=fail.sum(),predicted_R=r,
        predicted_F=f,score=(run-C*fail).mean(),prediction=r-C*f)
rows=[experiment(s) for s in ('fixed','zero','forced miss','feedback','photon','photon loss')]
save('tiltedports-trials',rows)
fig,(a,bx)=figure('tiltedports','A small change in the analyzer angle')
for c,color in [(.5,gray),(.56,blue)]:
    theta=np.linspace(0,np.pi,1201)
    z=np.column_stack([np.cos(theta),np.sin(theta)])
    q=abs(z@axes(c)[:,0,:].T)**2
    a.plot(*q.T,color=color,label=f'Overlap {c:.2f}')
    a.scatter([1],[c],color=color,s=22)
a.set(xlabel='Fraction to A on setting 0',ylabel='Fraction to A on setting 1',
      title='Accessible boundary for one wave')
a.legend(loc='center',fontsize=8)
p=np.linspace(.99955,1,300)
bx.plot(1e6*(1-p),1000*(p**10/512-C*(1-p**10)),color=orange,label='Photon lower mean')
bx.axhline(0,color=blue,ls='--',label='Isolated wave upper mean')
bx.set(xlabel='Bad gates per million, on average',ylabel='Mean score × 1,000',title='Ten launches per block')
bx.legend(fontsize=8)
finish(fig,'tiltedports')
