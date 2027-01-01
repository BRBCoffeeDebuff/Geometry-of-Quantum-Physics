"""Direct propagation through a three-mode mixer and passive-network stress tests."""
from itertools import product
from math import exp,sqrt,log,ceil,floor
from scipy.stats import poisson,binom
from common import np,save,figure,finish,blue,orange,green,gray

name="passivephase"
rng=np.random.default_rng(82016)
w=np.exp(2j*np.pi/3)
F=w**np.outer(np.arange(3),np.arange(3))/sqrt(3)
assert max(abs(F.conj().T@F-np.eye(3)).ravel())<1.e-14
critical=2*log(2)/3


def rates(mu,ref,phi=0.,eta=1.,dark=0.,use=True):
    # Split off unmatched power into separate monitored modes.
    a,b=(min(mu,ref),)*2 if use else (mu,ref)
    signal=sqrt(a)*w**np.arange(3)
    local=-sqrt(b)*np.exp(1j*phi)*np.ones(3)
    Y=F@np.vstack([signal,local,np.zeros(3)])
    ideal=abs(Y)**2
    assert max(abs(ideal.sum(axis=0)+mu-a+ref-b-mu-ref))<1.e-11
    return eta*ideal+dark


def amounts(Y):
    # Marginal Poisson count tables, multiplied without enumerating
    # impossible Cartesian product tails.
    k=np.arange(120)
    p=poisson.pmf(k[:,None,None],Y)
    assert np.max(poisson.sf(k[-1],Y))<1.e-22
    return np.sqrt(p*np.roll(p,-1,axis=2)).sum(axis=0).prod(axis=0)


def bits(Y):
    masks=np.array(list(product([0,1],repeat=len(Y))))
    probs=np.where(masks[:,:,None]==1,-np.expm1(-Y[None,:,:]),np.exp(-Y[None,:,:])).prod(axis=1)
    assert max(abs(probs.sum(axis=0)-1))<1.e-11
    return masks,probs,np.sqrt(probs*np.roll(probs,-1,axis=1)).sum(axis=0)


def poisson_geom(Y):
    return np.exp(-.5*((np.sqrt(Y)-np.sqrt(np.roll(Y,-1,axis=-1)))**2).sum(axis=-2))


def general(mu):
    k=np.arange(180)
    q=sorted([poisson.pmf(k[k%3==j],mu).sum() for j in range(3)],reverse=True)
    return max(exp(-1.5*mu),q[0]-sqrt(q[1]*q[2]))


rows=[]
for mu,ref in [(0,1),(.25,0),(.03,.03),(.25,.07),(.25,.25),(.25,1.3),
               (critical,critical),(.7,4),(1,1),(2.,2.),(5.,5.),(20.,20.)]:
    Y=rates(mu,ref)
    count=amounts(Y)
    masks,p,click=bits(Y)
    target=exp(-min(mu,ref))
    error=max(np.max(abs(x-target)) for x in [count,click,poisson_geom(Y)])
    assert error<1.e-9,(mu,error)
    hist=[p[masks.sum(axis=1)==i].sum(axis=0).mean() for i in range(4)]
    assert abs(hist[2]-(1-target)**2)<1.e-12
    rows.append(dict(mu=mu,ref=ref,exact=target,counts=count.mean(),onoff=click.mean(),
                     error=error,none=hist[0],single=hist[1],double=hist[2],triple=hist[3],
                     unrestricted=general(mu),separate=exp(-1.5*mu)))
save(name+"-data",rows)

