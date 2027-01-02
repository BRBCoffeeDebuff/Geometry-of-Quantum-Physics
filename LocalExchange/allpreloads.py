"""Supply for a continuum and for a finite choice made after loading."""
from common import np,save,figure,finish,blue,green,orange,gray
name='allpreloads'
rng=np.random.default_rng(81002)
pi=np.pi
N=400000
rho=np.sqrt(rng.random(N))
phi=2*pi*rng.random(N)
X=np.stack([rho*np.cos(phi),rho*np.sin(phi),np.sqrt(1-rho*rho)],axis=1)
assert abs((1+rho/2).mean()-4/3)<.004
# Scan rings of directions, oriented with the rare sign at A.
data=[]
for m in [4,8,16,32,64,128,256,512]:
    d=2*pi/m
    # Closest azimuth, with a direct dot-product check on a separate subset.
    t=rho*np.cos(phi-d*np.rint(phi/d))
    c=t/np.hypot(t,X[:,2])
    p=np.arange(1,m+1)*.5/m
    i=np.floor((1-c)*m).astype(int)
    a=1.-.5*(i+1)/m
    a=np.maximum(.5,a)
    find=np.arange(m)*d
    direct=np.zeros(96)
    v=X[:96,:2]@np.stack([np.cos(find),np.sin(find)])
    for q in p:
        wants=(2*np.sqrt(q*(1-q))*v+(2*q-1)*X[:96,2,None]>0).any(axis=1)
        direct=np.maximum(direct,wants*(1-q))
    assert max(abs(direct-a[:96]))<1e-12
    assert all(a<=.5+.5*rho+1e-10)
    data.append(dict(azimuths=m,latitudes=m,n=N,mean=(.5+a).mean(),
                     exact_sample=(1+.5*rho).mean(),limit=4/3,top=(.5+a).max()))
def menu(k,m):
    alpha=np.r_[pi*np.arange(k)/k,2*pi*np.arange(m)/m]
    p=np.r_[np.full(k,.5),np.full(m,.25)]
    h=2*np.sqrt(p*(1-p))
    return p,np.stack([h*np.cos(alpha),h*np.sin(alpha),2*p-1])
def census(k,m):
    p,axes=menu(k,m)
    plus=X@axes>0
    code=plus.astype(int)@(1<<np.arange(k+m))
    ids,count=np.unique(code,return_counts=True)
    values=(ids[:,None]&(1<<np.arange(k+m)))>0
    # Whether a particular request is chosen is independent of its wiring to A or B.
    need=np.where(values,1-p,p)
    rows=[]
    for w in range(1<<(k+m)):
        hit=values^((w&(1<<np.arange(k+m)))>0)
        a=np.max(need*hit,axis=1)
        b=np.max(need*~hit,axis=1)
        mu=np.dot(count,a+b)/N
        rows.append(dict(balanced=k,biased=m,mask=w,observed_mean=mu,
                         maximum=max(a+b)))
    return rows,np.mean(plus[:,k:].any(axis=1))
def union(m):
    h=pi/m
    return 1-np.arctan(.5*np.tan(h))/(2*h)
grid=[]
for m in [3,4,8]:
    for n in [8,32,128,512,2048]:
        t=(np.arange(n)+.5)*pi/m/n
        q=3*np.cos(t)**2
        obs=np.mean(q/(1+q))
        grid.append(dict(biased=m,steps=n,value=obs,exact=union(m),error=obs-union(m)))
        if n==2048:
            assert abs(obs-union(m))<1e-7
trials=[]
scan=[]
for k,m in [(2,4),(3,3),(4,4),(6,3),(8,4)]:
    rows,freq=census(k,m)
    scan+=rows
    bound=1-.5/k+.25*union(m)
    minimum=min(x['observed_mean'] for x in rows)
    trials.append(dict(balanced=k,biased=m,union_sample=freq,union_exact=union(m),
            analytic=bound,assignments=len(rows),best_sample=minimum,
            worst_sample=max(x['observed_mean'] for x in rows)))
    assert abs(freq-union(m))<.004 and minimum>=bound-.004
# Fully specified comparators.
p,axes=menu(8,4)
wt=(1-p)/sum(1-p)
J=rng.choice(len(p),N,p=wt)
q=p[J]
actual=np.einsum('ij,ij->i',X,axes.T[J])>0
V=rng.random(N)
tests=[]
for label,A,B,win in [
    ('uniform_balance',V,1-V,V>1-q),
    ('pure_separate',np.full(N,.5),np.full(N,.5),V<q),
    ('prior_choice',actual*(1-q),(~actual)*q,actual),
    ('full_ready',.5+.5*rho,np.full(N,.5),actual)]:
    lack=np.maximum(0.,np.where(win,1-q-A,q-B))
    flag=lack>.005
    clipped=np.minimum(.75,A)+np.minimum(.75,B)
    tests.append(dict(model=label,n=N,mean=(A+B).mean(),truncated=clipped.mean(),
                      flag=flag.mean(),score=(clipped+7*flag).mean()))
assert tests[0]['flag']==tests[2]['flag']==tests[3]['flag']==0
assert abs(tests[1]['flag']-3/28)<.004
def risk(p):
    a,b=1.038/8.5,p/8.5
    kl=a*np.log(a/b)+(1-a)*np.log((1-a)/(1-b))
    return np.exp(-400000*kl)
risks=[dict(launches=400000,lower=1.058,threshold=1.038,upper=1.018,
            false_sign=risk(1.058),false_threshold=risk(1.018))]
for key,vals in [('data',data),('trials',trials),('wiring',scan),('grid',grid),
                 ('controls',tests),('risk',risks)]:
    save(name+'-'+key,vals)
fig,(a,b)=figure(name,'Readiness for an unknown measurement direction',(11.35,4.4))
r=np.linspace(0,1,101)
a.fill_between(r,0,.5,color=orange,alpha=.45,label='common outcome pad')
a.fill_between(r,.5,1+.5*r,color=blue,alpha=.55,label='rare outcome pad')
a.axhline(4/3,label='mean total',ls='--',color=gray)
a.set(xlabel='Distance from disk center',ylabel='Spare pulses needed',ylim=(0,1.96))
a.legend(fontsize=8,loc='upper left')
b.plot([x['latitudes'] for x in data],[x['mean'] for x in data],marker='o',color=blue)
b.axhline(4/3,color=gray,ls='--',label='all axes')
b.axhline(trials[-1]['analytic'],color=orange,ls=':',label='12-setting lower bound')
b.set(xscale='log',xlabel='Number of directions around each ring',ylabel='Mean spare pulses',
      ylim=(1.08,1.37))
b.legend(fontsize=8,loc='lower right')
finish(fig,name)
print(trials[-1],risks)
