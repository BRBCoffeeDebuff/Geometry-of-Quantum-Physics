"""Compare a filtered wave mean against enumerated histories and routed trials."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product

name='oneenergymean'
x=np.array([1.,2.,3.])
mu=np.array([.45,.4,.15])
rng=np.random.default_rng(8324)

def device(a,t):
    return abs((1+a*np.exp(-1j*x*t))/(1+abs(a)))**2

def wave(n,p):
    return (mu@p)**n, n*((mu*x)@p)/(mu@p)

def prediction(p,atoms,weights):
    h=atoms@x
    accept=weights*np.exp(atoms@np.log(p))
    return accept.sum(), (accept@h)/accept.sum()

atoms=np.eye(3)
fraction=atoms.copy()
fraction[1]=[.5,0,.5]
def enumerate_paths(n):
    colors=np.array(list(product(range(3),repeat=n)))
    return atoms[colors].sum(axis=1),mu[colors].prod(axis=1)

tol=np.sqrt(2*np.log(200)/100000)+.003
p=1-(1-np.cos(x*np.pi))*4/9
primary=wave(1,p)[1]
assert max(abs(p-device(.5,np.pi)))<1.e-14
data,trials,depth=[],[],[]
for t in np.linspace(0,2*np.pi,161):
    q=device(.5,t)
    c,e=prediction(q,atoms,mu)
    h,f=prediction(q,fraction,mu)
    data.append(dict(t=t,p=c,mean=e,split_p=h,split_mean=f,split_score=h*(f-e)))
for t in np.linspace(0,6,61):
    q=np.exp(-t*x)
    c,e=prediction(q,atoms,mu)
    h,f=prediction(q,fraction,mu)
    assert max(abs(c-h),abs(e-f))<1e-10
    depth.append(dict(depth=t,p=c,mean=e,split_p=h,split_mean=f))

routes=[]
for n in (1,3,5):
    labels,w=enumerate_paths(n)
    for key,stages in [('single',[(.5,np.pi)]),('mix',[(.33,.8),(-.29,2.3),(.21,.2)])]:
        q=np.prod([device(a,t) for a,t in stages],axis=0)
        c,e=prediction(q,labels,w)
        pc,pe=wave(n,q)
        assert max(abs(pc-c),abs(pe-e))<1e-10
        N=200000
        colors=rng.choice(3,size=(N,n),p=mu)
        pass_mask=np.ones((N,n),dtype=bool)
        for a,t in stages:
            prob=(1+a*a+2*a*np.cos(t*x[colors]))/(1+abs(a))**2
            pass_mask&=(rng.random((N,n))<prob)
        yes=pass_mask.all(axis=1)
        h=x[colors].sum(axis=1)
        score=yes*(h-pe)
        se=np.sqrt(((w*np.exp(labels@np.log(q)))@(labels@x-pe)**2)/N)
        assert abs(yes.mean()-c)<6*np.sqrt(c*(1-c)/N)
        assert abs(score.mean())<6*se
        routes.append(dict(n=n,setting=key,prob=c,mean=e,prob_wave=pc,mean_wave=pe,
            trials=N,successes=yes.sum(),routed_mean=h[yes].mean(),score=score.mean(),se=se))

for label,shapes,weights,false in [
    ('one',atoms,mu,0),('split',fraction,mu,0),('smeared',.7*atoms+.3*mu,mu,0),
    ('variable',np.vstack((.5*atoms,1.5*atoms)),np.tile(.5*mu,2),0),
    ('false_blank',atoms,mu,.15),('loss',atoms,mu,.03)]:
    survival=np.exp(shapes@np.log(p))
    # On a false blank in this one-excitation control the transmitted reading is empty.
    # Clip to the lower endpoint of the stated energy range for a bounded score.
    h=np.clip(shapes@x,1,3)
    z=np.r_[h-primary,1-primary,0]
    prob=np.r_[weights*survival,false*(1-weights@survival),(1-false)*(1-weights@survival)]
    score=prob@z
    std=np.sqrt(prob@z**2-score**2)
    N=100000
    counts=rng.multinomial(N,prob)
    actual=counts@z/N
    assert abs(actual-score)<6*std/np.sqrt(N)
    gap=max(abs(score)-.003-tol,0)
    power=1-np.exp(-N*gap**2/2)
    trials.append(dict(test=label,false_blank=false,trials=N,kept=N-counts[-1],ideal_mean=(weights*survival)@(shapes@x)/(weights@survival),
        expected_clipped_score=score,se=std/np.sqrt(N),sample_score=actual,cut=tol,
        rejected=int(abs(actual)>tol),power_floor=power))
# Same calibrated spectrum and same full histogram after coarse graining by energy.
labels,w=enumerate_paths(2)
replacement=labels.copy()
for h in np.unique(labels@x):
    m=(labels@x==h)
    replacement[m]=(w[m]@labels[m])/sum(w[m])
assert max(abs(w@replacement-2*mu))<1e-12
extra=[]
for key,q in [('depth',np.exp(-.7*x)),('delay',p),('neutral',.4+0*x)]:
    prob,mean=prediction(q,labels,w)
    other,fake=prediction(q,replacement,w)
    assert key=='delay' or abs(mean-fake)<1e-10
    extra.append(dict(test=key,true_p=prob,true_mean=mean,collapsed_p=other,
        collapsed_mean=fake,center_action=replacement[2,1]))
assert abs(extra[1]['true_mean']-extra[1]['collapsed_mean'])>.05
save(name+'-data',data)
save(name+'-trials',trials)
save(name+'-depth',depth)
save(name+'-routes',routes)
save(name+'-pair',extra)
fig,(a,b)=figure(name,'The same energy can hide different colors',(10.6,4.15))
for ax,rows,key,title in [(a,depth,'depth','Damp higher frequencies'),(b,data,'t','Recombine two delayed paths')]:
    t=[r[key] for r in rows]
    ax.plot(t,[r['mean'] for r in rows],label='One whole unit',lw=3,color=blue)
    ax.plot(t,[r['split_mean'] for r in rows],'--',label='Middle energy split in two',lw=2,color=orange)
    ax.set(xlabel='Damping depth' if ax==a else 'Delay in reference units',title=title,
           ylabel='Mean energy on accepted trials')
    ax.legend(fontsize=9,loc='lower left' if ax==a else 'upper left')
b.axvline(np.pi,ls=':',color=gray)
b.set_ylim(1.22,2.29)
finish(fig,name)
print(routes[-1],trials[:2],extra)
