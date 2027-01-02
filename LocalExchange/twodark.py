"""67F. Full repeat payment versus a late choice of optical recombination."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
from scipy.optimize import minimize_scalar
rng=np.random.default_rng(67006)
eff=.90
dark=.0001
numbers=np.array([.01,.98,.01])
mix=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)


def charge(K):
    x=max(0,1-K)
    return 1-np.sqrt(1-x*x)


def through(a,phase=0.):
    output=mix@np.array([np.sqrt(a),np.sqrt(1-a)*np.exp(1j*phase)])
    assert abs(np.vdot(output,output)-1)<1e-12
    return float(abs(output[1])**2)


def optimize(K):
    lo=max(.5,1-min(1.,K))
    total=max(1.,2-K)
    high=min(1.,total-lo)
    def value(x):
        return through(x)+through(total-x)
    if high<=lo:
        x=lo
    else:
        x=minimize_scalar(value,bounds=(lo,high),method='bounded',options={'xatol':1e-13}).x
    exact=charge(K)
    assert abs(value(x)-exact)<1e-8
    # No equal-sum assumption on this two-dimensional search.
    errors=[]
    for n in [31,127,511]:
        u=np.linspace(0,1,n+1)
        d=np.array([through(x) for x in u])
        mask=(u[:,None]+u[None,:]>=2-K-1e-12)&(u[:,None]>=1-K-1e-12)&(u[None,:]>=1-K-1e-12)
        errors.append(np.min((d[:,None]+d[None,:])[mask])-exact)
    return dict(K=K,exact=exact,free_first=x,minimized=value(x),grid31=errors[0],
                grid127=errors[1],grid511=errors[2])


def predicted(q):
    def quiet(v,k):
        return (1-dark)**k*sum(numbers[i]*(1-eff*v)**i for i in range(3))
    both=quiet(1,2)
    left,right=quiet(q,1),quiet(1-q,1)
    return np.array([both,left-both,right-both,1-left-right+both])


def enumerate_counts(p):
    out=np.zeros(4)
    choices=[(0,1-eff),(2,eff*p),(1,eff*(1-p))]
    for n,w in enumerate(numbers):
        for hits in product(choices,repeat=n):
            for flags in range(4):
                bits=flags
                prob=w*(dark**flags.bit_count())*(1-dark)**(2-flags.bit_count())
                for k,h in hits:
                    bits|=k
                    prob*=h
                out[bits]+=prob
    return out


def sample(n,p):
    arrivals=rng.choice(3,n,p=numbers)
    flags=rng.random((n,2))<dark
    for j in range(2):
        ok=np.flatnonzero((arrivals>j)&(rng.random(n)<eff))
        flags[ok,(rng.random(len(ok))>p).astype(int)]=True
    return flags@[2,1]


def pay(actions,parts,K):
    # A unit must have been acquired when a report is made. Retain all surplus up to K.
    x=np.full(2,K,dtype=float)
    for action,energy in zip(actions,parts):
        x+=energy
        if action:
            x[2-action]-=1
        if min(x)<-1e-12:
            return False
        x=np.minimum(x,K)
    return True


def checks():
    out=[]
    for label,eta in [('limited',1.),('tilted',1.),('leaked',1.),('powered',1.),('vary',.8)]:
        funds=0.
        r=0.
        loss=0.
        avg=np.zeros(2)
        for x,y in product(range(3),repeat=2):
            prob=[1-eta,eta/2,eta/2]
            prob=prob[x]*prob[y]
            repeat=x==y and x>0
            wave=np.full((2,2),.5)
            if repeat and label in ['tilted','leaked']:
                wave[:,2-x]=.75
                wave[:,x-1]=.25
            if label=='vary':
                scale=np.array([x!=0,y!=0],dtype=float)+.5*repeat+1-eta-eta*eta/4
                wave*=scale[:,None]
            works=pay((x,y),wave,.5)
            funds+=prob*works
            r+=prob*repeat*(works or label=='powered')
            avg+=prob*wave.sum(axis=1)
            audit=np.full((2,2),.5) if label=='leaked' else wave
            loss+=prob*np.sum(abs((mix@np.sqrt(audit).T)[1])**2)
        assert max(abs(avg-1.))<1e-12
        out.append(dict(control=label,eta=eta,affordable=funds,repeat=r,dark_sum=loss,
                        mean1=avg[0],mean2=avg[1]))
    return out


law=predicted(.5)
assert max(abs(enumerate_counts(.5)-law))<1e-10
repeat=sum(law[1:3]**2)
grid=[optimize(K) for K in [0.,.5,1.,2.,.25,.75]]
rows=[]
for K in [0.,.5,1.,2.,.25,.75]:
    for v in [0.,.988,1.,.95]:
        p=(1+v)/2
        a=predicted(p)
        assert max(abs(enumerate_counts(p)-a))<1e-10
        r=a[1]+a[3]
        price=eff*charge(K)
        rows.append(dict(K=K,V=v,repeat=repeat,price=price,dark=r,score=price*repeat-2*r,
                         **{f'read{i:02b}':q for i,q in enumerate(law)},
                         **{f'mix{i:02b}':q for i,q in enumerate(a)}))

# First decision with probability 1/3, second with probability 1/2 on the direct path.
n=300000
schedule=np.where(rng.random(n)<1/3,0,1+rng.integers(2,size=n))
tables=[]
u=0.
for k in range(3):
    count=sum(schedule==k)
    first=sample(count,.994 if k==0 else .5)
    second=sample(count,.994 if k==1 else .5) if k else np.zeros(count,dtype=int)
    h=np.bincount(first*4+second,minlength=16)
    events=sum((first==second)&np.isin(first,[1,2])) if k==2 else sum((first if k==0 else second)%2)
    coeff=eff*charge(.5) if k==2 else -1
    u+=3*coeff*events/n
    tables.append(dict(schedule=['M','DM','DD'][k],N=count,events=events,term=3*coeff*events/n,
                       **{f'p{i:04b}':v for i,v in enumerate(h)}))
save('twodark-trials',tables)
save('twodark-data',rows)
save('twodark-check',grid)
save('twodark-control',checks())
fig,(a,b)=figure('twodark','A repeated bill needs light in the nominally dark output')
d=np.linspace(.5,1,201)
a.plot(d,[through(x) for x in d],c=blue)
a.plot(.75,through(.75),'o',c=orange)
a.annotate('75/25 split',( .75,through(.75)),xytext=(.56,.19),
           arrowprops=dict(arrowstyle='->',color=orange))
a.set(xlabel='Fraction sent to the larger arm',ylabel='Least dark energy in one launch')
ks=np.linspace(0,1,151)
b.plot(ks,[eff*charge(K)*repeat/2 for K in ks],c=blue,label='Required by payments')
b.axhline(predicted(.994)[1::2].sum(),c=green,ls='--',label='Photon model')
b.plot(.5,eff*charge(.5)*repeat/2,'o',c=orange)
b.set(xlabel='Capacity per lamp',ylabel='Mean dark flag probability')
b.legend(fontsize=8)
finish(fig,'twodark')
