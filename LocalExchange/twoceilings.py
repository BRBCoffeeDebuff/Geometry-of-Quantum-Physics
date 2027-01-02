"""Two ideal-data regions from a splitter, with an uncalibrated label."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog,brentq
from scipy.stats import poisson,binom
from scipy.linalg import expm
name='twoceilings'
xs=(.25,.1,.5,2/3)
y=.90


def target(x,z,t):
    g=lambda q:(1-x)/(1-x*q)
    u=g(1-z)
    v=g((1-z)*(1-y))
    points=[(u,v/u),(1-u,(g(1-y)-v)/(1-u))]
    return points,1/(1+t*(1+x)/(1-x))


def high(r,a,t,law):
    if law=='coherent':
        return [(-np.log(r)/a,1.)]
    k=int(np.floor(np.log(r)/np.log1p(-a)))
    frac=np.clip((1-r/(1-a)**k)/a,0,1)
    return [(k,1-frac),(k+1,frac)]


def nohit(kind,mu,t):
    return (1-t)**mu if kind=='number' else np.exp(-t*mu)


def top(points,a,t,kind):
    return sum(u*w*nohit(kind,n,t) for u,r in points for n,w in high(r,a,t,kind))


def ceilings(x,z,t):
    a=y*x/(1+x)
    points,Q=target(x,z,t)
    co=top(points,a,t,'coherent')
    jo=top(points,a,t,'number')
    relaxed=sum(u*r**(np.log1p(-t)/np.log1p(-a)) for u,r in points)
    assert co<jo+1.e-11 and jo<=relaxed+1.e-11
    return dict(x=x,signal=z,tap=t,first_weight=points[0][0],r0=points[0][1],
                r1=points[1][1],Q=Q,coherent=co,compatible=jo,relaxed=relaxed,
                above_separable=Q-co,above_joint=Q-jo,above_relaxed=Q-relaxed)


def simulate(x,z,t,kind):
    # Interpolate between the upper solutions and two-point lower
    # approximations holding both direct probabilities fixed.
    a=y*x/(1+x)
    points,Q=target(x,z,t)
    H=top(points,a,t,kind)
    assert H>Q
    low=[]
    for u,r in points:
        N=80
        w=(1-r)/(1-nohit(kind,N,a))
        assert w<=1
        low.append([(0,1-w),(N,w)])
    L=sum(u*w*nohit(kind,n,t) for (u,r),arr in zip(points,low) for n,w in arr)
    mix=(Q-L)/(H-L)
    assert 0<mix<1
    rows=[]
    for i,(u,r) in enumerate(points):
        for law,arr,frac in [('upper',high(r,a,t,kind),mix),('lower',low[i],1-mix)]:
            for n,w in arr:
                rows.append(dict(x=x,signal=z,tap=t,model=kind,label=i,
                                 endpoint=law,bright=n,prob=u*w*frac))
    # Compute the actual reference no-count effect by summing over
    # the auxiliary Poisson law and explicit splitter amplitudes.
    cutoff=220
    k=np.arange(cutoff+1)
    ref=(1-x/(1+x)*y)**k
    for j in (0,1,2,5,10,32,80):
        l=np.arange(1,j+1)
        off=np.diag(np.sqrt(l*(j+1-l)),-1)
        col=expm(np.arctan(np.sqrt(x))*(off-off.T))[:,0]
        test=col**2@(1-y)**np.arange(j+1)
        assert abs(test-ref[j])<1e-10
    obs=np.zeros((2,3))
    for v in rows:
        n=v["bright"]
        p=poisson.pmf(k,n) if kind=='coherent' else (k==n)*1.
        obs[v["label"]]+=v["prob"]*np.array([p.sum(),p@ref,p@(1-t)**k])
    assert abs(obs[:,2].sum()-Q)<1e-10
    for (u,r),v in zip(points,obs):
        assert max(abs(v[0]-u),abs(v[1]-u*r))<1.e-10
    return rows


samples,lp,roots,construct=[],[],[],[]
for x in xs:
    a=x/(1+x)*y
    match=1-np.sqrt(1-a)
    for t in (match,a/2,a/4,.75*a):
        for tag in ('above_separable','above_joint','above_relaxed'):
            f=lambda z: ceilings(x,z,t)[tag]
            if f(.00001)*f(1)<0:
                zero=brentq(f,.00001,1)
                assert abs(f(zero))<1e-10
                roots.append(dict(x=x,tap=t,curve=tag,signal=zero))
        for z in (.05,.10,.14,.18,.4,.9):
            row=ceilings(x,z,t)
            samples.append(row)
            points,Q=target(x,z,t)
            for m in (6,20,80):
                k=np.arange(m+1)
                A=np.stack([np.ones_like(k),(1-a)**k])
                vals=np.array([0.,0.])
                for u,r in points:
                    for j,sign in enumerate([1,-1]):
                        c=linprog(sign*(1-t)**k,A_eq=A,b_eq=[u,u*r],bounds=(0,None),
                                  method="highs",options={"primal_feasibility_tolerance":1e-9,
                                                          "dual_feasibility_tolerance":1e-9})
                        if not c.success:
                            vals[:]=np.nan
                            break
                        vals[j]+=sign*c.fun
                if m==80:
                    assert abs(row['compatible']-vals[1])<1.e-8
                lp.append(dict(x=x,tap=t,signal=z,last=m,
                            status='tail_missing' if np.isnan(vals[1]) else 'ok',
                            high=vals[1] if np.isfinite(vals[1]) else '',
                            analytic=row['compatible'],low=vals[0] if np.isfinite(vals[0]) else '',
                            infimum=sum(u*r for u,r in points)))
    if x==.25:
        for t in (match,a/2):
            for z,kind in [(.05,'coherent'),(.14,'number')]:
                construct.extend(simulate(x,z,t,kind))
save(name+'-data',samples)
save(name+'-roots',roots)
save(name+'-lp',lp)
save(name+'-models',construct)
x=.25
a=.18
t=1-np.sqrt(1-a)
trials=[]
for z in (.05,.14,.18,.90):
    row=ceilings(x,z,t)
    diff=row['above_separable']
    # Scale for resolving a fixed probability alone, if the other
    # probabilities were exact. No finite-darkness claim here.
    trials.append(dict(signal=z,Q=row["Q"],excess=diff,
                  fixed_ceiling_trials_half_gap=int(np.ceil(2*np.log(100)/diff**2)) if diff>0 else ''))
save(name+'-trials',trials)
fig,(p,q)=figure(name,'Same records, two different limits',(10.6,4.2))
u=np.linspace(.002,1,500)
k=np.arange(27)
p.plot(u,u**(t/a),c=orange,label='Separable source')
p.plot((1-a)**k,(1-t)**k,c=blue,marker='o',ms=3.3,label='Common label and beam')
p.plot(u,u,c=gray,ls=':',label='Lower limit')
p.set(xlabel='Reference silence in a labelled group',ylabel='Possible silence at the tap',
      title='One group with perfect cancellation',xlim=(0,1.01),ylim=(0,1.02))
p.legend(fontsize=8.6)
z=np.linspace(.01,.25,301)
rows=[ceilings(x,v,t) for v in z]
for key,c,label in [('coherent',orange,'Separable'),('compatible',blue,'Common record'),('relaxed',gray,'Smooth bound')]:
    q.plot(z,[100*(r[key]-r['Q']) for r in rows],c=c,label=label,ls='--' if key=='relaxed' else '-')
q.axhline(0,c=green,lw=1.6)
for v in (.05,.14,.18):
    q.axvline(v,c=gray,ls=':',lw=.9)
q.set(xlabel='Signal efficiency in the example',ylabel='Ceiling minus prediction (percentage points)',
      title='Negative values rule out a model')
q.legend(fontsize=8)
for ax in p,q:
    ax.grid(alpha=.2)
finish(fig,name)
