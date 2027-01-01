"""Physical labels and a fixed hardest detector. Measurements keep all runs."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import minimize_scalar
from scipy.special import logsumexp
from scipy.stats import binom
rng=np.random.default_rng(78003)
name='lastlamp'
C=18/23
floor=C+.007
outcomes=np.array([3.,-4.,0.])
values=np.log1p(.01*(outcomes-floor))
N=220000
limit=np.log(1000.)
def protect(e,n):
    # Adversarial change of up to .001 probability from the best to the worst local score.
    prob=np.array([e/3-.001,.001,1-e/3])
    def bound(k):return k*limit+n*logsumexp(-k*values,b=prob)
    k=minimize_scalar(bound,bounds=(0,2),method='bounded').x
    return min(1.,np.exp(min(bound(0),bound(k)))),k,np.dot(prob,values)*n
def direct_tail(e,n):
    # Independence only for this cross-check of the worst one-coordinate comparison.
    p=.001
    m=np.arange(0,int(binom.isf(1e-14,n,p))+1)
    x=(limit-n*values[2]-m*(values[1]-values[2]))/(values[0]-values[2])
    last=np.ceil(x).astype(int)-1
    return np.dot(binom.pmf(m,n,p),binom.cdf(last,n-m,(e/3-.001)/(1-p)))
powers=[]
for n in [40000,80000,160000,N]:
    for e in [.78,.80,.82,.84,.86]:
        b,k,mean=protect(e,n)
        exact=direct_tail(e,n)
        assert exact<=b+1e-9
        powers.append(dict(trials=n,eff=e,tilt=k,expected_log=mean,miss_bound_one=b,
             power_lower=max(0,1-3*b),binomial_miss_one=exact,power_lower_binomial=max(0,1-3*(exact+1e-13))))
save(name+'-power',powers)
def events(x,t):
    y=x>=t
    hits=y.sum(axis=1)
    return y&(hits==1)[:,None],hits>=2
def summaries(s,d):
    return 3*s.mean(axis=0)-4*d.mean()
# Fresh bases, uniform in each dimension. Use rows shuffled cyclically to
# integrate exactly over the possible identity of the hardest port as a control.
cases=['equal optimal','tiny mismatch on equal light','large fixed mismatch',
       'changing lesser two','ties for hardest','cycling priority','uniform priority']
sizes=[4096,32768,262144]
totals=np.zeros((len(cases),5),int)
mesh=[]
for step in range(64):
    n=4096
    z=rng.normal(size=(n,3,3))+1j*rng.normal(size=(n,3,3))
    mats=np.abs(np.linalg.qr(z)[0])**2
    pure=mats[:,:,0]*23/11
    almost=mats@np.ones(3)
    varied=np.einsum('nij,nj->ni',mats,rng.uniform(0,2,(n,3)))
    weak=rng.uniform(.1,.99,(n,2))
    hard=np.column_stack([weak,np.ones(n)])
    cycle=np.arange(step*n,(step+1)*n)%3
    which=rng.integers(0,3,n)
    for j,(x,t) in enumerate([
        (pure,[1.,1.,1.]),(almost,[.99999,1.00001,1.00001]),(pure,[.30,.76,1.]),
        (varied,hard),(pure,[.72,1.,1.]),
        (almost,np.where(np.eye(3)[cycle]>0,.99999,1.00001)),
        (almost,np.where(np.eye(3)[which]>0,.99999,1.00001))]):
        s,d=events(x,t)
        if j<5:
            s0,d0=events(x,np.max(t,axis=-1,keepdims=True))
            assert np.all(~s[:,2]|s0[:,2]) and np.all(~d0|d)
        totals[j,:3]+=s.sum(axis=0)
        totals[j,3]+=d.sum()
        totals[j,4]+=sum(~s.any(axis=1)&~d)
        if (step+1)*n in sizes:
            m=(step+1)*n
            p=totals[j,:3]/m
            multiple,zero=totals[j,3:]/m
            mesh.append(dict(case=cases[j],launches=m,only_A=p[0],only_B=p[1],only_C=p[2],
                multiple=multiple,blank=zero,pooled=p.sum()-4*multiple,
                hardest_test=3*p.min()-4*multiple))
save(name+'-data',mesh)
# Deterministic marginal check of the physical ordering on a triangular mesh of intensities.
hold=[]
for g in [40,80,160,320]:
    i,j=np.triu_indices(g)
    x=np.column_stack([i+1/3,j-i+1/3,g-j-2/3])/g*23/11
    x=np.vstack([x,np.roll(x,1,axis=1),np.roll(x,2,axis=1)])
    s0,d0=events(x,1.)
    maximum=-10.
    for sep in np.linspace(0,.9,21):
        s,d=events(x,[1-sep,1-sep/2,1])
        maximum=max(maximum,summaries(s,d)[2])
        assert np.all(~s[:,2]|s0[:,2]) and np.all(~d0|d)
    hold.append(dict(steps=g,points=len(x),largest_hardest_score=maximum,
                  limit=C,abs_error=abs(C-maximum)))
save(name+'-mesh',hold)
def batch(p,n,rounds):
    # p lists the three sole probabilities and the multiple probability.
    counts=rng.multinomial(n,[*p,max(0.,1-sum(p))],size=rounds)
    single=counts[:,:3]
    many=counts[:,3,None]
    logs=single*values[0]+many*values[1]+(n-single-many)*values[2]
    return (logs>=limit).all(axis=1).mean(),(logs[:,0]<limit).mean()
trials=[]
for case,p in [('threshold optimum',[142/529]*3+[3/529]),
               ('equal reference',[.82/3]*3+[0]),
               ('harm to A',[.82/3-.001,.82/3,.82/3,.001]),
               ('unequal reference',[.72/3,.87/3,.87/3,0]),
               ('random easiest',[1/3]*3+[0]),
               ('static mismatch',[1.,0,0,0])]:
    rate,miss=batch(p,N,100000)
    trials.append(dict(case=case,n=N,log_cut=limit,observed_rejection=rate,
          miss_A=miss,expectation_min=3*min(p[:3])-4*p[3]))
save(name+'-trials',trials)
# Broken fixed-order premise, exact reproduction of all coarse labels at .82.
z=rng.random(262144)<.82
k=rng.integers(0,3,len(z))
T=np.where(np.eye(3)[k]>0,.99999,1.00001)
s,d=events(np.tile(z[:,None],(1,3)),T)
assert not d.any() and np.array_equal(s.any(axis=1),z)
save(name+'-controls',[dict(n=len(s),blank=np.mean(~z),multiple=np.mean(d),only_A=s[:,0].mean(),
                            only_B=s[:,1].mean(),only_C=s[:,2].mean(),target=.82/3)])
fig,(a,b)=figure(name,'Which physical counter fired matters when the thresholds differ',(11.6,4.21))
labels=['Equal at\noptimum','One easy\ncounter','Priority\nchanges','Photon at\n82%']
p=[np.array([142/529]*3),np.array([1.,0,0]),np.ones(3)/3,np.ones(3)*.82/3]
for j,col in enumerate([blue,green,orange]):
    a.bar(np.arange(4)+(j-1)*.23,[100*r[j] for r in p],.22,label=f'Only {"ABC"[j]}',color=col)
a.set(xticks=np.arange(4),xticklabels=labels,ylabel='Sole reports per 100 launches',ylim=(0,110),
      title='One easy counter can hide in pooled counts')
a.legend(loc='upper right',fontsize=8)
g=np.linspace(.77,.87,151)
y=[max(0.,1-3*protect(e,N)[0]) for e in g]
b.plot(100*g,100*np.array(y),color=blue,label='Conservative power bound')
b.axvline(82,ls=':',lw=1,color=gray)
b.axhline(95,ls=':',lw=1,color=gray)
b.scatter([82],[100*max(0.,1-3*protect(.82,N)[0])],color=green,zorder=3)
b.set(xlim=(77,87),ylim=(-3,104),xlabel='Lowest photon reporting efficiency (%)',ylabel='Lower bound on rejection probability (%)',
      title='All three receivers must pass the test')
b.text(82.35,36,'220,000 launches',fontsize=9)
finish(fig,name)
