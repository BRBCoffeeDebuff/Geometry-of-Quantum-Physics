"""Conditional overlap from the full click string, a compressed tree and a weight formula."""
from math import sqrt,exp,expm1,pi,log,ceil
from scipy.stats import binom
from common import np,save,figure,finish,blue,orange,green,gray

name="softstart"
seed=82018
rng=np.random.default_rng(seed)
A=1/sqrt(2)
phi=pi/6
phase=np.exp(2j*pi*np.arange(3)/3)
prior=[.05,.25,1.,2.,4.]


def probe(x,a=A,f=phi):
    lam=abs(sqrt(x)*phase-a*np.exp(1j*f))**2
    return np.stack([np.exp(-lam),-np.expm1(-lam)])


def costs(P):
    assert max(abs(P.sum(axis=0)-1))<1.e-9
    return np.sqrt(P*np.roll(P,-1,axis=1)).sum(axis=0)


def floor(mu):
    r=exp(-1.5*mu)
    return r*(4-r)/3


def formula(mu,x,n=None,a=A,f=phi,T=1.,respond=True):
    P=probe(T*x,a,f)
    W=np.sqrt(P*np.roll(P,-1,axis=1))
    M=W.min(axis=1).sum() if respond else W[:,np.argmin(W[0])].sum()
    d=1.5*(mu-x)*T
    r=exp(-d)
    extra=-expm1(-d)*(1. if n is None else exp(d/n))
    return r*(W.sum()+extra*M)/3


def record(mu,x,n,full=False,respond=True,T=1.,a=A,f=phi):
    P=probe(x*T,a,f)
    k=np.arange(1<<n) if full else None
    out=[]
    for y,p in enumerate(P):
        i,j,l=np.argsort(-(p if respond else P[0]))
        d=T*(mu-x)/n
        if full:
            # Propagate the measured tree directly, including clicks after a second hit.
            switched=np.zeros(len(k),dtype=bool)
            Q=np.tile(p,(len(k),1))
            for h in range(n):
                test=np.where(switched,j,i)
                z=d*abs(phase[None,:]-phase[test,None])**2
                bit=((k>>h)&1)>0
                Q*=np.where(bit[:,None],-np.expm1(-z),np.exp(-z))
                switched|=bit
        else:
            # Silence or first click at stage h. After a second click only l
            # has support, so its remaining reports can be combined.
            Q=np.zeros((n+2,3))
            Q[0,i]=1.
            Q[0,[j,l]]=exp(-3*d*n)
            h=np.arange(1,n+1)
            first=np.exp(-3*d*(h-1))*(-expm1(-3*d))
            Q[1:-1,j]=first
            Q[1:-1,l]=first*np.exp(-3*d*(n-h))
            Q[-1,l]=max(0.,np.sum(first*(-np.expm1(-3*d*(n-h)))))
            assert max(abs(Q.sum(axis=0)-1))<1.e-10
            Q*=p
        out.append(Q)
    return np.vstack(out)


checks=[]
for mu in prior:
    x=.01*mu
    for n in [1,2,4,8]:
        for move in [True,False]:
            p=costs(record(mu,x,n,True,move))
            t=costs(record(mu,x,n,False,move))
            result=formula(mu,x,n,respond=move)
            assert max(abs(p-t))<1.e-9 and abs(result-p.mean())<1.e-9
            checks.append(dict(mu=mu,x=x,n=n,respond=int(move),formula=result,
                               full=p.mean(),compressed=t.mean(),max_error=max(abs(p-t))))
save(name+"-checks",checks)

# Leading term. Use finite differences independently for the angular search.
coeff=[]
for mu in prior:
    r=exp(-1.5*mu)
    L=r*(1-r)*sqrt(3)*A*exp(-A*A)/3
    for x in [1.e-4,1.e-6,1.e-8,1.e-10,1.e-12]:
        f=formula(mu,x)
        measured=(floor(mu)-f)/sqrt(x)
        if x==1.e-12:
            assert abs(measured-L)<1.e-6
        coeff.append(dict(mu=mu,x=x,continuation=f,coefficient=L,finite_difference=measured))
save(name+"-slope",coeff)
search=[]
for x in [1.e-4,1.e-7,1.e-10]:
    amps=np.linspace(.05,1.6,311)
    ang=np.linspace(0,pi/3,201)
    u=amps[:,None]*np.exp(1j*ang[None,:])
    lam=abs(sqrt(x)*phase[:,None,None]-u)**2
    q=np.stack([np.exp(-lam),-np.expm1(-lam)])
    W=np.sqrt(q*np.roll(q,1,axis=1))
    r=exp(-1.5*(1.-x))
    objective=r*(W.sum(axis=(0,1))+(1-r)*W.min(axis=1).sum(axis=0))/3
    i,j=np.unravel_index(np.argmin(objective),objective.shape)
    search.append(dict(x=x,mu=1.,A=amps[i],phase=ang[j],best=objective[i,j],
                       number=objective.size,step_A=amps[1]-amps[0],step_phase=ang[1]-ang[0]))
