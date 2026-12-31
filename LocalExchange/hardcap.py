"""Deterministic budget, a random calorimeter, and variance on a delay tree."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad
from math import comb
rng=np.random.default_rng(64006)
m=np.sinh(.1)/.1
mean=m*(1+np.e)/2
def below(x,c):
    edge=np.log(np.maximum(c-np.exp(x),1.e-30))
    return np.clip(edge,-.1,.1)
def integrands(x,c):
    v=below(x,c)
    return np.array([(v+.1)/.2,((v+.1)*np.exp(x)+np.exp(v)-np.exp(-.1))/.2])
def law(c,pair):
    p=1-(1.5+.125*pair[0])/np.e
    low=(.5*m+.125*pair[1])/np.e
    return np.array([p,mean-low-c*p])
data=[];refine=[]
N=200000
n=rng.poisson(1,N)
w=np.exp(rng.integers(0,2,n.sum())+rng.uniform(-.1,.1,n.sum()))
energy=np.bincount(np.repeat(np.arange(N),n),weights=w,minlength=N)
blur=np.exp(rng.uniform(-.02,.02,N))
for c in [mean,2.25]:
    pair=[5*quad(lambda x:integrands(x,c)[i],-.1,.1,epsabs=1.e-13,
           points=[np.log(c-np.exp(-.1))] if c==mean else None)[0] for i in (0,1)]
    target=law(c,pair)
    for size in (16,64,256,1024,4096,16384):
        xx=-.1+.2*(np.arange(size)+.5)/size
        numerical=law(c,integrands(xx,c).mean(axis=1))
        err=max(abs(target-numerical))
        refine.append(dict(cap=c,n=size,p=numerical[0],expected_excess=numerical[1],error=err))
    assert err<1.e-8
    excess=np.maximum(energy-c,0)
    data.append(dict(mean=mean,cap=c,above=target[0],min_extra=target[1],
                 sampled_above=np.mean(energy>c),sampled_extra=excess.mean(),se_extra=excess.std()/np.sqrt(N),
                 powered_threshold=np.mean(energy*blur>2.32),
                 capped_threshold=np.mean(np.minimum(energy,c)*blur>2.32),max_observed=energy.max()))
assert np.all((energy*blur>2.32)==(energy>2.25))
save('hardcap-data',data);save('hardcap-steps',refine)
def tree(n,tau,direct):
    x=(np.arange(n)+.5)/n
    w=np.exp(np.r_[.2*x-.1,.2*x+.9])
    weight=w/w.sum()
    p=np.cos(tau*w/2)**2
    z=np.exp(-1j*tau*w)
    path=np.ones((1,len(w)),complex)
    r=0.
    out=[]
    for d in range(17):
        s=sum(comb(d,k)*(weight@(p**k*(1-p)**(d-k)))**2 for k in range(d+1))
        if d<=8 and direct:
            if d:path=np.concatenate([(path+path*z)/2,(path-path*z)/2])
            u=((abs(path)**2@weight)**2).sum()
            assert abs(u-s)<1.e-8
        else:u=''
        out.append(dict(delay=tau,depth=d,independent=s*.25,shared=.25,
                    residual=.001*r,bound=.001*r+.25*s,path_sum=u))
        r+=s
    return out
rows=[]
for tau in (.8,1.):
    a=tree(1024,tau,True)
    z=tree(8192,tau,False)
    for i,j in zip(a,z):i['mesh_change']=abs(i['bound']-j['bound'])
    rows+=a
save('hardcap-tree',rows)
fig,(a,b)=figure('hardcap','A fixed input budget and a fluctuating input make different predictions',size=(10.5,3.85))
x=np.linspace(0,8,401)
for v,lab,c in [(energy,'Poisson marks',blue),(np.minimum(energy,2.25),'Clamped to 2.25',orange)]:
    a.step(x,1-np.searchsorted(np.sort(v),x,side='right')/N,where='post',label=lab,color=c)
a.axvline(2.32,color=gray,ls=':',label='Test threshold')
a.set(xlabel='Energy before readout noise',ylabel='Fraction above energy',ylim=(-.04,.75))
a.legend(fontsize=8)
for tau,c in [(.8,blue),(1.,green)]:
    v=[r for r in rows if r['delay']==tau]
    b.plot([r['depth'] for r in v],[r['bound'] for r in v],marker='.',color=c,label=f'Delay {tau:g}, independent')
b.axhline(.25,color=orange,ls='--',label='Shared randomness')
b.set(xlabel='Number of splits per route',ylabel='Variance divided by squared budget',yscale='log',ylim=(.0004,.44))
b.legend(fontsize=8,loc='lower left')
finish(fig,'hardcap')
print(data)
