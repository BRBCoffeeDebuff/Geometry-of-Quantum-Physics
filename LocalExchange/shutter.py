"""All-gate shutter comparison and checks of the sharp region."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from itertools import combinations

name='shutter'
rng=np.random.default_rng(74021)
N=160000


def upper(n,x):
    y=n*(1-np.asarray(x))
    j=np.floor(y)
    return 1-j*(2*y-j-1)/(n*(n-1))


# Explicitly decide at all stations, including those which are dark.
def exhaustive(n):
    masks=np.arange(4**n)[:,None]
    bits=(masks>>np.arange(2*n))%2
    on,off=bits[:,:n],bits[:,n:]
    rates=[]
    for m in [1,2]:
        votes=[]
        for s in combinations(range(n),m):
            votes.append(np.any(np.where(np.isin(np.arange(n),s),on,off),axis=1))
        rates.append(np.mean(votes,axis=0))
    a,b=rates
    assert np.max(b-upper(n,a))<1.e-11
    return np.unique(np.stack([a,b],axis=1),axis=0).T


lp=[]
for n in range(2,9):
    a,b=exhaustive(n)
    for x in [0.,.01,.16,.25,.37,.5,.625,.88,.95,1.]:
        res=linprog(-b,A_eq=[np.ones_like(a),a],b_eq=[1,x])
        assert res.success and abs(res.fun+upper(n,x))<1.e-9
        lp.append(dict(n=n,strategies=4**n,rate1=x,max_rate2=-res.fun,
                       bound=upper(n,x),best_gap=max(b-a)))
save(name+'-lp',lp)


def optical(kind,n,eta,h,m):
    # no click in a specified subset with k illuminated paths and l counters
    def blank(k,l):
        z=1-eta*k/2
        g={'pure':z,'mix':.02+.97*z+.01*z*z,'coherent':np.exp(z-1)}[kind]
        return (1-h)**l*g
    p0=blank(m,n)
    p1=m*(blank(m-1,n-1)-p0)+(n-m)*(blank(m,n-1)-p0)
    return np.array([p0,p1,1-p0-p1,1-blank(1,1)])


def launch(kind,n,eta,h,m):
    number={'pure':np.ones(N,dtype=int),
            'mix':rng.choice([0,1,2],N,p=[.02,.97,.01]),
            'coherent':rng.poisson(1.,N)}[kind]
    pulse=np.repeat(np.arange(N),number)
    path=rng.integers(2,size=len(pulse))
    keep=(path<m)&(rng.random(len(path))<eta)
    # Symmetric optical input, permute which actual arms receive these photons.
    which=np.argsort(rng.random((N,n)),axis=1)
    flags=rng.random((N,n))<h
    flags[pulse[keep],which[pulse[keep],path[keep]]]=True
    c=flags.sum(axis=1)
    return np.array([(c==0).mean(),(c==1).mean(),(c>1).mean(),
                     flags[np.arange(N),which[:,0]].mean()])


data=[]
timers=[]
for n in [3,4,8]:
    for kind,eta,h in [('pure',1.,0.),('mix',.95,.0005),('mix',.60,.0005),
                       ('coherent',.95,.0005)]:
        for m in [1,2]:
            z=optical(kind,n,eta,h,m)
            r=launch(kind,n,eta,h,m)
            assert max(abs(z-r))<.007
            data.append(dict(stations=n,kind=kind,eta=eta,dark=h,open=m,
                             zero=z[0],one=z[1],multiple=z[2],untouched=z[3],
                             samples=N,mc0=r[0],mc1=r[1],mc2plus=r[2],mc_local=r[3]))
    for law in ['optimal','dark noise','pair tag','ruler','rotation']:
        if n!=3 and law in ('ruler','rotation'):
            continue
        for lag in [0.,.5,1.]:
            for m in [1,2]:
                pair=np.argsort(rng.random((N,n)),axis=1)[:,:2]
                lit=np.zeros((N,n),dtype=bool)
                lit[np.arange(N)[:,None],pair[:,:m]]=True
                clock=rng.random((N,n))
                on=np.argsort(rng.random((N,n)),axis=1)<n//2
                off=np.zeros_like(on)
                if law=='dark noise':
                    off=rng.random((N,n))<.12
                if law=='pair tag':
                    on[:]=False
                    on[np.arange(N),pair[np.arange(N),rng.integers(2,size=N)]]=True
                if law=='ruler':
                    ranks=np.argsort(rng.random((N,n)),axis=1)
                    # at half input one of the two ends is eligible, plus the middle
                    on=ranks!=2
                    clock=np.where(ranks==0,.1,.6)
                if law=='rotation':
                    x=rng.dirichlet(np.ones(n),N)
                    on=x<=.5
                    clock=2/np.pi*np.arcsin(np.sqrt(np.minimum(1,2*x)))
                t=np.where(np.where(lit,on,off),clock,np.inf)
                first=t.min(axis=1)
                marks=np.isfinite(t)&((t==first[:,None])|(t<first[:,None]+lag))
                any_report=marks.any(axis=1).mean()
                local=marks[np.arange(N),pair[:,0]].mean()
                if law=='pair tag':
                    theory=m/2
                elif law=='ruler':
                    theory=[2/3,1.][m-1]
                elif law=='rotation':
                    theory=[.75,1.][m-1]
                else:
                    theory=1-(1-n//2/n if m==1 else 1-upper(n,n//2/n))*(
                        .88**(n-m) if law=='dark noise' else 1.)
                assert abs(any_report-theory)<.007
                timers.append(dict(n=n,rule=law,lag=lag,open=m,draws=N,any_mark=any_report,
                                   prediction=theory,multiple=(marks.sum(axis=1)>1).mean(),
                                   untouched=local))
save(name+'-data',data)
save(name+'-timers',timers)
trials=[]
for num in [512,8192]:
    cut=1/3+.010+np.sqrt(np.log(1000)/num)
    for label,a,b in [('limit',.52,.52+1/3),('nominal',None,None),('low',None,None)]:
        if a is None:
            a,b=[1-optical('mix',3,.95 if label=='nominal' else .60,.0005,k)[0]
                 for k in (1,2)]
        sign=1 if label=='limit' else -1
        x,y=rng.binomial(num,[a-sign*.005,b+sign*.005],size=(20000,2)).T/num
        trials.append(dict(case=label,n=num,one_open=a,both=b,delta=b-a,cutoff=cut,
                           rate=(y-x).mean(),rejects=(y-x>cut).sum(),repeats=len(y)))
save(name+'-trials',trials)

fig,(a,b)=figure(name,'A shutter tests whether the first mark was already possible',(11.45,4.25))
x=np.linspace(0,1,601)
a.fill_between(x,upper(3,x),color=blue,alpha=.09)
for n,col in [(3,blue),(8,green)]:
    a.plot(x,upper(n,x),label=f'{n} readers, ceiling',color=col,lw=2.1)
a.plot([0,.5],[0,1],ls='--',color=orange,lw=2,label='One photon, varying efficiency')
a.scatter([.5],[1],s=40,color=orange,zorder=4)
a.set(xlabel='Any mark with one arm open',ylabel='Any mark with both arms open',
      xlim=(0,1),ylim=(0,1.04),title='Every silent launch counts')
a.legend(loc='lower right',fontsize=8)
for j,(lab,key) in enumerate([('Rotation','rotation'),('Ruler','ruler'),('Pair tag','pair tag')]):
    rows=[r for r in timers if r['n']==3 and r['rule']==key and r['lag']==0.]
    b.barh(j-.16,rows[0]['prediction'],.29,color=blue,label='One open' if j==0 else None)
    b.barh(j+.16,rows[1]['prediction'],.29,color=orange,label='Both open' if j==0 else None)
for j,row in enumerate(trials[-2:],3):
    b.barh(j-.16,row['one_open'],.29,color=blue)
    b.barh(j+.16,row['both'],.29,color=orange)
b.set(yticks=range(5),yticklabels=['Rotation','Ruler','Pair tag','Mixed, 95%','Mixed, 60%'],
      xlabel='Any mark in the gate',xlim=(0,1.03),ylim=(-1.21,4.56),title='Three readers')
b.legend(fontsize=8,loc='lower right',ncol=2)
finish(fig,name)
