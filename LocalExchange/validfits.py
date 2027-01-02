"""Bounded probability fits. Independent constrained optimization and paired draws."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import brentq,minimize
from scipy.integrate import quad
from math import sqrt,pi
name='validfits'
rng=np.random.default_rng(79007)
join=1-1/sqrt(3)
def poly(a):return a-.75*a*a*(2-a)**2
root=brentq(lambda a:poly(a)-1/12,0,join,xtol=1e-15)
K=1-2*root
def primitive(a):return .5*a*a-a**3+.75*a**4-.15*a**5
best=K/12+2*primitive(root)
def exact(a,balanced=False):
    if a>.5:
        y,u,b=exact(1-a,balanced)
        return y,1-u,b
    B=a*(1-a)
    if balanced:u=.5;b=min(.5,3*B)
    else:u=b=min(.5,.75*a*(2-a))
    return a-2*a*u+u*u+b*b/3-2*b*B,u,b
def objective(v,a,b):
    x,y=v
    return a-2*a*x+x*x+y*y/3-2*y*b
def solve(a,b,balanced=False):
    bounds=[(.5,.5) if balanced else (0.,1.),(0.,1.)]
    o=minimize(objective,[.5,.3],args=(a,b),method='SLSQP',bounds=bounds,
            constraints={'type':'ineq','fun':lambda v:np.array([v[0]-v[1],1-v[0]-v[1]])},
            options={'ftol':1e-13,'maxiter':250})
    assert o.success and o.x[1]<=min(o.x[0],1-o.x[0])+1e-8
    return o.fun,*o.x
data=[]
for a in np.unique(np.r_[np.linspace(0,1,101),join,1-join,root,1-root,rng.random(30)]):
    b=a*(1-a)
    for fixed in [0,1]:
        sol,x,y=solve(a,b,fixed)
        goal,u,v=exact(a,fixed)
        assert abs(sol-goal)<1e-7
        data.append(dict(mass=a,fixed_intercept=fixed,loss=sol,formula=goal,err=abs(sol-goal),
                  intercept=x,slope=y,lowest=x-y,highest=x+y,raw_min=a-3*b,raw_max=a+3*b))
save(name+'-data',data)
# Independent integral uses constrained numerical minimizers on a full sphere of heights.
def integrand(t):
    a=(1-t)/2
    return min(solve(a,a*(1-a))[0],1/12)
v=quad(integrand,0,1,epsabs=1e-12,epsrel=1e-12)[0]
assert abs(v-best)<1e-8
def grid(n):
    z=2*(np.arange(n)+.5)/n-1
    a=np.arange(n)*pi*(3-sqrt(5))
    w=np.sqrt(1-z*z)
    return np.c_[w*np.cos(a),w*np.sin(a),z]
fits=[]
axis=np.array([2.,-3.,5.])/sqrt(38)
for N in [2099,19001,120011,300001]:
    X=grid(N)
    levels=[-1,-K,-.5,0,.02,.32,K,.92,1]
    tests=[X@axis>t for t in levels]+[X[:,0]*X[:,1]>0,abs(X[:,2])>.62]
    for j,mask in enumerate(tests):
        a=mask.mean()
        b=(X.T@mask)/N
        norm=np.linalg.norm(b)
        val,u,s=solve(a,norm)
        rate=u+s*(X@(b/norm if norm>1e-12 else axis))
        direct=np.mean((mask-rate)**2)
        lower=exact(a)[0]
        theory=exact((1-levels[j])/2)[0] if j<len(levels) else None
        if N>200000:
            assert direct>lower-.001
            if theory is not None:assert abs(direct-theory)<.001
        fits.append(dict(n=N,indicator=j,type='cap' if theory!=None else 'other',mass=a,
                     moment_fit=val,direct=direct,bound=lower,cap_formula=theory if theory!=None else ''))
save(name+'-spatial',fits)
# Simulate valid fits paired to the decisions, including nearly calibrated surrogates.
def unit(n):
    x=rng.normal(size=(n,3))
    return x/np.linalg.norm(x,axis=1,keepdims=True)
def dot(x,y):return np.einsum('ij,ij->i',x,y)
def hemisphere(k,n):
    # draw the unnormalized radius k*U and recover the polar height
    a=rng.uniform(0,2*pi,n)
    u2=.5*((1-k*k)+np.hypot(1-k*k,2*k*rng.random(n)))
    r=np.sqrt(np.maximum(0,1-u2))
    return np.c_[r*np.cos(a),r*np.sin(a),np.sqrt(u2)],np.c_[np.cos(a),np.sin(a),np.zeros(n)]
n=210000
trials=[]
for k in [0,K,sqrt(2/3),1]:
    z=rng.uniform(-1,1,n)
    axis=np.zeros((n,3));axis[:,2]=1
    use=abs(z)<k
    axis[use]=hemisphere(k,use.sum())[0]
    z[use]=0.
    a=(1-abs(z))/2
    s=np.minimum(.5,.75*a*(2-a))
    u=np.where(z>=0,s,1-s)
    X=unit(n)
    win=dot(X,axis)>z
    q=u+s*dot(X,axis)
    assert min(q)>-1e-14 and max(q)<1+1e-14
    err=(win-q)**2
    goal=k/12+quad(lambda t:exact((1-t)/2)[0],k,1,points=[1-2*join] if k<1-2*join else None)[0]
    assert abs(err.mean()-goal)<.007
    for level in [-1.,-.68,0.,.27,K,.93,1.]:
        d=axis@np.array([sqrt(1-level**2),0.,level])
        p=(1+level)/2
        hit=np.mean(d>z)
        assert abs(hit-p)<.007
        trials.append(dict(cut=k,n=n,height=level,target=p,rate=hit,fit_mean=(u+s*d).mean(),
                       cost=err.mean(),se=err.std(ddof=1)/sqrt(n),predicted=goal,optimum=best,integral=v))
save(name+'-trials',trials)
axis,flat=hemisphere(1,n)
X=unit(n)
Y=dot(X,axis)>0
rows=[]
for eps in [0,1e-6,1e-4,.001,.004,.01,.02,.05,.1,1/6,.25,.5]:
    beta=sqrt(eps*(1-eps))*flat
    beta[:,2]=.5-eps
    assert abs(np.linalg.norm(beta,axis=1)-.5).max()<1e-12
    q=.5+dot(X,beta)
    direct=np.mean((Y-q)**2)
    goal=1/6+eps/3-sqrt(eps*(1-eps))/3
    lower=max(best,1/6-sqrt(5*eps)/6-11*eps/6)
    assert abs(direct-goal)<.007 and lower<=goal+1e-13
    rows.append(dict(eps=eps,n=n,achieved=goal,MC=direct,lower=lower,ideal_probe=1-eps))
save(name+'-near',rows)
fig,(a,b)=figure(name,'What if every fitted rate has to be a probability?',(11.8,4.4))
x=np.linspace(0,1,1001)
y=np.array([exact(m)[0] for m in x])
a.plot(x,y,color=blue,lw=2.5,label='Best bounded fit to a cap')
a.plot(x,[exact(m,True)[0] for m in x],color=orange,ls='--',lw=1.8,label='Opposite rates sum to one')
a.fill_between(x,0,np.minimum(y,1/12),color=green,alpha=.13,label='Bound used for the mixture')
for t in [root,1-root]:a.axvline(t,color=gray,ls=':')
a.set(xlim=(0,1),ylim=(0,.268),xlabel='Share of the globe answering yes',ylabel='Mean squared error',title='Allowing a biased fit helps near the poles')
a.legend(fontsize=8,loc='upper center')
x=np.linspace(0,.055,301)
y=1/6+x/3-np.sqrt(x*(1-x))/3
lo=np.maximum(best,1/6-np.sqrt(5*x)/6-11*x/6)
b.fill_between(x,lo,y,color=green,alpha=.15,label='Possible location of the minimum')
b.plot(x,y,color=blue,lw=2,label='Achieved with tilted directions')
b.plot(x,lo,color=green,lw=2,label='Lower bound')
b.scatter([0],[1/6],color=orange,zorder=4)
b.annotate('Exact calibration fixes all fits',(0,1/6),xytext=(10,-1),textcoords='offset points',va='center',fontsize=9)
b.set(xlim=(-.002,.055),ylim=(.068,.176),title='Nearly matching the poles',xlabel='Allowed mean error at each pole',ylabel='Ensemble mean squared error')
b.legend(fontsize=8,loc='upper right',bbox_to_anchor=(1,.86))
finish(fig,name)
