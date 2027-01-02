"""Stability of average action with one signed setting or an added single-port tag."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import brentq,differential_evolution,linprog
name='onetag'
rng=np.random.default_rng(74003)
eps=1e-9
h=brentq(lambda t: np.tan(t/2)-t,1.,3.)
c=1-np.cos(h)
period=2*np.pi/h
a=period-1
mu=.75
def f(x):
    return 2*np.sin(h*x/2)**2/c
def g(x):
    return x-f(x)
def fp(x):
    return np.sin(h*x)/np.sin(h)
def N(t):
    return (1-fp(t))*(2*t-period)-2*g(t)
best=brentq(N,.75*period,period)
K=g(best)/(2*best-period)
simple=(1+1/np.sin(h))/2
def evaluate(x,p):
    t=x.sum(axis=1)
    s=x[:,0]-x[:,1]
    chi=p@np.exp(1j*h*s)
    only=p@np.exp(1j*h*x[:,0])
    target=p@x[:,0]
    d=p@t-(1-chi.real)/c
    ref=(1-only.real)/c
    assert min(d,target-ref,ref+K*d-target)>-eps
    assert abs(p.sum()-1)<eps and abs(p@t-mu)<eps
    return dict(first=target,opposite=chi.real,imag=chi.imag,first_real=only.real,
                first_imag=only.imag,deficit=d,low=ref,high=min(mu,ref+K*d))
def pair(u):
    t=np.array([1+u,1-u])
    r=np.sin(h*t[::-1])
    p=mu*r/(r@t)
    x=np.array([[t[0],0.],[0.,t[1]],[0.,0.]])
    return x,np.r_[p,1-p.sum()]
def samples(u):
    x,p=pair(u)
    A=evaluate(x,p)
    B=evaluate(x[:,::-1],p)
    assert abs(A['imag'])+abs(B['imag'])+abs(A['opposite']-B['opposite'])<eps
    return A,B
data,sharp,grid,lp,tests,power,trials=[],[],[],[],[],[],[]
for u in np.geomspace(.0001,.19,81).tolist()+[.05]:
    v,w=samples(u)
    diff=v['first']-w['first']
    data.append(dict(u=u,deficit=v['deficit'],imag=v['imag'],in_phase=v['opposite'],
               plus=v['first'],minus=w['first'],ambiguity=diff,ratio=diff/np.sqrt(mu*v['deficit']),
               width=K*v['deficit'],plus_lower=v['low'],plus_upper=v['high'],
               minus_lower=w['low'],minus_upper=w['high']))
# Aliases of arbitrarily low weight in either port. Both complex settings match.
for d in [.0001,.01,.2,.75]:
    p=np.array([mu-d,d/period,1-mu+d-d/period])
    x=np.array([[0.,1.],[period,0.],[0.,0.]])
    alt=x.copy()
    alt[1]=[0.,period]
    v,w=evaluate(x,p),evaluate(alt,p)
    assert all(abs(v[col]-w[col])<eps for col in ('opposite','imag','first_real','first_imag'))
    assert abs(v['first']-w['first']-d)<eps
    tests.append(dict(case='alias',parameter=d,**v))
x=np.array([[best,best-a],[0.,0.]])
p=mu/(2*best-a)
ext=evaluate(x,np.array([p,1-p]))
assert abs(ext['high']-ext['first'])<eps
tests.append(dict(case='sharp',parameter=best,**ext))
for amount in [1.,.75,3.,1000.,1e8]:
    x=np.array([[amount,amount],[0.,0.]])
    p=mu/(2*amount)
    tests.append(dict(case='equal',parameter=amount,**evaluate(x,np.array([p,1-p]))))
# Endpoint realizations for identical real data including the best-factor case.
for d in [.001,.01,.05,.10]:
    r=.375
    den=best+best-a-f(a)
    z=d/den
    y1=r-z*f(best)
    y2=mu-z*(2*best-a)-y1
    assert min(y1,y2,1-y1-y2-z)>=0
    upper=evaluate(np.array([[best,best-a],[1,0],[0,1],[0,0]]),np.array([z,y1,y2,1-y1-y2-z]))
    lower=evaluate(np.array([[1,0],[0,1],[0,period],[0,0]]),np.array([r,mu-r-d,d/period,1-mu+d-d/period]))
    for key,v in [('upper',upper),('lower',lower)]:
        assert abs(v['deficit']-d)+abs(v['low']-r)<eps
        assert abs(v['first']-(r+K*d if key=='upper' else r))<eps
        tests.append(dict(case=key,parameter=d,**v))
def objective(x):
    u,v=x
    den=u+v-f(u-v)
    if den<1e-12:
        return 0
    return -g(u)/den
for bound in [3.,6.,12.]:
    r=differential_evolution(objective,[(0,bound)]*2,seed=74003,tol=1e-11,popsize=35,polish=True)
    assert abs(-r.fun-K)<1e-6
    sharp.append(dict(method='global',bound=bound,steps=0,x=r.x[0],y=r.x[1],ratio=-r.fun,exact=K,simple=simple))
for n in [60,240,960]:
    u=np.linspace(.001,3,n+1)
    X,Y=np.meshgrid(u,u)
    R=g(X)/(X+Y-f(X-Y))
    index=np.unravel_index(R.argmax(),R.shape)
    sharp.append(dict(method='mesh',bound=3.,steps=n,x=X[index],y=Y[index],ratio=R[index],exact=K,simple=simple))
    assert R[index]<=K+eps
# Independently search over all distributions on increasing finite meshes.
for n in (4,8,16,32):
    X,Y=np.meshgrid(np.arange(0,3*n+1)/n,np.arange(0,3*n+1)/n)
    X,Y=X.ravel(),Y.ravel()
    for d in [.005,.05,.2]:
        result=linprog(-g(X),A_ub=[X+Y-f(X-Y)],b_ub=[d],A_eq=[np.ones_like(X),X+Y],
                       b_eq=[1.,mu],method='highs')
        assert result.success and -result.fun<=K*d+eps
        lp.append(dict(denominator=n,deficit_budget=d,max_error=-result.fun,bound=K*d,ratio=-result.fun/d))
for bound in [1.,10.,100.,100000.]:
    X,Y=rng.uniform(0.,bound,size=(2,20000))
    assert np.all(g(X)<=K*(X+Y-f(X-Y))+eps)
# Test the explicit square-root upper bound on real amplitudes across scales.
coef=1+h/np.sin(h)
k0=1-max(f(.75)/.75,f(1.25)/1.25)
m=-h*h*np.cos(.75*h)/c
C=coef*max(np.sqrt(2/(.75*m)),1/np.sqrt(k0))
x=np.r_[np.linspace(.001,2.,10001),np.geomspace(2,1e9,10001)]
assert np.all((x-fp(x))**2<=C*C*x*g(x)+eps)
for u in np.linspace(a,period,201):
    grid.append(dict(x=u,ratio=g(u)/(2*u-period),lim=K,simple=simple))
def radius(n):
    return .001+np.sqrt(np.log(4000)/(2*n))
def interval(q,r,n):
    e=2*radius(n)/c
    cap=mu+.001
    return max(0.,r-e),min(cap,r+e+K*max(0,cap-q+e))
def rates(x,p):
    return (p@f(x[:,0]-x[:,1]),p@f(x[:,0]))
X,P=pair(.05)
cases=[('plus',X,P),('minus',X[:,::-1],P),('equal',np.array([[1.,0.],[0.,1.],[0.,0.]]),np.array([.375,.375,.25])),
       ('70_30',np.array([[1.,0.],[0.,1.],[0.,0.]]),np.array([.525,.225,.25]))]
for n in [512,2048,8192,32768,65536,131072]:
    for lab,x,p in cases:
        q,r=rates(x,p)
        lo,hi=interval(q,r,n)
        # Use worst favorable-to-null rates within both bias and sampling error.
        err=2*radius(n)/c
        wlo,whi=interval(q-err,r+err if lab=='minus' else r-err,n)
        power.append(dict(case=lab,n_per_setting=n,expected_low=lo,expected_high=hi,
                          guaranteed=int((lab=='minus' and whi<.375) or
                                         (lab!='minus' and wlo>.375))))
        if n not in (512,32768):
            continue
        probs=[]
        for t,mean in [(x[:,0]-x[:,1],q),(x[:,0],r)]:
            k=rng.choice(len(t),size=n,p=p)
            y=(rng.random(n)<np.sin(.5*h*t[k])**2).mean()
            se=np.sqrt((mean*c/2)*(1-mean*c/2)/n)
            assert abs(y-mean*c/2)<5*se+.0001
            probs.append(2*y/c)
        lo,hi=interval(*probs,n)
        trials.append(dict(case=lab,n_per_setting=n,first=p@x[:,0],observed_signed=probs[0],
                      observed_first=probs[1],low=lo,high=hi,reject=int(lo>.375 or hi<.375)))
# Source change between settings can mimic a wrong bound.
q,_=rates(X,P)
_,r=rates(X[:,::-1],P)
assert r+K*(mu-q)<P@X[:,0]
for tag,rows in zip(('data','maximum','curve','lp','controls','power','trials'),
                    (data,sharp,grid,lp,tests,power,trials)):
    save(name+'-'+tag,rows)
fig,(ax,bx)=figure(name,'One extra phase setting resolves a routing ambiguity',(11.0,4.2))
a1=data[:-1]
def values(k):
    return [w[k] for w in a1]
ax.loglog(values('deficit'),values('ambiguity'),lw=2,color=orange,label='Indistinguishable at one setting')
ax.loglog(values('deficit'),values('width'),lw=2,color=blue,label='Guaranteed width with two')
ax.set(xlabel='Deficit from the cosine bound',ylabel='Uncertainty in mean action at port one',title='Population data without sampling error')
ax.legend(fontsize=8.7)
for j,lab in enumerate(['plus','minus']):
    v=next(t for t in trials if t['case']==lab and t['n_per_setting']==32768)
    bx.plot([v['low'],v['high']],[j,j],color=blue,lw=6,solid_capstyle='round')
    bx.scatter(v['first'],j,color=orange,zorder=4,s=40)
bx.axvline(.375,color=gray,lw=1,ls='--')
bx.text(.377,.45,'Equal means',fontsize=9,color=gray)
bx.set(yticks=[0,1],yticklabels=['Source A','Source B'],ylim=(1.65,-.65),xlim=(.25,.50),
       xlabel='Mean action at port one',title='32,768 launches at each setting')
bx.plot([],[],color=blue,lw=4,label='Confidence interval')
bx.scatter([],[],color=orange,label='True mean')
bx.legend(fontsize=8.7,loc='lower center',ncol=2)
finish(fig,name)