save(name+"-search",search)

rows,finite,controls=[],[],[]
for mu in prior:
    base=floor(mu)
    X=mu*np.geomspace(1.e-8,.9,401)
    scores=np.array([formula(mu,x) for x in X])
    x=X[scores.argmin()]
    rows.extend(dict(mu=mu,x=q,share=q/mu,F=v,exact_only=base,improvement=base-v)
                for q,v in zip(X,scores))
    for label,a,f,move in [("erased and frozen",A,phi,False),("fixed probe",A,phi,True),("exact",sqrt(x),0.,True),
                            ("no reference",0.,0.,True),("frozen",A,phi,False),
                            ("aligned",A,0.,True)]:
        score=floor(mu-x) if label=="erased and frozen" else formula(mu,x,a=a,f=f,respond=move)
        controls.append(dict(mu=mu,x=x,case=label,ref_ratio=a*a/x,F=score,improvement=base-score))
        if label in ("erased and frozen","frozen","no reference","exact"):
            assert score>=base-1.e-11
    for n in [4,16,64,256,1024,4096,16384]:
        s=costs(record(mu,x,n)).mean()
        assert abs(s-formula(mu,x,n))<1.e-9
        finite.append(dict(mu=mu,x=x,n=n,score=s,exact_only=base,improvement=base-s))
    assert s<base
save(name+"-data",rows)
save(name+"-stages",finite)
save(name+"-controls",controls)

budget=[]
for mu,x in [(1.,.01),(.25,.0025)]:
    for n in [64,512]:
        for T in [.90,.97,.99,.999,.9999,1.]:
            s=costs(record(mu,x,n,T=T)).mean()
            assert abs(s-formula(mu,x,n,T=T))<1.e-9
            R=(A*A+T*(mu-x))/(1-T) if T<1 else "limit"
            budget.append(dict(mu=mu,x=x,n=n,T=T,ref=R,score=s,improvement=floor(mu)-s))
save(name+"-budget",budget)

rates=[]
for move in [True,False]:
    z=record(1.,.01,4,True,move)
    rate=z[17::2,0].sum()
    target=probe(.01)[1,0]*(-expm1(-3*.99/4)) if move else 0.
    assert abs(target-rate)<1.e-12
    rates.append(rate)
cut=sum(rates)/2
N=ceil(log(100)/(2*(cut-.002)**2))
trials=[]
for i,(v,bias) in enumerate(zip(rates,[-.002,.002])):
    reps=30000
    trials.append(dict(responsive=int(i==0),rate=v,bias=bias,seed=seed,N=N,repeats=reps,
                       reject_below=cut,exact_rejection=binom.cdf(ceil(N*cut)-1,N,v+bias),
                       simulated_rejection=np.mean(rng.binomial(N,v+bias,size=reps)/N<cut)))
save(name+"-trials",trials)

fig,(a,b)=figure(name,"A small amount of light can improve the next choice",(11.1,4.5))
for mu,col in [(.25,green),(1.,blue),(2.,orange)]:
    zz=[z for z in rows if z["mu"]==mu and z["share"]<.037]
    a.plot([z["share"] for z in zz],[z["improvement"] for z in zz],color=col,label=f"Mean {mu:g}")
a.set(xscale="log",xlim=(1.e-6,.037),ylim=(-.0021,.0022),xlabel="Fraction of energy sent to first reading",
      ylabel="Decrease in overlap",title="Improvement over exact cancellations")
a.axhline(0,color=gray,lw=1,ls=":")
a.legend(loc="upper left",fontsize=9)
for mu,c in [(.25,green),(1.,blue),(2.,orange)]:
    zz=[z for z in finite if z["mu"]==mu and z["n"]>=16]
    b.plot([z["n"] for z in zz],[z["improvement"] for z in zz],".-",color=c,label=f"Mean {mu:g}")
b.set(xscale="log",ylim=(-.0038,.0023),title="How many later slices are needed?",
      xlabel="Number of subsequent equal slices",ylabel="Decrease in overlap")
b.axhline(0,color=gray,ls=":",lw=1)
b.legend(loc="lower right",fontsize=9)
finish(fig,name)
