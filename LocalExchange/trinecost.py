"""A fixed measurement for three pure phase settings. Independent linear programming."""
from math import pi,sqrt,log,ceil
from scipy.optimize import linprog
from common import np,save,figure,finish,blue,orange,green,gray
name="trinecost"
seed=82013
rng=np.random.default_rng(seed)
w=np.exp(2j*pi/3)
pstar=.5*(1-1/sqrt(6))


def waves(p):
    return np.vstack([np.full(3,sqrt(1-p)),sqrt(p)*w**np.arange(3)])


def meter(p):
    s=sqrt(p/(1-p))
    return np.vstack([[sqrt(max(0.,1-s*s)),0.],
                      np.column_stack([np.full(3,s),-w**(-np.arange(3))])/sqrt(3)])


def costs(rows,p):
    probs=abs(rows@waves(p))**2
    return np.sqrt(probs*np.roll(probs,-1,axis=1)).sum(axis=0)


def complete(rows):
    return np.max(abs(rows.conj().T@rows-np.eye(2)))


def separate(p):
    psi=waves(p)
    out=[]
    for i in range(3):
        a,b=psi[:,i]
        U=np.array([[a.conjugate(),b.conjugate()],[-b,a]])
        out.append(costs(U,p)[i])
    return max(out)


def optimize(p,n):
    # Uniform longitude and midpoint height, plus both poles. Offset avoids
    # building the phase-matched design into the candidate set.
    phi=2*pi*(np.arange(2*n)+.347)/(2*n)
    z=(np.arange(n)+.5)/n
    rows=np.column_stack([np.repeat(np.sqrt(1-z),2*n),
                          (np.sqrt(z[:,None])*np.exp(1j*phi)).ravel()])
    rows=np.vstack([rows,np.eye(2)])
    A,B=rows.T
    M=np.vstack([abs(A)**2,abs(B)**2,(A.conj()*B).real,(A.conj()*B).imag])
    rhs=[1,1,0,0]
    v=abs(rows@waves(p))
    score=(v*np.roll(v,-1,axis=1)).T
    pars=dict(method="highs",options={"primal_feasibility_tolerance":1.e-10,
                                       "dual_feasibility_tolerance":1.e-10})
    r=linprog(score.mean(axis=0),A_eq=M,b_eq=rhs,**pars)
    assert r.success
    q=linprog(np.r_[np.zeros(len(rows)),1.], A_eq=np.column_stack([M,np.zeros(4)]), b_eq=rhs,
              A_ub=np.column_stack([score,-np.ones(3)]),b_ub=np.zeros(3),**pars)
    assert q.success
    e=max(complete(np.sqrt(np.maximum(a,0))[:,None]*rows) for a in (r.x,q.x[:-1]))
    assert e<1.e-8
    return dict(p=p,n=n,directions=len(rows),average=r.fun,worst=q.fun,error=e,
                excess_average=r.fun-(1-p),excess_worst=q.fun-(1-p))


summary,grids,randoms=[],[],[]
for p in sorted(set(np.linspace(0,.5,101))|{pstar}):
    rows=meter(p)
    assert complete(rows)<1.e-12
    u=costs(rows,p)
    s=separate(p)
    r=abs(np.vdot(waves(p)[:,0],waves(p)[:,1]))
    assert abs(s-r)<1.e-10 and max(abs(u-(1-p)))<1.e-12
    skip=np.nan if p==0 else costs(rows[1:]/sqrt(2*p),p).mean()
    summary.append(dict(p=p,overlap=r,separate=s,average=u.mean(),worst=u.max(),
                        gap=u.max()-r,postselected=skip if p>0 else "undefined",kept=2*p))
save(name+"-data",summary)

for p in [.07,.17,.25,pstar,.41,.5]:
    for k in [12,30,90,180]:
        v=optimize(p,k)
        assert min(v["excess_average"],v["excess_worst"])>-1.e-8
        if k==180:
            assert v["excess_worst"]<.01
        grids.append(v)
    for k in [2,3,4,8]:
        z=rng.normal(size=(3000,k,2))+1j*rng.normal(size=(3000,k,2))
        q,_=np.linalg.qr(z,mode="reduced")
        a=abs(q@waves(p))
        f=(a*np.roll(a,-1,axis=2)).sum(axis=1)
        assert f.mean(axis=1).min()>1-p-1.e-10
        randoms.append(dict(p=p,outputs=k,samples=len(q),seed=seed,
                            best_average=f.mean(axis=1).min(),best_worst=f.max(axis=1).min()))
save(name+"-grid",grids)
save(name+"-random",randoms)

p=.25
d=.002
bias=.002
target=sqrt(1-3*p*(1-p))+d
v=abs(meter(p)@waves(p))**2
bound=(1-p-target)/4-bias
N=ceil(log(9/.01)/(2*bound**2))+1
eps=sqrt(log(9/.01)/(2*N))
assert 1-p-4*(eps+bias)>target
trials=[]
for case in ["designed","one pair only","biased"]:
    u=(v if case!="one pair only" else
       abs(np.array([[sqrt(.75),.5],[-.5,sqrt(.75)],[0,0],[0,0]])@waves(p))**2).copy()
    if case=="biased":
        for j in range(3):
            u[:,j]-=bias/3
            u[j+1,j]+=4*bias/3
    reps=20000
    obs=np.stack([rng.multinomial(N,c,size=reps)/N for c in u.T],axis=2)
    # Use only the nine declared positive cells. The other counts still enter N.
    lower=np.maximum(0,obs-bias-eps)
    lower[:,np.arange(1,4),np.arange(3)]=0
    contrasts=np.sqrt(lower*np.roll(lower,-1,axis=2)).sum(axis=1)
    trials.append(dict(case=case,per_setting=N,seed=seed,repeats=reps,bias=bias,eps=eps,
                       threshold=target,any_pair=np.mean(contrasts.max(axis=1)>target),
                       all_pairs=np.mean(contrasts.min(axis=1)>target),
                       mean_min=np.mean(contrasts.min(axis=1))))
save(name+"-trials",trials)

fig,(a,b)=figure(name,"One fixed meter for three phase directions",(11.1,4.45))
for key,label,c in [("average","Best common meter",blue),("overlap","Choose each pair separately",green)]:
    a.plot([r["p"] for r in summary],[r[key] for r in summary],label=label,color=c,lw=2)
for n,m in [(12,"+"),(180,"o")]:
    z=[r for r in grids if r["n"]==n]
    a.scatter([r["p"] for r in z],[r["worst"] for r in z],marker=m,color=orange,
              s=24,label=f"Grid search with {z[0]['directions']:,} directions",zorder=4)
a.set(xlabel="Smaller mode share",ylabel="Smallest achievable overlap",
      title="One meter or three separately tuned meters")
a.legend(loc="lower left",fontsize=8.5)
b.plot([r["p"] for r in summary],[r["gap"] for r in summary],color=orange,lw=2)
b.axvline(pstar,color=gray,ls=":",lw=1.)
b.set(xlabel="Smaller mode share",ylabel="Unavoidable added overlap",ylim=(-.004,.112),
      title="The loss vanishes at both ends")
b.annotate("Largest gap at 0.296",xy=(pstar,.09175),xytext=(.165,.032),
           arrowprops=dict(arrowstyle="->",color=gray))
finish(fig,name)
