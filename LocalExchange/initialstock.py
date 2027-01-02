"""91F. Energy already present at a random inspection with measured starting stock."""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.optimize import linprog
from scipy.integrate import quad
name='initialstock'
rng=np.random.default_rng(91006)
u=.02


def bounds(A,B,G,I):
    j=1+A-B+G
    return j,j+np.sqrt(2*(1+4*A)*max(0.,I)),j+.5*u*(1+4*A)+I/u


# Independent optimization over cumulative loads in time cells. Maximize
# area under the load, with arbitrary positive jumps and an endpoint target.
meshes=[]
for r,t,y in [(0.,0.,.27),(.3,.13,.81),(.2,.35,.1),(.87,.78,1.82),
              (.03,.97,1.03),(.1,.9,0)]:
    for n in [8,24,64,192]:
        m=t+(np.arange(n)+.5)*(1-t)/n
        fit=linprog(-np.ones(n)*(1-t)/n,A_ub=np.diff(-np.eye(n),axis=0),
                    b_ub=np.zeros(n-1),bounds=np.c_[np.zeros(n),np.minimum(y,r+m)])
        assert fit.success
        lp=(1-t)*y+fit.fun
        cell=np.maximum(0,y-r-m).sum()*(1-t)/n
        exact=quad(lambda x:max(0,y-r-x),t,1,points=[min(1,max(t,y-r))])[0]
        assert abs(lp-cell)<1e-8 and abs(exact-.5*max(0,y-r-t)**2)<1.e-8
        meshes.append(dict(reserve=r,tag=t,full=y,n=n,lp=lp,integral=exact,bias=lp-exact))
save(name+'-mesh',meshes)


# Choose arbitrary mixtures of candidate terminal payments and optimize
# their squared error under four constraints from an independent reference.
systems=[]
for m in [3,5,9,17]:
    r,t,y=np.mgrid[0:m,0:m,0:2*m-1].reshape(3,-1)/(m-1)
    take=(r+1>=y-1e-12)
    r,t,y=[z[take] for z in (r,t,y)]
    area=.5*np.maximum(0,y-r-t)**2
    cost=(y-1)**2
    A=r*r+r
    for storage in ['early','end','both']:
        i={'early':area,'end':(1-t)*y,'both':.5*(area+(1-t)*y)}[storage]
        g=t*(1-t)-2*((1-t)*y-i)
        constraints=np.array([np.ones(len(y)),A,y,g,i])
        for style in ['fixed','random','thin']:
            if style=='fixed':
                w=((np.abs(t+r-1)<1e-8)&(y==1)).astype(float)
            elif style=='thin':
                w=np.exp(-80*(y-1)**2-80*(r+t-1)**2)
            else:
                w=rng.exponential(size=len(y))
            target=constraints@(w/w.sum())
            fit=linprog(-cost,A_eq=constraints,b_eq=target,bounds=(0,None))
            assert fit.success
            j,s,b=bounds(*target[1:])
            assert -fit.fun<=s+1e-8 and s<=b+1e-8
            systems.append(dict(mesh=m,variables=len(w),release=storage,law=style,
                                optimum=-fit.fun,uncorrected=j,corrected=s,linear=b))
save(name+'-systems',systems)

# Each row specifies a distribution of histories, with energy at random
# stops integrated independently from the final score.
def summary(label,paths,valid=True):
    v=np.zeros(5)
    for p,r,t,y,mode in paths:
        def load(x):
            if mode=='funded':
                return y
            if mode=='terminal':
                return y*float(x>=1.)
            if mode=='late':
                return y*float(x>=max(y-r,t+.7*(1-t)))
            return min(y,r+x)

        corners=[t,max(t,min(1,y-r)),max(t+.7*(1-t),min(1,y-r))]
        m=quad(load,t,1,points=corners)[0]
        v+=p*np.array([r*(1+r),y,t*(1-t)-2*m,(1-t)*y-m,(y-1)**2])
    assert abs(sum(row[0] for row in paths)-1)<1e-9
    j,s,b=bounds(*v[:4])
    assert (s>=v[4]-1e-8)==valid
    return dict(law=label,valid=int(valid),A=v[0],B=v[1],G=v[2],I=v[3],mse=v[4],
                raw=j,corrected=s,linear=b)


