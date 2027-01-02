"""Ternary exact cancellations. Full records, independent policy recursion, optimal slicing."""
from functools import lru_cache
from math import exp,sqrt,ceil,log,log1p,expm1
from scipy.optimize import brentq,minimize
from scipy.stats import binom
from common import np,save,figure,finish,blue,orange,green,gray
name="firsthit"
seed=82017
rng=np.random.default_rng(seed)


def partition(mu,n):
    target=1.5*mu
    def total(x,emit=False):
        T=0.
        out=[]
        for _ in range(n):
            out.append(x)
            T+=x
            if not emit and T>target+1.:
                break
            x=log1p(.5*expm1(2*x))
        return out if emit else T-target
    y=brentq(total,0.,target/n if n>1 else target+1.,xtol=1.e-16)
    d=np.array(total(y,True))/1.5
    assert abs(d.sum()-mu)<1.e-10
    return d*mu/d.sum()


def exact(d):
    t=np.r_[1.,np.exp(-1.5*np.cumsum(d))]
    r=t[-1]
    return (4*r-r*r+r*(np.diff(t)**2/t[1:]).sum())/3


def records(d,offset=0,eta=1.,dark=0.,frozen=False):
    # Every row is a temporal click string in binary order.
    keys=np.arange(1<<len(d))
    alpha=np.exp(2j*np.pi*np.arange(3)/3)
    prob=np.ones((len(keys),3))
    switched=np.zeros(len(keys),dtype=bool)
    for j,amount in enumerate(d):
        choice=(offset+switched.astype(int))%3
        rate=eta*amount*abs(alpha[None,:]-alpha[choice,None])**2+dark
        bit=((keys>>(len(d)-1-j))&1)>0
        prob*=np.where(bit[:,None],-np.expm1(-rate),np.exp(-rate))
        if not frozen:
            switched|=bit
    assert max(abs(prob.sum(axis=0)-1.))<1.e-10
    return prob


def costs(p):
    return np.sqrt(p*np.roll(p,-1,axis=1)).sum(axis=0)


def optimize_grid(mu,n,m):
    # Each surviving input has probability = common factor times rho**k,
    # k its accumulated uncancelled dose in integer units. -1 means excluded.
    base=exp(-3*mu/m)
    off=[base**k for k in range(m+1)]
    @lru_cache(None)
    def best(state,depth,left):
        if state[1]<0:
            return 0.
        if depth==0 or left==0:
            return sum(sqrt(off[state[i]]*off[state[j]]) for i,j in [(0,1),(1,2),(0,2)]
                       if min(state[i],state[j])>=0)
        answer=10.
        for use in (range(1,left+1) if depth>1 else [left]):
            for target in set(state):
                j=state.index(target)
                no=tuple(sorted((a if i==j or a<0 else a+use for i,a in enumerate(state))))
                yes=tuple(sorted((-1 if i==j else a for i,a in enumerate(state))))
                score=best(no,depth-1,left-use)+(1-off[use])*best(yes,depth-1,left-use)
                answer=min(score,answer)
        return answer
    val=best((0,0,0),n,m)/3
    return val,best.cache_info().currsize


def direct_opt(mu,n):
    # Optimize complete record probabilities, without using the recurrence.
    def soft(x):
        t=np.exp(np.r_[x,0.])
        return mu*t/t.sum()
    def objective(x):
        return costs(records(soft(x))).mean()
    fit=minimize(objective,np.zeros(n-1),method="BFGS",tol=1.e-10)
    return fit.fun,soft(fit.x)


