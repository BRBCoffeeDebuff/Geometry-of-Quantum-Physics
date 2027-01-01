"""Three potential launch times with shared randomness and a delayed veto."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog, minimize_scalar, brentq
from itertools import combinations_with_replacement

name='stopdelay'
rng=np.random.default_rng(74018)


def law(mode):
    if mode=='rotation':
        return (lambda x: 1-np.cos(np.pi*np.clip(x,0,1)/2)**4,
                lambda y: 2/np.pi*np.arccos((1-y)**.25))
    if mode=='uniform':
        return (lambda x: np.clip(x,0,1),lambda y:y)
    return (lambda x: np.clip(x,0,1)**2,lambda y:np.sqrt(y))


def excess(F,d):
    def f(s):
        return F(s+d)-2/3-F(s)/2
    t=np.linspace(0,1-d,2001)
    k=f(t).argmax()
    sol=minimize_scalar(lambda s:-f(s),bounds=(t[max(0,k-1)],t[min(k+1,2000)]),
                        method='bounded',options={'xatol':1e-14})
    return max(f(0.),f(1-d),-sol.fun)


def original(d):
    return .25*(1-np.cos(np.pi*d))+np.pi/8*(1-d)*np.sin(np.pi*d)


def score(z,d):
    # Permuting three times and choosing a uniform pair is equivalent
    # to choosing a uniform omitted position from the stored vector.
    drop=rng.integers(0,3,len(z))
    pair=z[np.arange(len(z))[:,None],(drop[:,None]+np.array([1,2]))%3]
    t=pair.min(1)
    double=(pair.max(1)<t+d)
    return t,double


N=200000
u=rng.random(N)
z=rng.exponential(size=(N,3))
z/=z.sum(1,keepdims=True)
clock=2/np.pi*np.arcsin(np.sqrt(np.minimum(1.,2*z)))
clock[z>.5]=np.inf
rows=[]
for mode in ['rotation','uniform','quadratic']:
    F,inv=law(mode)
    for d in [0.,.05,.1,.2,.3,.4,.5,.6,.75,1.]:
        best=np.clip(excess(F,d),0.,1/3)
        y=(u+min(1.,3*best))%1
        times=np.column_stack([inv(2*u/3),inv((2+y)/3),np.full(N,np.inf)])
        t,dub=score(times,d)
        error=max(abs((t<=x).mean()-F(x)) for x in np.linspace(0,1,51))
        assert max(abs(dub.mean()-best),error)<.007
        theory=direct=integral=''
        if mode=='rotation':
            t0,d0=score(clock,d)
            assert np.isfinite(t0).all()
            theory,direct=original(d),d0.mean()
            assert abs(direct-theory)<.007
            # Independent quadrature in share space. X2 given X1 occupies
            # the allowed interval capped by X2=.5. Area density is 2.
            x=(np.arange(100000)+.5)/200000
            v=2/np.pi*np.arcsin(np.sqrt(2*x))
            high=.5*np.sin(np.pi/2*np.minimum(1.,v+d))**2
            low=.5*np.sin(np.pi/2*np.maximum(0.,v-d))**2
            integral=np.mean(high-low)
            assert abs(integral-theory)<1e-7
        rows.append(dict(mode=mode,delay=d,min_double=best,schedule=dub.mean(),
                         trials=N,max_cdf_error=error,rotation=theory,
                         rotation_sim=direct,area_check=integral))
save(name+'-data',rows)

# No optimal strategy imposed on the solver. Three counts including infinity.
lp=[]
for mode in ['rotation','uniform','quadratic']:
    F,_=law(mode)
    for n in [8,16,32]:
        grid=np.arange(n+1)/n
        cdf=F(grid)
        timers=np.array([t for t in combinations_with_replacement(range(1,n+2),3)
                         if t[1]<=n])
        a,b,c=timers.T
        A=np.zeros((n,len(a)))
        ix=np.arange(len(a))
        A[a-1,ix]+=2/3
        A[b-1,ix]+=1/3
        for step in [n//4,n//2,3*n//4,n]:
            r=np.where(c==n+1,10*n,c)
            cost=((b-a<step).astype(int)+(r-b<step)+(r-a<step))/3
            fit=linprog(cost,A_eq=A,b_eq=np.diff(cdf),bounds=(0,None),method='highs')
            assert fit.success
            bound=max(0.,max(cdf[step:]-2/3-.5*cdf[:-step]))
            assert abs(fit.fun-bound)<1e-8
            lp.append(dict(mode=mode,bins=n,delay=step/n,choices=len(a),optimum=fit.fun,
                           discrete_bound=bound,continuous=max(0.,excess(F,step/n))))
save(name+'-lp',lp)

F,inv=law('rotation')
dstar=brentq(lambda d:excess(F,d),0,1)
# A rule learning the selected pair needs no stop message at all.
controls=[]
for tag,times in [('no reports',np.full((512,3),np.inf)),
                  ('one timer',np.tile([.3,np.inf,np.inf],(512,1))),
                  ('two close',np.tile([.2,.3,np.inf],(512,1))),
                  ('three simultaneous',np.full((512,3),.4))]:
    t,z=score(times,.5)
    s=(t<=.625).mean()-.5*(t<=.125).mean()-z.mean()
    exact=[]
    for i,j in [(0,1),(0,2),(1,2)]:
        p,q=sorted([times[0,i],times[0,j]])
        exact.append(float(p<=.625)-.5*float(p<=.125)-float(q<p+.5))
    assert np.mean(exact)<=2/3
    controls.append(dict(control=tag,exact_score=np.mean(exact),mean_512=s,valid=1))
leak=F(.625)-.5*F(.125)
assert leak>2/3
controls.append(dict(control='pair known before launch',exact_score=leak,mean_512='',valid=0))
save(name+'-controls',controls)

def bins(n,eta,dark):
    # Three time intervals, both records or only one. Plus an all-miss bin.
    grid=np.array([0.,.125,.625,1.])
    C=F(grid)
    no=(1-dark*grid)**2*(1-eta*C)**n
    silence=(1-dark)*(1-eta/2)**n
    joint=(1-dark)*(1-dark*grid)*(1-eta*(1+C)/2)**n
    singles=2*(silence-joint)
    doubles=1-no-singles
    p=np.r_[np.diff(singles),np.diff(doubles),no[-1]]
    assert p.min()>-1e-12 and abs(sum(p)-1)<1e-10
    return np.maximum(0.,p)


scores=np.array([.5,1.,0.,-.5,0.,-1.,0.])
models=[]
for tag,w,eff,dark in [('ideal',[0,1,0],1.,0.),('nominal',[.02,.97,.01],.95,.0005),
                        ('lower efficiency',[.02,.97,.01],.75,.0005),
                        ('more background',[.02,.97,.01],.95,.03)]:
    p=np.array(w)@np.stack([bins(n,eff,dark) for n in range(3)])
    models.append(dict(case=tag,eff=eff,dark=dark,no=p[-1],one=p[:3].sum(),two=p[3:6].sum(),
                       mean=p@scores,critical_delay=dstar))
    if tag=='nominal':
        theory=p
save(name+'-quantum',models)
trials=[]
for n in [1024,4096]:
    cut=2/3+.01+np.sqrt(2*np.log(1000)/n)
    for tag,values,p in [('nominal',scores,theory),('local boundary',np.array([1.,0.]),
                                                        np.array([2/3,1/3]))]:
        x=rng.multinomial(n,p,size=20000)@values/n
        x+=(-.01 if tag=='nominal' else .01)
        trials.append(dict(case=tag,n=n,cut=cut,mean=x.mean(),rejects=(x>cut).sum(),
                           repetitions=len(x)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Equal first reports can conceal very different numbers of second reports',(11.1,4.15))
x=np.linspace(0,1,251)
a.plot(x,F(x),lw=2.8,color=blue)
for v in [.125,.625]:
    a.scatter(v,F(v),color=orange,s=45,zorder=4)
    a.plot([v,v],[0,F(v)],ls=':',color=gray)
a.fill_between(x,0,F(x),where=(x>=.125)&(x<=.625),color=blue,alpha=.09)
a.set(xlim=(0,1),ylim=(0,1.05),xlabel='Time / gate duration',ylabel='Fraction with a first report',
      title='Both models have this first-time distribution')
b.plot(x,original(x),color=orange,lw=2.5,label='Rotating thresholds')
b.plot(x,[max(0.,excess(F,v)) for v in x],color=blue,lw=2.5,label='Best shared timers at each delay')
b.axvline(dstar,color=gray,ls=':')
b.text(dstar+.012,.15,f'{dstar:.3f}',color=gray,rotation=90,ha='left',fontsize=9)
b.set(xlim=(0,1),ylim=(-.02,.55),xlabel='Minimum stop delay / gate duration',
      ylabel='Double-report probability',title='Dependence on the time to stop the other arm')
b.legend(fontsize=8.5,loc='lower right')
finish(fig,name)
