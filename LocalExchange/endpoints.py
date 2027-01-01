"""Three station simulation. A station receives only its own local share and seed."""
import itertools
from scipy.optimize import minimize_scalar
from common import np,save,figure,finish,blue,orange,green,gray

name='endpoints'
rng=np.random.default_rng(74020)
N=120000
perms=np.array(list(itertools.permutations([0,1,2])))


def law(kind):
    if kind=='uniform':
        return lambda x:np.clip(x,0,1),lambda x:x
    return (lambda x:1-np.cos(np.pi*np.clip(x,0,1)/2)**4,
            lambda y:2/np.pi*np.arccos((1-np.clip(y,0,1))**.25))


def coupling(kind,d):
    f,inv=law(kind)
    def obj(s):
        return 3*f(s+d)-1.5*f(s)-2
    x=minimize_scalar(lambda s:-obj(s),bounds=(0,1-d),method='bounded',
                      options={'xatol':1e-12})
    return max(0.,min(1.,max(-x.fun,obj(0.),obj(1-d))))


def times(kind,d,v):
    f,inv=law(kind)
    b=coupling(kind,d)
    return inv(2*v/3),inv((2+(v+b)%1)/3)


def local(x,role,u,early,late,wrong):
    cut=np.where(role==0,u,1-u if not wrong else u)
    passed=(role!=2)&(x>0)&np.where(role==0,x>=cut,x>cut)
    t=np.where(passed,early,np.where((role==2)&(x>0),late,np.inf))
    return t,passed&(cut<=.5)


def run(weights,roles,u,early,late,lag,kind,wrong=False):
    w=np.broadcast_to(weights,roles.shape)
    rec=[local(w[:,j],roles[:,j],u,early,late,wrong) for j in range(3)]
    t,tag=[np.array(a).T for a in zip(*rec)]
    idx=np.arange(len(t))
    win=np.argmin(t,axis=1)
    a=t[idx,win]
    count=((t==a[:,None])|(t<(a+lag)[:,None])).sum(axis=1)
    miss=~np.isfinite(a)
    score=(~miss)&tag[idx,win]
    f,_=law(kind)
    err=0
    for j,s in itertools.product(range(3),np.linspace(0.,1.,11)):
        err=max(err,abs(np.mean((win==j)&(a<=s))-w[:,j].mean()*f(s)))
    return dict(missed=miss.mean(),multiple=np.mean((count>=2)&~miss),
                max_joint_error=err,score=score.mean(),first0=np.mean((win==0)&~miss))


data=[]
quad=[]
controls=[]
for kind in ['rotation','uniform']:
    f,inv=law(kind)
    gap=lambda x:inv((2+x)/3)-inv(2*x/3)
    opt=minimize_scalar(gap,bounds=(0.,1.),method='bounded')
    d0=min(opt.fun,gap(0.),gap(1.))
    for d in [.1,d0-.001,d0+.001,.5,1.]:
        b=coupling(kind,d)
        role=perms[rng.integers(6,size=N)]
        u,v=rng.random((2,N))
        early,late=times(kind,d,v)
        for w in [(1,0,0),(.5,.5,0),(.7,0,.3),(1/3,)*3,(.61,.27,.12),
                  (.6,.4-1.e-6,1.e-6),(.6,.4,0)]:
            a=run(w,role,u,early,late,d,kind)
            pred=b*(np.count_nonzero(w)-1)/3
            theory=2*sum(min(x,.5) for x in w)/3
            assert a['missed']==0 and max(abs(a['score']-theory),a['max_joint_error'],
                                         abs(a['multiple']-pred))<.008
            data.append(dict(law=kind,d=d,limit=d0,n=N,x=w[0],y=w[1],z=w[2],**a,
                             multiple_exact=pred,score_exact=theory))
        # Enumerate all permutation and threshold intervals exactly. Integrate the
        # fraction of clock quantiles with no time to stop on two uniform grids.
        for n in [128,4096]:
            aa,bb=times(kind,d,(np.arange(n)+.5)/n)
            clash=np.mean(bb-aa<d)
            w=(.61,.27,.12)
            mass=np.zeros(3)
            tag=multi=0.
            for i,j,k in perms:
                for arm,l,r in [(i,0,w[i]),(k,w[i],1-w[j]),(j,1-w[j],1)]:
                    mass[arm]+=(r-l)/6
                    if arm!=k:
                        tag+=min(r-l,.5)/6
                        multi+=clash*(r-l)/6
            assert abs(multi-2*b/3)<2/n and max(abs(mass-w))<1e-12
            quad.append(dict(law=kind,delay=d,n=n,first0=mass[0],tag=tag,
                             multiple=multi,exact=2*b/3))
        if kind=='rotation' and d==.1:
            for label,w,r,h,k in [
                ('fixed roles',(.61,.27,.12),np.tile([0,1,2],(N,1)),d,False),
                ('same test',(.61,.27,.12),role,d,True),
                ('slow message',(.61,.27,.12),role,d+.6*(rng.random(N)<.05),False),
                ('signs',(.5,.5,0),role,d,False),
                ('axes',np.eye(3)[rng.integers(2,size=N)],role,d,False)]:
                controls.append(dict(case=label,n=N,**run(w,r,u,early,late,h,kind,k)))
save(name+'-data',data)
save(name+'-quadrature',quad)
save(name+'-controls',controls)

trials=[]
for n in [128,1024]:
    for label,p in [('fixed meter',(.505,.495)),('threshold',(2/3-.005,1/3+.005))]:
        x,y=rng.binomial(n,p,size=(20000,2)).T/n
        trials.append(dict(case=label,n=n,score=(x-y).mean(),
                           error_bound=np.exp(-n*(1/6-.01)**2),
                           reject_fixed=((x-y)>1/6).sum(),reps=len(x)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'One interval gives a winner, a second clock leaves time to stop',(11.2,4.05))
for y,(i,j,k) in enumerate([(0,1,2),(1,2,0),(2,0,1)]):
    x=0.
    for arm,role in [(i,'early'),(k,'late'),(j,'early')]:
        v=[.61,.27,.12][arm]
        a.barh(y,v,left=x,height=.68,color=[blue,green,orange][arm],edgecolor='white')
        a.text(x+v/2,y,'ABC'[arm]+'\n'+role,color='white',fontsize=9,ha='center',va='center')
        x+=v
a.set(yticks=[],xlim=(0,1),xlabel='Shared uniform draw',title='Three orders of the same .61 / .27 / .12 split')
ds=np.linspace(0.,1.,241)
bb=np.array([coupling('rotation',d) for d in ds])
for n,c,t in [(2,blue,'Two positive inputs'),(3,orange,'Three positive inputs')]:
    b.plot(ds,bb*(n-1)/3,color=c,label=t,lw=2.5)
    sub=[r for r in data if r['law']=='rotation' and r['x']==(.5 if n==2 else .61)]
    b.scatter([r['d'] for r in sub],[r['multiple'] for r in sub],s=28,color='white',
              edgecolors=c,zorder=3)
b.axvline(sub[0]['limit'],ls=':',color=gray)
b.set(xlim=(0,1),ylim=(-.025,.71),xlabel='Stop delay in gate units',ylabel='Multiple marks per launch',
      title='Each delay gets its own schedule')
b.legend(fontsize=8)
finish(fig,name)