rows,checks,stages=[],[],[]
for mu in [.05,.25,.5,1.,2.,4.]:
    r=exp(-1.5*mu)
    floor=(4*r-r*r)/3
    for n in [1,2,3,4,6,8,12,16,32,64,128,256,512]:
        sizes=partition(mu,n)
        f=exact(sizes)
        uniform=exact(np.ones(n)*mu/n)
        assert floor-1.e-10<=f<=uniform+1.e-10
        rows.append(dict(mu=mu,steps=n,optimized=f,uniform=uniform,continuum=floor,
                         fixed=exp(-mu),single_pair=r,penalty=f-floor,
                         scaled_penalty=n*(f-floor),asymptote=4*r*(1-sqrt(r))**2/3))
        if n in [2,4,8]:
            for i,d in enumerate(sizes):
                stages.append(dict(mu=mu,n=n,index=i+1,amount=d,fraction=d/mu))
        if n<=12:
            p=[records(sizes,offset=k) for k in range(3)]
            direct=costs(p[0])
            recorded=costs(np.vstack(p)/3)
            forgotten=costs(sum(p)/3)
            assert max(abs(recorded-f))<1.e-9 and abs(direct.mean()-f)<1.e-9
            assert min(forgotten)>=f-1.e-10
            v=distance=""
            if n in [2,3,4,6,8]:
                v,ds=direct_opt(mu,n)
                distance=max(abs(ds-sizes))
                assert abs(v-f)<1.e-8
            checks.append(dict(mu=mu,n=n,pair01=direct[0],pair12=direct[1],pair20=direct[2],
                               switched=recorded.mean(),forgotten=forgotten.mean(),
                               frozen=costs(records(sizes,frozen=True)).mean(),analytic=f,
                               search=v,slice_error=distance))
save(name+"-data",rows)
save(name+"-stages",stages)
save(name+"-checks",checks)

tests=[]
for mu in [.25,1.,2.]:
    for n in [2,3,4]:
        f=exact(partition(mu,n))
        for m in [8,16,32,64,96]+([512] if n==2 else []):
            score,nodes=optimize_grid(mu,n,m)
            assert score+1.e-10>=f
            tests.append(dict(mu=mu,n=n,units=m,nodes=nodes,best=score,analytic=f,excess=score-f))
save(name+"-grid",tests)

d=partition(1.,4)
patterns=[]
rates=[]
for stuck in [False,True]:
    P=records(d,eta=.9,dark=.001,frozen=stuck)
    for x,row in enumerate(P):
        patterns.append(dict(frozen=int(stuck),bits=format(x,'04b'),p0=row[0],p1=row[1],p2=row[2]))
    rates.append(sum(row[1] for x,row in enumerate(P) if x.bit_count()>=2))
save(name+"-patterns",patterns)
cut=sum(rates)/2
N=ceil(log(100)/(2*((rates[1]-rates[0])/2-.005)**2))
trials=[]
for i,(rate,bias) in enumerate(zip(rates,[.005,-.005])):
    reps=30000
    trials.append(dict(frozen=i,nominal=rate,bias=bias,N=N,cut=cut,seed=seed,repeats=reps,
                       reject_at=int(N*cut)+1,exact_rejection=binom.sf(int(N*cut),N,rate+bias),
                       rejection=np.mean(rng.binomial(N,rate+bias,size=reps)/N>cut)))
save(name+"-trials",trials)

fig,(a,b)=figure(name,"What the first click can change",(11.,4.35))
z=[v for v in rows if v["mu"]==1 and v["steps"]<=64]
for key,l,c in [("uniform","Equal slices",orange),("optimized","Optimized slices",blue)]:
    a.plot([v["steps"] for v in z],[v[key] for v in z],"o-",ms=4,label=l,color=c)
a.axhline(z[0]["fixed"],color=gray,ls="--",label="Best fixed passive meter")
a.axhline(z[0]["continuum"],color=green,ls=":",label="Fine-slice limit")
a.set(xscale="log",xticks=[1,2,4,8,16,32,64],xticklabels=[1,2,4,8,16,32,64],
      xlabel="Number of slices",ylabel="Mean overlap",title="One mean photon per pulse")
a.legend(fontsize=8.5)
for j,(mu,c) in enumerate([(.25,green),(1.,blue),(2.,orange)]):
    a0=partition(mu,8)/mu
    b.bar(np.arange(1,9)+(j-1)*.26,a0,.24,color=c,label=f"Mean {mu:g}")
b.set(xticks=np.arange(1,9),xlabel="Slice in time order",ylabel="Share of pulse energy",
      title="Later slices should carry more light")
b.legend(fontsize=9)
finish(fig,name)
