"""Four controlled phases with two comparison classes and an explicit threshold mimic."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from scipy.linalg import expm
from functools import lru_cache

name='twolevels'
rng=np.random.default_rng(77014)
phi=np.array([0,np.pi/2,np.pi,3*np.pi/2,np.pi/4])
keys=['blank','left','right','both','zero','ninety','half_turn','two_seventy','held_45']
def stats(r):
    c=r[...,1]+r[...,2]-r[...,3]-r[...,0]
    d=(r[...,5]+r[...,7]-r[...,4]-r[...,6])*.5
    return c,d,.5+(2*d-c)/8
def raw(x,y,z):
    return np.concatenate([np.stack([x*0,x,y,x+y],axis=-1),
                           (x+y)[...,None]/2-np.real(z[...,None]*np.exp(1j*phi))],axis=-1)
def wave(x,y,phase=0,overlap=1):
    return raw(np.asarray(x),np.asarray(y),np.sqrt(x*y)*overlap*np.exp(1j*phase))
def poiss(x):
    return -np.expm1(-x)
def dark(p,d):
    return d+(1-d)*p
def mimic(eta):
    # The four events for two survivors are chosen before setting selection.
    pair=np.mean([wave(x,y,t)>.6 for x,y in [(1.44,.16),(.16,1.44)] for t in [0,np.pi]],axis=0)
    one=np.mean([wave(x,0)>.6 for x in [1.,1.6]]+[wave(0,y)>.6 for y in [1.,1.6]],axis=0)
    return eta**2*pair+2*eta*(1-eta)*one
def entangled(eta):
    h=1-(1-eta)**2
    return np.r_[0,h/2,h/2,h,1-((1-eta)**2+eta*(1-eta)+eta**2*(1+np.cos(2*phi))/4)]
def squeezed(n,eta):
    r=np.arcsinh(np.sqrt(n))
    def rot(t):
        return np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])
    def empty(s):
        return 2/np.sqrt(np.linalg.det(s+np.eye(2)))
    s=eta*np.diag(np.exp([-2*r,2*r]))+(1-eta)*np.eye(2)
    q=empty(s)
    f=np.array([empty((s+rot(t)@s@rot(t).T)/2) for t in phi])
    return 1-np.r_[1,q,q,q*q,f]
rows=[]
def case(label,r):
    c,d,w=stats(r)
    rows.append(dict(case=label,**dict(zip(keys,r)),C=c,D2=d,win=w,
                     classical_excess=2*abs(d)-c,separable_excess=2*abs(d)+c-2*np.sqrt(max(0,c))))
case('aligned coherent',poiss(wave(.5,.5)))
case('aligned coherent dark .01',dark(poiss(wave(1,1)),.01))
case('unbalanced',poiss(wave(1.44,.16)))
case('mismatched',poiss(wave(.8,.8,.14,.6)))
case('mixer gain error',poiss(wave(.5,.5)*np.r_[np.ones(4),np.full(5,1.5)]))
case('separate squeezers',dark(squeezed(1.25,.8),.01))
for e,d in [(1.,0),(.8,.01),(.3,.02)]:
    p=dark(entangled(e),d)
    t=dark(mimic(e),d)
    assert max(abs(p[:8]-t[:8]))<1e-12
    assert abs(p[-1]-t[-1]-(1-d)*e**2/4)<1e-12
    case('shared photon pair %.1f'%e,p)
    case('wave and fixed threshold %.1f'%e,t)
save(name+'-data',rows)

# Independent propagation of squeezed-vacuum amplitudes in even total number shells.
@lru_cache(None)
def splitter(n):
    j=np.arange(1,n+1)
    K=np.diag(np.sqrt(j*(n+1-j)),1)
    return expm((K.T-K)*np.pi/4)
def fock(n,eta):
    ref=1-squeezed(n,eta)
    a=[(1+n)**(-.25)]
    z=-np.sqrt(n/(1+n))
    for k in range(1,65):
        a.extend([0.,a[-1]*z*np.sqrt((2*k-1)/(2*k))])
    a=np.array(a)
    q=np.zeros(9)
    for k in range(0,129,2):
        j=np.arange(k+1)
        w=a[j]*a[k-j]
        power=(1-eta)**j
        q[:4]+=[w@w,w**2@power,w**2@power[::-1],(w@w)*(1-eta)**k]
        out=splitter(k)@(w[:,None]*np.exp(1j*np.outer(j,phi)))
        assert max(abs(np.sum(abs(out)**2,axis=0)-w@w))<1e-10
        q[4:]+=power@abs(out)**2
        if k in [4,8,16,32,64,96,128]:
            checks.append(dict(mean=n,eta=eta,total_cutoff=k,norm_tail=1-q[0],
                              maximum_error=max(abs(q-ref)),silence_zero=q[4],silence_quarter=q[5]))
    assert max(abs(q-ref))<1e-8
checks=[]
for n,eta in [(.1,.8),(1.,1.),(1.25,.8),(1.25,.2),(2.,.95)]:
    fock(n,eta)
save(name+'-checks',checks)
samples=[]
for m in [1,4,16]:
    x,y=10**rng.uniform(-5,2,(2,131072))
    z=np.sqrt(x*y)*rng.uniform(size=len(x))*np.exp(2j*np.pi*rng.uniform(size=len(x)))
    rates=dark(poiss(raw(x,y,z)),rng.uniform(0,.1,(len(x),1)))
    v=rates.reshape(-1,m,9).mean(axis=1)
    c,h,p=stats(v)
    assert min(c-2*abs(h))>-1e-12
    for t in [512,len(c)]:
        samples.append(dict(components=m,n=t,min_slack=min(c[:t]-2*abs(h[:t])),max_score=max(p[:t])))
save(name+'-samples',samples)

grid=[]
for eta in [.2,.5,.8,1.]:
    for x in [.05,.25,.5,1.,1.25,2.,4.,10.,20.]:
        c,d,w=stats(squeezed(x,eta))
        q=lambda e:(1+x*e*(2-e))**(-.5)
        assert abs(d-q(eta)+1/(1+eta*x))<1e-12
        grid.append(dict(eta=eta,mean=x,C=c,D2=d,win=w,two_efficiency_slack=q(eta)-q(eta/2)**2))
save(name+'-grid',grid)
N=20000
p0=.504
p1=.99*rows[5]['win']-.004
cut=int(binom.isf(.001,N,p0))+1
assert binom.sf(cut-1,N,p0)<=.001<binom.sf(cut-2,N,p0)
trials=[]
for label,p in [('classical ceiling',p0),('squeezed floor',p1),('pair',rows[8]['win']),('threshold',rows[9]['win'])]:
    w=rng.binomial(N,p,100000)
    trials.append(dict(case=label,n=N,p=p,cut=cut,exact_reject=binom.sf(cut-1,N,p),
                       exact_miss=binom.cdf(cut-1,N,p),synthetic=np.mean(w>=cut)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Two bounds and an exact imitation on the eight chosen settings',(11.7,4.15))
u=np.linspace(0,1,401)
a.fill_between(u*u,0,u*u/2,color=blue,alpha=.14)
a.plot(u*u,u*u/2,color=blue,label='Classical Poisson limit')
a.plot(u*u,u-u*u/2,color=green,label='Separable upper bound')
for i,c,l in [(5,green,'Separate squeezers'),(8,orange,'Shared pair')]:
    a.scatter(rows[i]['C'],rows[i]['D2'],color=c,s=44,zorder=5,label=l)
a.set(xlim=(-.035,1.01),ylim=(-.02,.64),xlabel='Overlap, C',ylabel='Four-phase difference',title='Same counter and optical settings')
a.legend(loc='upper center',ncol=2,fontsize=8)
j=np.arange(9)
b.plot(j,[rows[8][k] for k in keys],'o',ms=9,mfc='none',mew=1.6,color=orange,label='Shared pair')
b.plot(j,[rows[9][k] for k in keys],'+',ms=7,mew=1.6,color=blue,label='Threshold wave')
b.axvline(7.5,ls='--',lw=1,color=gray)
b.set(xticks=j,xticklabels=['Off','L','R','Both','0°','90°','180°','270°','45°'],ylim=(-.065,1.23),
      ylabel='Click probability',xlabel='Four switches, four phases, one extra angle',title='The last angle reveals this imitation')
b.legend(loc='upper center',ncol=2,fontsize=8)
finish(fig,name)
