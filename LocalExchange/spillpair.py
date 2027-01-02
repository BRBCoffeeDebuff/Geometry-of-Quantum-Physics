"""Cumulative rate and action test with spilling. Independent flow and arrival integrations."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from scipy.stats import binom
from scipy.integrate import quad
name='spillpair'
rng=np.random.default_rng(77020)
def demand(A,R,l,d):
    n=len(l)
    b=0.
    for j in range(n):
        for k in range(j,n):
            needed=k-j+1
            if needed>R[d[k]]-R[l[j]]+1e-10:
                return np.inf
            b=max(b,needed-A[d[k]]+A[l[j]])
    return b
def network(A,R,l,d):
    # Minimize a common capacity for all edges between time slots.
    # Each payment is fed by service flow from any eligible slot.
    m=len(A)-1
    n=len(l)
    links=[(t,j) for j in range(n) for t in range(l[j],d[j])]
    nv=1+m+len(links)
    eq=np.zeros((n,nv))
    lhs=np.zeros((3*m,nv))
    rhs=np.zeros(3*m)
    for t in range(m):
        lhs[t,t+1]=1
        if t: lhs[t,t]=-1
        else: lhs[t,0]=-1
        rhs[t]=A[t+1]-A[t]
        lhs[m+t,t+1]=1
        lhs[m+t,0]=-1
        rhs[2*m+t]=R[t+1]-R[t]
    for i,(t,j) in enumerate(links,m+1):
        eq[j,i]=1
        lhs[t,i]=1
        lhs[2*m+t,i]=1
    ans=linprog(np.r_[1.,np.zeros(nv-1)],A_ub=lhs,b_ub=rhs,A_eq=eq,b_eq=np.ones(n),
                method='highs',options={'primal_feasibility_tolerance':1e-9})
    assert ans.status in (0,2)
    return np.inf if ans.status else ans.fun
tests=[]
for n in (1,2,4,7):
    wrong=0
    err=0
    for _ in range(100):
        l=np.sort(rng.integers(0,10,size=n))
        d=np.sort([rng.integers(j+1,13) for j in l])
        A=np.r_[0,np.cumsum(rng.integers(0,13,12))/16]
        R=A+np.r_[0,np.cumsum(rng.integers(0,18,12))/16]
        est=demand(A,R,l,d)
        exact=network(A,R,l,d)
        if np.isinf(exact):
            assert np.isinf(est)
            wrong+=1
        else:err=max(err,abs(exact-est))
    assert err<1e-8
    tests.append(dict(marks=n,cases=100,infeasible=wrong,max_error=err))
A,R,l,d=np.array([0,0,1.]),np.array([0,.8,1.]),[0],[2]
assert abs(network(A,R,l,d)-.8)<1e-9 and demand(A,R,l,d)==0
save(name+'-checks',tests)
def alarm(x,y,w):
    return (y<.375-w)|(x>.625+w)|(y-x<.375-2*w)
def area(w,err=0.,dead=0.):
    # Enlarge the window by worst jitter on either edge.
    v=max(0.,.375-w-err)
    u=max(.375-2*(w+err),dead)
    return (1-dead)**2-(1-u)**2+2*max(0.,v-u)**2
def integral(w,err,dead):
    # Integrate the vertical section of the union in the ordered time triangle.
    v=.375-w-err
    u=.375-2*(w+err)
    def height(x):
        upper=1. if x>1-v else min(1.,max(v,x+u))
        return 2*max(0.,upper-x-dead)
    return quad(height,0,1,points=sorted(t for t in [1-v,1-dead,v-u,v-dead,1-u] if 0<t<1),
                epsabs=1e-12,epsrel=1e-12)[0]
curve=[]
for w in np.arange(10,41)/100:
    ideal=area(w)
    protected=area(w,.01,.04)
    assert abs(integral(w,.01,.04)-protected)<1e-8
    assert abs(integral(w,0,0)-ideal)<1e-8
    curve.append(dict(half_width=w,ideal=ideal,guaranteed_before_efficiency=protected,
                      protected_after_losses=max(0,.79**2*protected-.015),short_gap_only=.0 if w>=.1875 else 1-(1-.375+2*w)**2))
save(name+'-data',curve)
mesh=[]
for m in [100,200,400,800,1600]:
    t=(np.arange(m)+.5)/m
    x,y=np.meshgrid(t,t)
    # Use a uniform square of ordered, then sorted times with equal-bin mass included.
    hits=alarm(np.minimum(x,y),np.maximum(x,y),.12)
    mesh.append(dict(m=m,uniform_grid=np.mean(hits),absolute_error=abs(np.mean(hits)-area(.12))))
save(name+'-mesh',mesh)
x,y=np.sort(rng.random((524288,2)),axis=1).T
hit=alarm(x,y,.12)
protected=alarm(x,y,.13)&(y-x>.04)
lost=rng.random(len(x))>.79**2
xobs=x+rng.uniform(-.01,.01,len(x))
yobs=y+rng.uniform(-.01,.01,len(x))
obs=alarm(np.minimum(xobs,yobs),np.maximum(xobs,yobs),.12)&(y-x>.04)&~lost
assert np.all(obs[protected&~lost])
for i in range(200):
    knots=np.unique([-.12,0,1.,1.12,x[i]-.12,x[i]+.12,y[i]-.12,y[i]+.12])
    a,b,c,d=np.searchsorted(knots,[x[i]-.12,x[i]+.12,y[i]-.12,y[i]+.12])
    est=network(2*np.clip(knots,0,1),10*(knots+.12),[a,c],[b,d])
    assert (est>1.25)==hit[i]
samp=[]
for n in [4096,32768,524288]:
    samp.append(dict(n=n,ideal_sim=hit[:n].mean(),ideal=area(.12),protected_sim=protected[:n].mean(),
                   protected=area(.12,.01,.04),alarm_with_random_jitter_and_loss=obs[:n].mean()))
save(name+'-samples',samp)
N=240
p0=.015
cut=int(binom.isf(.001,N,p0))+1
p1=.79**2*area(.12,.01,.04)-.015
assert binom.sf(cut-1,N,p0)<=.001<binom.sf(cut-2,N,p0)
trials=[]
for k,p in [('conditional ceiling',p0),('protected alternative',p1),('ideal pair',area(.12)),
            ('77S contrast at new sample size',.03798609)]:
    vals=rng.binomial(N,p,100000)
    trials.append(dict(case=k,p=p,n=N,cut=cut,reject=binom.sf(cut-1,N,p),miss=binom.cdf(cut-1,N,p),
                       sim_reject=np.mean(vals>=cut)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'When the two marks occur matters as much as their separation',(11.7,4.4))
u=np.linspace(0,1,801)
a.fill_between(u,u,1,color=blue,alpha=.11,label='Payments can fit')
a.fill_between(u,u,np.minimum(1,u+.135),color=orange,alpha=.85,label='Close together')
a.fill_between(u,np.minimum(1,u+.135),np.maximum(np.minimum(1,u+.135),np.where(u>.745,1.,.255)),
               color=green,alpha=.95,label='Early or late')
a.scatter([.01,.40],[.24,.63],color=gray,s=23)
a.text(.055,.28,'Too early',fontsize=8)
a.text(.435,.67,'Can fit',fontsize=8)
a.set(xlim=(0,1),ylim=(0,1),xlabel='First mark (μs)',ylabel='Second mark (μs)',title='Store capacity 1.25, surplus may be lost')
a.legend(fontsize=8,loc='lower right')
x=np.array([c['half_width'] for c in curve])
for key,col,label in [('ideal',blue,'Either timing condition'),('short_gap_only',orange,'Short gap alone'),
                      ('guaranteed_before_efficiency',green,'Protected against timing error')]:
    b.plot(1000*x,[100*c[key] for c in curve],color=col,label=label)
b.axvline(120,color=gray,ls=':',lw=1)
b.set(ylim=(-1,46),xlabel='Allowed time on either side of a mark (ns)',ylabel='Percentage of all ideal pair launches',
      title='Allowing longer transfers weakens the test')
b.legend(fontsize=8,loc='upper right')
finish(fig,name)
