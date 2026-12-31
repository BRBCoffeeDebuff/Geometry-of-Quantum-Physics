"""A common finite-risk comparison for complete and partial heat records."""
from math import log,exp,ceil,sqrt,pi
from itertools import combinations,product
from collections import defaultdict
from scipy.special import logsumexp
from scipy.stats import binom
from scipy.optimize import brentq,minimize_scalar
from common import np,save,figure,finish,blue,orange,green,gray
n,A,h,K=12,1.002,.998,1.
alpha,beta=.001,.05
a,b=-log(alpha),-log(beta)

def increments(m):
    t=np.arange(m+1)
    return np.diff(.5*(t+np.sin(t*pi/m)/np.sin(pi/m)))

def totals(m,n):
    # Count equal-probability paths by the difference in multiplicities of
    # opposite entries. Half the dimension suffices.
    h=m//2
    q=increments(m)
    dist={(0,)*h:1}
    for _ in range(n):
        nxt=defaultdict(int)
        for u,w in dist.items():
            for j in range(h):
                for sign in (-1,1):
                    nxt[u[:j]+(u[j]+sign,)+u[j+1:]]+=w
        dist=nxt
    assert sum(dist.values())==m**n
    s=n/2+np.array(list(dist))@(q[:h]-.5)
    return s,np.array(list(dist.values()))/m**n

def optical():
    rows=[]
    for m in (4,6,8):
        angle=2*pi*np.arange(m)/m
        v=np.exp(1j*angle)
        sums=np.cumsum(increments(m))
        exact=[.5*(j+max(abs(sum(c)) for c in combinations(v,j))) for j in range(1,m+1)]
        assert abs(sums-exact).max()<1e-9
        s,p=totals(m,4)
        direct=np.array(list(product(increments(m),repeat=4))).sum(axis=1)
        assert abs(p@np.exp(.5*s)-np.exp(.5*direct).mean())<1e-9
        for k in [32,256,2048,4096]:
            ph=(np.arange(k)+.27)*2*pi/(m*k)
            heat=.5*(1+np.cos(angle+ph[:,None]))
            cum=np.sort(heat)[:,::-1].cumsum(axis=1)
            assert np.max(cum-sums)<1e-9
            rows.append(dict(m=m,points=k,max_partial_sum_error=max(sums-cum.max(axis=0)),
                 simultaneous_gap=min(np.max(sums-cum,axis=1)),
                 mean_top=heat.max(axis=1).mean()))
    save("heatchord-check",rows)

def compressed(x,p):
    pos=(x>1e-13)&(p>0)
    return np.r_[0,x[pos]],np.r_[1-p[pos].sum(),p[pos]]

def schedule(wave,photon):
    x,r=wave
    y,s=photon
    lo,hi=x@r,y@s
    out=dict(wave=lo,photon=hi,threshold='',up='',down='',blocks='',false='',miss='')
    if lo>=hi-1e-13:
        return out
    def rate(v,p,c,sign):
        lp=np.log(p)
        def tilt(u):
            z=lp+sign*u*(v-c)
            return np.exp(z-logsumexp(z))@(sign*(v-c))
        u=brentq(tilt,0,500)
        return -logsumexp(lp+sign*u*(v-c)),u
    def dif(c):
        return rate(x,r,c,1)[0]/a-rate(y,s,c,-1)[0]/b
    eps=(hi-lo)*1e-7
    c=brentq(dif,lo+eps,hi-eps,xtol=2e-15)
    u,t=rate(x,r,c,1)
    v,f=rate(y,s,c,-1)
    blocks=ceil(max(a/u,b/v))
    out.update(threshold=c,up=t,down=f,blocks=blocks,false=exp(-u*blocks),miss=exp(-v*blocks))
    return out