noise,patterns=[],[]
for case,ref,phi,eta,dark in [("ideal",.25,0.,1.,0.),("mismatch",.5,0.,1.,0.),
         ("loss",.25,0.,.9,0.),("baseline",.25,0.,.9,.001),("shift",.25,.2,.9,.001)]:
    Y=rates(.25,ref,phi,eta,dark,False)
    counts=amounts(Y)
    masks,p,click=bits(Y)
    assert np.max(abs(counts-poisson_geom(Y)))<1.e-12 and min(click-counts)>-1.e-12
    noise.append(dict(case=case,ref=ref,phase=phi,efficiency=eta,dark=dark,counts=counts.mean(),
                      onoff=click.mean(),dark_fired=(-np.expm1(-np.diag(Y))).mean(),
                      all_first_two=poisson_geom(Y[:2]).mean()))
    for j in range(3):
        for v,prob in zip(masks,p[:,j]):
            patterns.append(dict(case=case,setting=j,b0=v[0],b1=v[1],b2=v[2],prob=prob))
save(name+"-noise",noise)
save(name+"-patterns",patterns)

randoms=[]
for m in [2,3,5,12]:
    n=6000
    z=rng.normal(size=(n,m,2))+1j*rng.normal(size=(n,m,2))
    U,_=np.linalg.qr(z,mode="reduced")
    for mu,ref in [(.25,.25),(.25,.08),(.5,1.),(3.,2.),(1.,80.)]:
        amplitudes=sqrt(mu)*U[:,:,0,None]*w**np.arange(3)+sqrt(ref)*U[:,:,1,None]
        d=poisson_geom(abs(amplitudes)**2)
        lo=exp(-min(mu,ref))
        avg,worst=d.mean(axis=1),d.max(axis=1)
        assert min(avg-lo)>-1.e-10
        randoms.append(dict(mu=mu,ref=ref,seed=82016,samples=n,ports=m,lower=lo,
                            best_mean=min(avg),best_worst=min(worst)))
save(name+"-random",randoms)

# A uniform relative phase is one latent variable common to the three ports.
sweep=[]
for n in [24,96,384]:
    P=np.mean([bits(rates(.25,.25,phi))[1] for phi in np.arange(n)*2*np.pi/n],axis=0)
    gap=np.ptp(P,axis=1).max()
    assert gap<1.e-12
    sweep.append(dict(grid=n,max_pattern_difference=gap,none=P[0,0],three=P[-1,0]))
save(name+"-reference",sweep)

p0,p1=[v["dark_fired"] for v in noise[-2:]]
cut=(p0+p1)/2
a,b=p0+.0005,p1-.0005
assert a<cut<b
def kl(x,y):
    return x*log(x/y)+(1-x)*log((1-x)/(1-y))


N=ceil(log(100)/min(kl(cut,a),kl(cut,b)))
trials=[]
for row,p in zip(noise[-2:],[a,b]):
    reps=50000
    pval=binom.sf(floor(cut*N),N,p)
    trials.append(dict(case=row["case"],nominal=row["dark_fired"],adverse=p,N=N,cut=cut,
                       reject_at=floor(cut*N)+1,exact_rejection=pval,seed=82016,repeats=reps,
                       sampled_rejection=np.mean(rng.binomial(N,p,size=reps)/N>cut)))
save(name+"-trials",trials)

fig,(u,v)=figure(name,"A fixed interferometer has a stricter limit",(11.2,4.45))
x=np.linspace(0,1.6,251)
u.plot(x,np.exp(-x),color=orange,label="Passive optics, matched reference",lw=2)
u.plot(x,[general(m) for m in x],color=blue,label="Unrestricted meter",lw=2)
u.plot(x,np.exp(-1.5*x),color=green,ls="--",label="One pair at a time")
u.set(xlabel="Mean signal photon number",ylabel="Least mean overlap",title="Three equally spaced phases")
u.legend(loc="upper right",fontsize=8.5)
x=np.linspace(0,.75,181)
v.plot(x,np.exp(-np.minimum(.25,x)),color=blue,label="Match only the available part",lw=2)
v.plot(x,[bits(rates(.25,y,use=False))[2].mean() for y in x],color=orange,
       label="Send all light through the mixer",lw=2)
v.axvline(.25,color=gray,ls=":",lw=1)
v.set(xlabel="Mean reference photon number",ylabel="Mean overlap",title="Signal fixed at one quarter photon")
v.legend(loc="upper right",fontsize=8.6)
finish(fig,name)
