"""A joint readout. The analog charge is never replaced by a rounded count."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import poisson,binom
from scipy.integrate import quad
models=['unit','zero_two','drift','shared','uniform']
s=np.log(2)
rng=np.random.default_rng(64001)
def analytic(a,m,t):
    silent={'shared':.5*(1-np.exp(-t)),'drift':.25*t}.get(m,0.)
    h={'shared':(1+np.exp(-t))/2,'zero_two':(1+np.exp(-2*t))/2,
       'uniform':-np.expm1(-2*t)/(2*t)}.get(m,np.exp(-t))
    return np.array([np.exp(-a*(1-h+silent)),np.exp(-a*(1+silent))])
def conditional(a,m,t,k):
    n=np.arange(k+1)
    pm=poisson.pmf(n,a)
    offset=0.
    if m=='shared':
        law=poisson.pmf(n,.5*a)
        both=law[:,None]*law[None,:]
        return np.array([(both*np.exp(-t*(n[:,None]+n))).sum(),
                         law[0]**2*(law@np.exp(-t*n))])
    if m=='drift':offset=.25*a
    if m=='zero_two':
        cond=binom.pmf(n[None,:],n[:,None],.5)@np.exp(-2*t*n)
    elif m=='uniform':
        cond=quad(lambda x:.5*np.exp(-t*x),0,2)[0]**n
    else:
        cond=np.exp(-t*n)
    return np.exp(-t*offset)*np.array([pm@cond,pm[0]])
def launches(m):
    n=rng.poisson(1.,80000)
    y=n.copy()
    if m=='shared':
        c=rng.poisson(.5,len(n))
        n=c+rng.poisson(.5,len(n))
        y=c+rng.poisson(.5,len(n))
    if m=='drift':y=n+.25
    if m=='uniform':
        y=np.bincount(np.repeat(np.arange(len(n)),n),weights=rng.uniform(0,2,n.sum()),minlength=len(n))
    if m=='zero_two':y=2*rng.binomial(n,.5)
    return n,y
data=[];steps=[];trials=[]
for m in models:
    n,y=launches(m)
    for a in [1.,.2,2.,4.]:
        hs=[]
        for t in (s,2*s):
            w=analytic(a,m,t)
            for k in (4,8,12,16,24,32):
                r=conditional(a,m,t,k)
                err=max(abs(r-w))
                steps.append(dict(model=m,A=a,s=t,k=k,error=err))
            assert err<1.e-9
            hs.append(np.log(r[0]/r[1])/a)
            data.append(dict(model=m,A=a,s=t,all_score=r[0],quiet_score=r[1],
                             quiet_only=r[1]*np.exp(a),mark_transform=hs[-1]))
            if a==1.:
                u=np.exp(-t*y)
                for name,x,ref in zip(['all','quiet'],[u,u*(n==0)],w):
                    trials.append(dict(model=m,s=t,which=name,N=len(y),sample=x.mean(),
                                  truth=ref,err=abs(x.mean()-ref)))
        if a==1.:print(m,hs,hs[1]-hs[0]**2)
save('pairedmark-data',data);save('pairedmark-steps',steps);save('pairedmark-trials',trials)
fig,(a,b)=figure('pairedmark','What went into the meter when the counter stayed quiet?',size=(10.7,4.0))
x=np.arange(len(models))
for ax,tag,title in [(a,'all_score','Mean of all scores'),(b,'quiet_score','Mean with zero on trials with a count')]:
    for t,side,c,label in [(s,-1,blue,'First score'),(2*s,1,orange,'Squared score')]:
        v=[r[tag] for r in data if r['A']==1 and r['s']==t]
        ax.bar(x+side*.18,v,width=.36,color=c,label=label)
    ax.set(xticks=x,xticklabels=['Unit','0 or 2','Drift','Half shared','Uniform'],ylim=(0,.84 if ax==a else .48),ylabel=title)
    ax.tick_params(axis='x',labelsize=8)
    ax.legend(ncol=2,fontsize=8)
finish(fig,'pairedmark')