optical()
rows=[]
base=np.arange(n+1)
p=.998**n*binom.pmf(base,n,.95/2)
for m in (4,6,8):
    def f(t):
        return t*(1-(n*h-K)/(n*A))+log(np.exp(-t*np.sin(np.arange(m)*pi/m)**2).mean())
    w=min(1.,2*exp(n*minimize_scalar(f,bounds=(0,50),method='bounded').fun))
    prob=2*p[-1]
    full=schedule((np.array([0.,1]),np.array([1-w,w])),(np.array([0.,1]),np.array([1-prob,prob])))
    rows.append(dict(m=m,z='full',**full))
    s,r=totals(m,n)
    hot=np.maximum(s,n-s)
    for z in np.arange(6.,11.,.25):
        wave=compressed(hot-z,r)
        photon=compressed((h*base-K)/A-z,2*p)
        rows.append(dict(m=m,z=z,**schedule(wave,photon)))
save("heatchord-data",rows)

def best(m,part):
    cand=[row for row in rows if row['m']==m and row['blocks'] and
          ((row['z']!='full' and row['z']<(11*h-K)/A) if part else row['z']=='full')]
    return min(cand,key=lambda v:v['blocks']) if cand else None

choice=best(8,True)

z=choice['z'] if choice else 9.5
rng=np.random.default_rng(67023)
B=500000
hits=defaultdict(list)
for _ in range(B//5000):
    shape=(5000,n)
    count=rng.multinomial(n,[.475,.475,.05],size=5000)
    accepted=rng.random(5000)<.998**n
    hits['photon'].append(np.maximum(0,(count[:,:2].max(axis=1)*h-K)/A-z)*accepted)
    j=rng.integers(8,size=shape)
    hits['envelope'].append(np.maximum(0,abs(increments(8)[j].sum(axis=1)-6)+6-z))
    for kind in ('aligned','halfway','adaptive','leak'):
        left=np.zeros(5000)
        for step,i in enumerate(j.T):
            phase=i*pi/4
            if kind=='adaptive':
                phase=phase+np.where(left>step/2,pi/8,0)
            if kind=='halfway':
                phase=phase+pi/8
            if kind=='leak':
                phase*=0
            left+=abs(1+np.exp(1j*phase))**2/4
        hits[kind].append(np.maximum(0,np.maximum(left,n-left)-z))
trials=[]
for k,items in hits.items():
    score=np.concatenate(items)
    se=score.std(ddof=1)/sqrt(B)
    ref=choice['wave'] if k=='envelope' else choice['photon'] if k=='photon' else ''
    if ref!='':
        assert abs(score.mean()-ref)<5*se
    elif k!='leak':
        assert score.mean()<choice['wave']+5*se
    trials.append(dict(case=k,z=z,expected=ref,mean=score.mean(),se=se,nonzero=(score>0).sum()))
save('heatchord-trials',trials)
fig,(x,y)=figure('heatchord','Are very hot partial runs more useful?')
a8=[a for a in rows if a['m']==8 and a['z']!='full']
for key,col in [('wave',blue),('photon',orange)]:
    x.semilogy([a['z'] for a in a8],[a[key] for a in a8],color=col,label=key.capitalize())
x.legend()
x.set(xlabel='Threshold above the reserve',ylabel='Expected credit or bound',title='Same eight phases')
for k,col in [(8,blue),(6,green),(4,gray)]:
    ok=[a for a in rows if a['m']==k and a['z']!='full' and a['blocks']]
    if ok:
        y.semilogy([a['z'] for a in ok],[a['blocks'] for a in ok],'o-',color=col,label=f'{k} phases')
y.axhline(best(8,False)['blocks'],color=orange,ls='--',label='Full, 8')
y.axvline((11*h-K)/A,color=gray,ls=':',label='Last partial')
y.set(xlabel='Threshold above the reserve',ylabel='Sufficient blocks',title='Only positive separations')
y.set_ylim(3e4,1e7)
y.legend(fontsize=8,loc='upper center',bbox_to_anchor=(.5,1.025),ncol=3,facecolor='white',frameon=True,framealpha=1,edgecolor='none')
finish(fig,'heatchord')
