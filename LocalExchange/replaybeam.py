"""Paired meter check. Matched classical splits and explicit joint outcome tables."""
from common import np,save,figure,finish,blue,green,orange,gray
from math import log,exp,sqrt
from scipy.optimize import linprog
from scipy.stats import binom
name='replaybeam'
rng=np.random.default_rng(79015)
b=.005;lam=.7
logfactor=np.log(1+lam*(np.array([-1.,0.,1.])-b))
def exact(n,positive,negative):
    # Condition on the number of discordant pairs. Count how many scores exceed the limit.
    d=positive+negative
    if d==0:return 0.
    x=np.arange(n+1)
    cutoff=(log(100)-(n-x)*logfactor[1]-x*logfactor[0])/(logfactor[2]-logfactor[0])
    prob=binom.pmf(x,n,d)@binom.sf(np.floor(cutoff),x,positive/d)
    assert -1e-13<=prob<=1+1e-13
    return min(1.,max(0.,prob))
def exact2(n,p,q):
    # Independent recurrence over all pairs of discordance counts.
    v=np.zeros((n+1,n+1));v[0,0]=1
    for k in range(n):
        u=v*(1-p-q)
        u[1:]+=p*v[:-1]
        u[:,1:]+=q*v[:,:-1]
        v=u
    i,j=np.indices(v.shape)
    return v[i*logfactor[2]+j*logfactor[0]+(n-i-j)*logfactor[1]>log(100)].sum()
joint=[('same answer',0.,0.),('fair uncorrelated',.25,.25),('boundary',.0525,.0475),
       ('max discordance',.5025,.4975),('matched target',.1,0.),('worst tail bound',.09,.005),
       ('linear both',.09,.09),('unmatched step',.50,0.)]
n=512;reps=20000
trials=[];curves=[]
for kind,p,q in joint:
    theoretical=exact(n,p,q)
    if kind in ('boundary','worst tail bound'):
        assert abs(theoretical-exact2(n,p,q))<1e-10
    batches=rng.multinomial(n,[q,max(0.,1-p-q),p],size=reps)
    logs=batches@logfactor
    prob=(logs>log(100)).mean()
    assert abs(prob-theoretical)<.006
    trials.append(dict(case=kind,p10=p,p01=q,n=n,batches=reps,mean_log=logs.mean(),
               fraction_reject=prob,exact=theoretical,mc_se=sqrt(theoretical*(1-theoretical)/reps)))
    for k in range(16,n+1,8):
        curves.append(dict(case=kind,n=k,reject=exact(k,p,q)))
save(name+'-trials',trials)
save(name+'-curve',curves)
# Marginal upper envelopes with arbitrary dependence within one pair.
r=np.exp(-.5*logfactor)
bound=.09*r[2]+.005*r[0]+.905*r[1]
assert 10*bound**n<.0041 and np.isclose(r[1],1/sqrt(.9965))
save(name+'-data',[dict(n=n,bias=b,lam=lam,alpha=.01,worst_moment=bound,miss_bound=10*bound**n)])
# A sharp one-sided comparison on a common ordered support.
menu=[]
for m in [3,8,21,45]:
    for j in range(12):
        p,q=rng.dirichlet(np.ones(m),2)
        diff=p-q
        best=max(0,max(np.cumsum(diff[::-1])))
        lp=linprog(-diff,A_ub=-np.diff(np.eye(m),axis=0),b_ub=np.zeros(m-1),bounds=(0,1))
        assert lp.success and abs(lp.fun+best)<1e-8
        menu.append(dict(support=m,case=j,LP=-lp.fun,threshold=best,error=abs(lp.fun+best)))
save(name+'-menu',menu)
# Independent draw of 79J's edge-source marginal. Widen the replay slightly upward.
m=300000
a=rng.beta(1,.25,2*m)
u=np.sqrt(1-a/2)
u=u[rng.random(len(u))<1/(sqrt(2)*u)][:m]
assert len(u)==m
x=(1+u)/2
y=np.minimum(x+.002,1.)
def band(n):
    r=rng.beta(1.25,1.25,3*n)
    w=np.minimum(r,1-r)*rng.beta(.5,.75,3*n)
    w=w[rng.random(len(w))<.5/(1-w)][:n]
    assert len(w)==n
    return (1+np.sqrt(w)*rng.choice([-1.,1.],n))/2
def linear(n):return rng.random(n)
probe=[]
for case,tx,ty in [('matched 79J',band(m),band(m)),('linear',linear(m),linear(m)),
                  ('meter changes',band(m),linear(m))]:
    X=(x>tx).astype(int)
    Y=(y>ty).astype(int)
    assert abs(u.mean()-.7627597635017)<.006
    assert abs(X.mean()-(x.mean() if case=='linear' else 1))<.006
    assert abs(Y.mean()-(1 if case=='matched 79J' else y.mean()))<.006
    probe.append(dict(case=case,n=m,input=x.mean(),replay=y.mean(),rate_X=X.mean(),rate_Y=Y.mean(),
                     difference=(X-Y).mean(),paired_se=(X-Y).std(ddof=1)/sqrt(m)))
save(name+'-probe',probe)
fig,(a,c)=figure(name,'A known split tests a different promise',(11.7,4.25))
x=np.linspace(.84,1,201)
a.plot(x,x,color=blue,label='Linear response to a bare input',lw=2.5)
a.plot([.5+.5/sqrt(2),1],[1,1],lw=2.4,color=orange,label='Matched angular meter at the pole')
a.vlines(.9,.9,1,color=gray,ls='--')
a.annotate('Ten points at 90/10',(.902,.95),xytext=(4,0),textcoords='offset points',fontsize=9)
a.set(title='Feed the same share into the same meter',xlabel='Actual arriving plus share',ylabel='Plus probability',ylim=(.8,1.021))
a.legend(loc='lower right',fontsize=8)
for k,col in [('worst tail bound',blue),('boundary',green),('matched target',orange)]:
    d=[r for r in curves if r['case']==k]
    c.plot([r['n'] for r in d],[r['reject'] for r in d],color=col,lw=2.2,
         label={'worst tail bound':'Alternative at its error limits','boundary':'Allowed difference .005','matched target':'One certain vs 90%'}[k])
c.set(title='A fixed test on paired answers',xlabel='Number of pairs',ylabel='Rejection probability',ylim=(-.045,1.05))
c.legend(loc='center right',fontsize=8)
finish(fig,name)
