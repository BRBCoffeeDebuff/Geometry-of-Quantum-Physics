"""A commuting analogue of a mixed bounded / field correlation at multiple sites."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import comb,factorial2,eval_hermitenorm
from scipy.integrate import quad
rng=np.random.default_rng(72004)
name='doubleprobe'

def closed(n,r,s,tag,shared,ordered):
    coef=r*np.sqrt(2/np.pi)*(1 if tag=='sign' else .5)
    scale_mass=(.5**(n/2)+1.5**(n/2))/2 if shared else ((np.sqrt(.5)+np.sqrt(1.5))/2)**n
    val=coef**n
    if not ordered and tag=='indicator':
        val+=sum(comb(n,2*j)*coef**(n-2*j)*(s/4)**j*factorial2(2*j-1)
                 for j in range(1,n//2+1))
    return val*scale_mass

def integrate(n,r,s,tag,shared,ordered):
    # Integrate over a shared Gaussian after averaging the private variables.
    def normal(z):
        return np.exp(-z*z/2)/np.sqrt(2*np.pi)
    m=quad(lambda z:normal(z)*z,0,np.inf,epsabs=1e-13)[0]
    d=(2 if tag=='sign' else 1)*m*r
    b=.5*np.sqrt(s) if tag=='indicator' else 0.
    def channel(z):
        if ordered and b:
            return b**n*eval_hermitenorm(n,z+d/b)
        return (d+b*z)**n
    val=quad(lambda z:normal(z)*channel(z),-12,12,epsabs=1.e-12)[0]
    levels=np.sqrt([.5,1.5])
    a=np.mean(levels**n) if shared else np.mean(levels)**n
    return a*val

def sample(N,n,r,s,tag,shared):
    y=rng.normal(size=(N,n))
    x=r*y+np.sqrt(s)*rng.normal(size=(N,1))+np.sqrt(1-r*r-s)*rng.normal(size=(N,n))
    gains=np.sqrt(rng.choice([.5,1.5],size=(N,1 if shared else n)))
    scale=np.prod(np.broadcast_to(gains,x.shape),axis=1)
    flags=np.sign(y) if tag=='sign' else y>0
    w=scale*flags.prod(axis=1)
    raw=x.prod(axis=1)
    clean=raw.copy()
    # n <= 4. Subtract every pair contraction, then add each disjoint double pairing.
    for i in range(n):
        for j in range(i):
            clean-=s*np.delete(x,[i,j],axis=1).prod(axis=1)
    if n==4:
        clean+=3*s*s
    return w*raw,w*clean

rows=[]
trials=[]
for key,r,s,tag,shared in [('common',.8,.2,'sign',True),('independent',.8,.2,'sign',False),
                         ('indicator',.8,.2,'indicator',True),('far',.8,0.,'indicator',True),
                         ('disconnected',0.,.2,'sign',True)]:
    for n in [1,2,4,8]:
        p,q=[closed(n,r,s,tag,shared,ordered) for ordered in [False,True]]
        for ordered,pred in enumerate([p,q]):
            assert abs(pred-integrate(n,r,s,tag,shared,ordered))<1e-9
        scale2=(.5**n+1.5**n)/2 if shared else 1.
        rows.append(dict(case=key,n=n,raw=p,ordered=q,
                         singles=closed(1,r,s,tag,shared,True)**n,normalized=q/np.sqrt(scale2)))
        if n>4:
            continue
        for N in [20000,200000]:
            for ordered,obs in enumerate(sample(N,n,r,s,tag,shared)):
                mu=obs.mean()
                se=obs.std(ddof=1)/np.sqrt(N)
                pred=[p,q][ordered]
                assert abs(mu-pred)<5*se+1e-9
                trials.append(dict(case=key,n=n,N=N,ordered=ordered,mean=mu,se=se,target=pred))
save(name+'-data',rows)
save(name+'-trials',trials)
target=closed(2,.8,.2,'sign',True,False)
assert 1.25*(1+2*.2**2)<2
risk0=2/(1.e5*.18**2)
risk1=2/(1.e5*(target-.22)**2)
assert max(risk0,risk1)<.001
save(name+'-risk',[dict(mean=target,second=1.25*(1+2*.2**2),null=risk0,miss=risk1)])
fig,(l,r)=figure(name,'The same gain can persist across separated probes',(11.,4.3))
for case,col,lab in [('common',blue,'Shared gain'),('independent',orange,'Independent gains')]:
    vals=[q for q in rows if q['case']==case]
    l.plot([q['n'] for q in vals],[q['ordered'] for q in vals],color=col,label=lab,marker='o')
l.set(xticks=[1,2,4,8],xlabel='Copies',ylabel='Mixed sign correlation',title='One-site averages agree')
l.legend(fontsize=8)
s=np.linspace(0,.35,80)
for key,col,lab in [(False,blue,'Raw'),(True,orange,'Pair term removed')]:
    r.plot(s,[closed(2,.8,v,'indicator',True,key) for v in s],color=col,label=lab)
r.set(xlabel='Common covariance before gain',ylabel='Two-site indicator correlation',title='Shared field noise adds a second effect')
r.legend(fontsize=8)
finish(fig,name)
