"""Sustained least movement for a train of loads. All estimates use actual input/paid words."""
from common import np,save,blue,green,orange,gray,figure,finish
from math import sqrt,cos,tan,exp
from scipy.integrate import quad
from scipy.optimize import linprog
name='longcross'
rng=np.random.default_rng(79023)
k=sqrt(2.)
atom=(1-tan(1/k)/k)/2
ell=atom-1/12
def density(y):return np.cos(k*(y-.5))/(2*cos(1/k))
def reward(y):return (y**3+(1-y)**3)/6
def avg(fn,points=None):
    return atom*(fn(0)+fn(1))+quad(lambda x:fn(x)*density(x),0,1,points=points)[0]
invariant=[]
for t in np.linspace(0,1,41):
    gt=avg(lambda x:1-abs(x-t),[t])
    h=avg(lambda x:.5*(1-x)**2)
    assert max(abs(density(t)-gt),abs(h-atom),abs(avg(reward)-ell),abs(avg(lambda z:1)-1))<1.e-12
    invariant.append(dict(x=t,density=density(t),quadrature=gt,endpoint=h,mean=avg(reward)))
save(name+'-invariant',invariant)
# Direct transition probabilities with destinations snapped to the nearest mesh point.
def cdf(x):
    x=np.clip(x,-1,1)
    return np.where(x<0,.5*(1+x)**2,1-.5*(1-x)**2)
grid=[]
for n in [8,16,32,64,128,256,512]:
    pts=np.linspace(0,1,n+1);mid=(pts[:-1]+pts[1:])/2
    cum=cdf(mid[None,:]-pts[:,None])
    kernel=np.diff(np.c_[np.zeros(n+1),cum,np.ones(n+1)],axis=1)
    pi=np.zeros(n+1);pi[0]=1.
    for _ in range(120):pi=pi@kernel
    residual=np.abs(pi@kernel-pi).sum()
    flow=pi@reward(pts)
    bound=pi@cdf(-pts)
    grid.append(dict(mesh=n,residual=residual,continuum_atom=atom,hit_zero=bound,
                     mesh_zero_mass=pi[0],flow=flow,error=flow-ell))
    assert residual<1.e-11
assert abs(flow-ell)<.0001
save(name+'-grid',grid)
# Independent LP: optimize all fills and absolute movements simultaneously.
def lp(d):
    n=len(d)
    D=np.diff(np.eye(n+1),axis=0)
    mat=np.block([[D,-np.eye(n)],[-D,-np.eye(n)]])
    opt=linprog(np.r_[np.zeros(n+1),np.ones(n)],A_ub=mat,b_ub=np.r_[d,-d],
                bounds=[(0,1)]*(n+1)+[(0,None)]*n)
    assert opt.success
    return opt.fun
def corridor(d):
    lo=0.;hi=1.;value=0.
    for u in d:
        lo+=u;hi+=u
        value+=max(0.,lo-1,-hi)
        lo=min(1.,max(0.,lo));hi=min(1.,max(0.,hi))
    return value
optim=[]
for n in [3,7,12,20,40,64]:
    for j in range(10):
        q=rng.random(n);x=(rng.random(n)<q)
        d=q-x
        if j==0:d=np.zeros(n)
        if j==1:d=np.full(n,-.5)
        if j==2:d=1.*(np.arange(n)%2)-.5
        v=lp(d);w=corridor(d)
        assert abs(v-w)<1e-8
        optim.append(dict(n=n,case=j,program=v,corridor=w,delta=w-v))
save(name+'-opt',optim)
# No use of the solution of the stationary equation. Program single transfers
# before the fresh input arrives. Check that the chosen load is always payable.
trains=6000;gates=512
samples=[];history=[];hist=[]
for mode in ['ideal','wrong fair label','balanced','zero']:
    r=np.full(trains,.5)
    moved=np.zeros(trains);at0=moved.copy();ties=moved.copy();wrong=moved.copy()
    for j in range(gates):
        q=rng.random(trains)
        if mode=='balanced':q[:]=.5
        if mode=='zero':q[:]=1.
        X=rng.random(trains)<(q if mode!='wrong fair label' else .5)
        # Start the transfer before the gate. Use the target gap itself.
        transfer=np.where(X,np.maximum(1-q-r,0),-np.maximum(q+r-1,0))
        ready=r+transfer
        assert ready.min()>=-1e-12 and ready.max()<=1+1.e-12
        left=ready+q
        equiv=abs(left-1)<1.e-12
        charge=np.where(X,left,2-left)
        assert charge.min()>=1-1.e-12
        r=np.clip(left-X,0,1)
        moved+=abs(transfer);at0+=(r<1.e-12);ties+=equiv;wrong+=(equiv&(~X))
        if mode=='ideal' and j+1 in (1,2,3,4,8,16,32,64,128,256,512):
            history.append(dict(n=j+1,stationary=ell,mean=moved.mean()/(j+1),start_bound=1/(j+1),
                          se=moved.std(ddof=1)/sqrt(trains)/(j+1)))
    if mode=='ideal':
        t=np.linspace(0,1,21)
        freq,_=np.histogram(r[(r>1e-12)&(r<1-1e-12)],bins=t)
        for i,v in enumerate(freq):
            hist.append(dict(low=t[i],high=t[i+1],fraction=v/trains,integral=quad(density,t[i],t[i+1])[0]))
        assert abs(moved.mean()/gates-ell)<.004 and abs(at0.mean()/gates-atom)<.004
    if mode=='balanced':assert abs(moved.mean()/gates-1/6)<.004
    if mode=='zero':assert moved.max()==0
    samples.append(dict(rule=mode,trains=trains,gates=gates,flow=moved.mean()/gates,
        se=moved.std(ddof=1)/sqrt(trains)/gates,empty=at0.mean()/gates,
        empty_se=at0.std(ddof=1)/sqrt(trains)/gates,tie=ties.mean()/gates,bad_priority=wrong.mean()/gates))
save(name+'-trials',samples)
save(name+'-startup',history)
save(name+'-hist',hist)
n=30000
q=rng.random(n);out=rng.random(n)<q
meas=corridor(q-out)/n
miss=exp(-n*(ell-1/n-.008-.085)**2/2)
assert miss<.01
save(name+'-data',[dict(n=n,atom=atom,analytic=ell,observed_min=meas,threshold=.085,
                   largest_account=.07+.003+.008,miss_bound=miss)])
fig,(p,b)=figure(name,'A long stream needs more than the first reset',(11.7,4.2))
x=np.linspace(0,1,300)
p.plot(x,density(x),color=blue,lw=2.3,label='Interior probability density')
p.scatter([.5*(d['high']+d['low']) for d in hist],[d['fraction']*20 for d in hist],s=19,color=orange,label='Simulation at gate 512')
p.set(xlabel='Balance at A after a payment',ylabel='Density inside the interval',
    ylim=(0,.98),title='About 19.79% sits at each endpoint')
p.legend(fontsize=8,loc='upper center')
b.axhline(1/6,ls='--',color=gray,label='Next split hidden')
b.axhline(1/36,ls=':',color=green,lw=2.3,label='Isolated pair with early notice')
b.axhline(ell,color=blue,lw=2,label='Sustained minimum')
b.plot([d['n'] for d in history],[d['mean'] for d in history],color=orange,lw=1.8,marker='o',ms=4,label='Start with equal stores')
b.set(xlabel='Number of launches',ylabel='Mean crossing per launch',title='Convergence with early notice',ylim=(0,.187))
b.set_xscale('log',base=2);b.legend(fontsize=8,loc='lower right',bbox_to_anchor=(1,.17))
finish(fig,name)