tests=[summary('fixed',[(.4,.85,.15,1,''),(.6,.2,.8,1,'')]),
       summary('miss',[(1.,0,1,0,'')]),
       summary('instant',[(.5,.3,.2,.5,''),(.5,1,.8,1.8,'')]),
       summary('terminal',[(1.,.2,.3,1.16,'terminal')]),
       summary('rare_stock',[(.97,.05,.15,.79,'late'),(.03,1,.9,1.97,'late')]),
       summary('tight',[(.3,0,.4,.42,''),(.7,.75,.1,.9,'')]),
       summary('hidden_source',[(.5,.7,.3,.5,'funded'),(.5,.7,.3,1.5,'funded')],False),
       summary('empty_photon',[(1.,0,.5,1,'funded')],False)]
assert abs(tests[5]['mse']-tests[5]['corrected'])<1e-10
assert abs(tests[5]['mse']-tests[5]['linear'])<1.e-10
save(name+'-data',tests)

cases=[]
for eps in [.0001,.001,.005,.01,.02,.04,.1,.25,.5,1.]:
    def extra(t):
        return min(eps,1-t)

    i=quad(lambda t:.5*extra(t)**2/(1+extra(t)),0,1,points=[1-eps])[0]
    loss=quad(extra,0,1,points=[1-eps])[0]
    assert abs(i-.5*((1-eps)*eps**2/(1+eps)+eps**2/2-eps+np.log1p(eps)))<1e-10
    j,s,b=bounds(5/6,1,-5/6+2*i,i)
    assert loss<=s+1e-9
    cases.append(dict(eps=eps,mse=loss,I=i,raw=j,corrected=s,linear=b,ratio=(loss-j)/np.sqrt(i)))
save(name+'-order',cases)

# Forecast using grouped totals. A complete repetition has 20000 blocks.
# Only within-block sums are passed to the decision.
def trial(eps,n,group):
    shape=(n,group)
    r=rng.random(shape)
    z=1+.5*u+(1+2*u)*(r*(1+r)).mean(axis=1)
    for whole in [True,False]:
        t=rng.random(shape)
        x=rng.random(shape)
        h=x>=t
        v=np.minimum(eps,1-t)
        on=rng.random(shape)*(1+v)<1
        if whole:
            y=(1+v)*on
            z+=(-y+h*(y-1)/u).mean(axis=1)
        else:
            pay=on*h*(1+np.minimum(eps,x-t))
            z+=((2*x-1)*h-2*pay+(h-pay)/u).mean(axis=1)
    assert z.max()<105
    return z


powers=[]
for eps in [0,.005,.01,.02,.04]:
    n,group,reps=20000,16,100
    stats=[]
    for _ in range(reps):
        z=trial(eps,n,group)
        log=np.log1p((.09-z)/128).sum()
        stats.append((z.mean(),log,(log>=np.log(200) and z.mean()>=0)))
    mu,profit,rate=np.mean(stats,axis=0)
    predicted=next((r['linear'] for r in cases if r['eps']==eps),.5*u*(1+4*5/6))
    powers.append(dict(eps=eps,blocks=n,group_size=group,repeats=reps,
                       exact=predicted,mean_score=mu,score_se=np.std(stats,axis=0)[0]/np.sqrt(reps),
                       mean_log=profit,probability=rate,mc_se=np.sqrt(rate*(1-rate)/reps)))
save(name+'-power',powers)

fig,(ax,bx)=figure(name,'A later payment needs time to become affordable',(10.8,4))
t,r,y=.25,.45,1.12
x=np.linspace(t,1,501)
ax.plot([0,t,t,1],[0,0,y,y],ls='--',color=gray,label='Final total on earlier marks')
ax.plot(x,r+x,color=green,label='Available energy')
ax.plot([0,t,t,y-r,1],[0,0,t+r,y,y],color=blue,label='Fastest possible payment')
ax.fill_between(x,np.minimum(y,r+x),y,color=orange,alpha=.6)
ax.annotate('Unavoidable area',xy=(.37,.98),xytext=(.03,1.38),fontsize=9,
            arrowprops={'arrowstyle':'->','color':gray})
ax.set(xlabel='Incident fraction',ylabel='Energy in pulse units',ylim=(-.04,1.52))
ax.legend(fontsize=8,loc='lower right')
for k,label,color in [('corrected','With timing correction',blue),('mse','Actual error',green),('raw','Immediate rule',orange)]:
    bx.loglog([c['I'] for c in cases],[c[k] for c in cases],label=label,color=color)
bx.legend(loc='lower right',fontsize=8)
bx.set(xlabel='Measured inspection difference',ylabel='Mean squared error or bound')
finish(fig,name)
