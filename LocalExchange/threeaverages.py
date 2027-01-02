"""91A. A first-response support inequality using random admission."""
from common import np, save, figure, finish, blue, green, orange, gray
from scipy.optimize import linprog
from scipy.integrate import quad

name='threeaverages'
rng=np.random.default_rng(91001)
def obs(t,r,y):
    return r*r+r, -y, t*(1-t)-2*(1-t)*y


rows=[]
for n in [3,6,10,18]:
    grid=np.arange(n+1)/n
    r,t,v=np.meshgrid(grid,grid,grid,indexing='ij')
    y=(v*(r+t)).ravel()
    t,r=t.ravel(),r.ravel()
    F=np.vstack([np.ones(len(y)),obs(t,r,y)])
    cost=(y-1)**2
    slack=r+t-y
    assert np.max(abs(F.sum(axis=0)-cost-slack*(1+r+y-t)))<1e-8
    for label,mask in [('fixed',(abs(t+r-1)<1e-9)&(abs(y-1)<1e-9)),
                       ('binary',((r==1)|(r==0))&(slack==0)),
                       ('half',abs(y-.5*(t+r))<.5/n),
                       ('miss',(t==1)&(r==0)&(y==0)),
                       ('all',np.ones(len(y),bool))]:
        b=F[:,mask].mean(axis=1)
        m=linprog(-cost,A_eq=F,b_eq=b,method='highs')
        assert m.success and -m.fun<=b.sum()+1e-8
        rows.append(dict(mesh=n,example=label,actual=cost[mask].mean(),lp_max=-m.fun,upper=b.sum()))
save(name+'-data',rows)

def prepare(kind,n):
    t=rng.random(n)
    r=1-t
    y=t+r
    if kind=='biased':
        t=t**2
        r=1-t
    if kind=='binary':
        r=(rng.random(n)<1-t).astype(float)
        y=t+r
    if kind=='atom':
        t=np.full(n,.7)
        r=1-t
    if kind=='loss':
        y=np.full(n,.95)
    if kind=='half':
        y=np.full(n,.5)
    if kind=='no_response':
        t=np.ones(n)
        r=np.zeros(n)
        y=np.zeros(n)
    if kind=='photon_zero_store':
        r=np.zeros(n)
    if kind=='delay':
        y=1+(1-t)*(rng.integers(0,2,n)*2-1)
    return t,r,y


stats=[]
for label in ['fixed','biased','atom','binary','no_response','loss','half','delay','photon_zero_store']:
    n=300000
    t,r,y=prepare(label,n)
    x=rng.random(n)
    at_stop=1+(x-t)*np.sign(y-1) if label=='delay' else y
    z=(2*x-1-2*at_stop)*(x>=t)
    est=1+(r*r+r).mean()-y.mean()+z.mean()
    stats.append(dict(model=label,estimate=est,reference_mse=((y-1)**2).mean(),
                      slack=(r+t-y).mean(),paired_se=(r*r+r-y+z).std()/np.sqrt(n)))
save(name+'-examples',stats)
mesh=[]
for t,r,y in [(0.,.5,.3),(.23,.88,.9),(.7,.3,1.),(np.sqrt(.5),.2,.81),(1,0,0)]:
    analytic=obs(t,r,y)[-1]
    num=quad(lambda x:(2*x-1-2*y)*(x>=t),0,1,points=[t])[0]
    assert abs(analytic-num)<1e-8
    for m in [8,16,32,64,128,256,512,1024]:
        s=(np.arange(m)+.5)/m
        error=((2*s-1-2*y)*(s>=t)).mean()-analytic
        assert abs(error)<=3/m+1e-8
        mesh.append(dict(t=t,r=r,y=y,points=m,exact=num,bias=error))
save(name+'-mesh',mesh)

# Use variances plus a smaller number of complete experiments for the
# large-N three-group power forecast. No power approximation enters the test.
n=200000
margin=.005+np.sqrt(24*np.log(200)/(2*n))
power=[]
for label in ['fixed','biased','atom','loss','binary','delay','photon_zero_store']:
    from scipy.stats import norm
    t,r,y=prepare(label,500000)
    x=rng.random(len(t))
    z=(2*x-1-2*(1+(x-t)*np.sign(y-1) if label=='delay' else y))*(x>=t)
    se=np.sqrt(((r*r+r).var()+y.var()+z.var())/n)
    exact={'fixed':0,'biased':0,'atom':0,'loss':.1,'binary':1/6,'delay':0,'photon_zero_store':-5/6}[label]
    incompatible=norm.cdf((-margin-exact)/se)
    nominal=norm.cdf((.03-margin-exact)/se)-incompatible
    actual=[]
    for _ in range(60):
        _,r,_=prepare(label,n)
        _,_,y=prepare(label,n)
        t,_,y2=prepare(label,n)
        x=rng.random(n)
        ys=(1+(x-t)*np.sign(y2-1)) if label=='delay' else y2
        score=1+(r*r+r).mean()-y.mean()+((2*x-1-2*ys)*(x>=t)).mean()
        actual.append(score)
    power.append(dict(model=label,mean=exact,radius=margin,se=se,normal_cert=nominal,
                      simulated_cert=np.mean((np.array(actual)+margin<.03)&(np.array(actual)+margin>=0)),
                      negative=np.mean(np.array(actual)+margin<0),simulated_mean=np.mean(actual)))
save(name+'-power',power)
fig,(ax,bx)=figure(name,'What an average can certify about single payments',(10.5,3.9))
for i,m in enumerate([3,6,10,18]):
    sel=[r for r in rows if r['mesh']==m]
    ax.scatter([r['lp_max'] for r in sel],[r['upper'] for r in sel],label=f'{m} intervals',s=40,alpha=.8)
ax.plot([0,1],[0,1],ls='--',color=gray)
ax.set(xlabel='Largest spread in finite model',ylabel='Bound from three averages')
ax.legend(fontsize=8)
view=[stats[j] for j in [0,3,5,6,7]]
pos=np.arange(len(view))
bx.bar(pos-.19,[r['reference_mse'] for r in view],width=.38,color=blue,label='Actual mean squared error')
bx.bar(pos+.19,[r['estimate'] for r in view],width=.38,color=orange,label='Estimated bound')
bx.set(xticks=pos,xticklabels=['Fixed','Binary','5% loss','Half','Delayed'],ylabel='Squared energy units')
bx.legend(fontsize=8)
finish(fig,name)
