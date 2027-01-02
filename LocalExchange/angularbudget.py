"""Worst angular motion via independent discrete matching and cap formulas."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linear_sum_assignment
from scipy.stats import binom
name='angularbudget'
rng=np.random.default_rng(80004)
def angle(t):
    return np.arccos(np.clip(1-2*t,-1,1))
def frac(a):
    return np.sin(np.clip(a,0,np.pi)/2)**2
def floor(q,p,L):
    m,M=sorted([q,p])
    return np.minimum(m,np.maximum(frac(angle(M)-L),q+p-frac(angle(m)+L)))
def required(q,p,r):
    m,M=sorted([q,p])
    if r>=m:
        return 0.
    return max(angle(M)-angle(r),angle(q+p-r)-angle(m))
def match(t,dist,q,p,L):
    cost=((t[:,None]<q)&(t[None,:]<p)).astype(float)
    cost[dist>L+1e-11]=1e6
    i,j=linear_sum_assignment(cost)
    assert np.max(dist[i,j])<=L+1e-10
    return cost[i,j].mean()
def exchange(t,q,p,r):
    b=r+(q-r)+(p-r)
    return np.select([(r<=t)&(t<q),(q<=t)&(t<b)],
                     [t+p-r,t-q+r],t)
pairs=[(.5,.5),(.25,.75),(.25,.4),(.7,.35),(.15,.65),(.7,.7)]
rows=[]
checks=[]
trials=[]
n=200000
t=rng.random(n)
phi=rng.random(n)*2*np.pi
z=1-2*t
x=2*np.sqrt(t*(1-t))*np.cos(phi)
for q,p in pairs:
    threshold=required(q,p,q*p)
    assert abs(floor(q,p,threshold)-q*p)<1e-12
    for L in [0.,.25,.5,.8,1.2,1.6,2.,np.pi,threshold]:
        r=float(floor(q,p,L))
        assert abs(floor(p,q,L)-r)<1e-12
        assert abs(floor(1-q,1-p,L)-(1-p-q+r))<1e-12
        assert required(q,p,r)<=L+1e-12
        # A discontinuous endpoint map, a rigid rotation and an unbounded refresh.
        y=exchange(t,q,p,r)
        motion=abs(angle(t)-angle(y)).max()
        assert motion<=L+1e-10
        old=t<q
        a=np.mean(old&(y<p))
        rot=(z*np.cos(L)+x*np.sin(L)>1-2*p)
        b=np.mean(old&rot)
        c=np.mean(old&(rng.random(n)<p))
        assert abs(a-r)<.006 and b>=r-.006 and abs(c-q*p)<.006
        trials.append(dict(q=q,p=p,radians=L,n=n,bound=r,exchange=a,max_move=motion,
                           rotation=b,fresh=c,product=q*p))
        rows.append(dict(q=q,p=p,L=L,min_joint=r,independent=q*p,
                         needed_for_product=threshold,needed_for_bound=required(q,p,r)))
        for bins,meridians in [(100,1),(200,1),(400,1),(40,6)]:
            u=np.repeat((np.arange(bins)+.5)/bins,meridians)
            if meridians==1:
                dist=abs(angle(u[:,None])-angle(u[None,:]))
            else:
                f=2*np.pi*np.arange(u.size)/meridians
                s=np.array([np.sin(angle(u))*np.cos(f),np.sin(angle(u))*np.sin(f),1-2*u])
                gram=s.T@s
                np.fill_diagonal(gram,1.)
                dist=np.arccos(gram.clip(-1.,1.))
            v=match(u,dist,q,p,L)
            assert abs(v-r)<=3/bins
            checks.append(dict(q=q,p=p,L=L,bins=bins,longitude=meridians,assignment=v,
                               analytic=r,error=v-r))
risk=[]
for role,rate in [('calibrated_floor',floor(.5,.5,.25)-.01),('independent',.25+.01)]:
    k=int(np.ceil(1500*.313)-1)
    risk.append(dict(role=role,n=1500,highest_reject_count=k,AA=rate,
                     rejection=binom.cdf(k,1500,rate),nonrejection=binom.sf(k,1500,rate)))
assert risk[0]['rejection']<.01 and risk[1]['nonrejection']<.01
for key,data in [('data',rows),('grid',checks),('trials',trials),('risk',risk)]:
    save(name+'-'+key,data)
print([(m,max(abs(d['error']) for d in checks if d['bins']==m)) for m in [40,100,200,400]])
fig,(a,b)=figure(name,'How quickly can the first label be forgotten?',(10.8,4.2))
L=np.linspace(0,2,701)
for ax,(q,p),lim in zip([a,b],pairs[:2],[.54,.31]):
    ax.plot(L,floor(q,p,L),color=blue,label='smallest possible AA')
    ax.axhline(q*p,ls='--',color=green,label='independent')
    ax.axvline(required(q,p,q*p),color=gray,ls=':')
    r=[d for d in checks if d['q']==q and d['p']==p and d['bins']==400 and d['L']<=2]
    ax.scatter([d['L'] for d in r],[d['assignment'] for d in r],s=18,color=orange,zorder=4,label='assignment')
    ax.set(xlabel='Maximum angular travel (radians)',ylabel='AA probability',
           title='First %.2f, second %.2f'%(q,p),ylim=(-.015,lim),xlim=(0,2))
a.legend(loc='upper right',fontsize=8)
finish(fig,name)
