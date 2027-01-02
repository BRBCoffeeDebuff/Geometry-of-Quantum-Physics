"""Two delay energy requirements, with arbitrary loss in the comparison class."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import minimize_scalar,linprog
rng=np.random.default_rng(64008)
tau=np.pi/2.2
def cost(x,y):
    return np.where(y>=2*x,y,4*x*x/np.where(y>=2*x,1,4*x-y))
def phase(x,y):
    def required(t):
        return max(x/np.cos(t/2)**2,y/np.sin(t)**2)
    if not y:return x
    return min(required(np.pi/2),minimize_scalar(required,bounds=(0,np.pi/2),
                 method='bounded',options={'xatol':1.e-14}).fun)
def merge(vals,probs):
    x=np.concatenate([np.ravel(a) for a in vals])
    p=np.concatenate([np.ravel(a) for a in probs])
    x,u=np.unique(x,return_inverse=True)
    p=np.bincount(u,weights=p)
    assert abs(p.sum()-1)<1.e-11
    return x,p/p.sum()
def laws(n,eff):
    f=1+.2*(np.arange(n)+.5)/n
    plus=eff*np.cos(tau*f/2)**2/n
    minus=eff/n-plus
    long=eff*np.sin(tau*f)**2/n
    z=.02+.95*(1-eff)+.03*(1-eff)**2
    k=.95+.06*(1-eff)
    # Two detected marks in the same port add. Different ports give a maximum.
    v=f[:,None]+f
    x=merge([0.,f,v,np.maximum(f[:,None],f)],
        [z,k*(plus+minus),.03*(np.outer(plus,plus)+np.outer(minus,minus)),.06*np.outer(plus,minus)])
    q=1-long.sum()
    y=merge([0.,f,v],[.02+.95*q+.03*q*q,(.95+.06*q)*long,.03*np.outer(long,long)])
    return x,y
def quantile(x,p,y,q):
    a,b=np.cumsum(p),np.cumsum(q)
    a[-1]=1;b[-1]=1
    grid=np.unique(np.clip(np.r_[0,a,b],0,1))
    t=(grid[1:]+grid[:-1])/2
    return np.diff(grid)@cost(x[np.searchsorted(a,t)],y[np.searchsorted(b,t)])
def transport(x,p,y,q):
    M=np.ones((len(p),len(q)))
    A=np.vstack((np.kron(np.eye(len(p)),M[:1]),np.kron(M[:,0],np.eye(len(q)))))
    z=linprog(cost(x[:,None],y).ravel(),A_eq=A,b_eq=np.r_[p,q],method='highs',
              options={'primal_feasibility_tolerance':1.e-10,'dual_feasibility_tolerance':1.e-10})
    assert z.success
    return z.fun
checks=[];steps=[];data=[];samples=[]
for x in (0,.1,.5,1.,1.7,3.):
    for y in (0,.3,1.,1.5,2.,2.2,4.):
        e=phase(x,y);c=cost(x,y).item()
        assert abs(e-c)<1.e-7
        checks.append(dict(x=x,y=y,formula=c,phase=e,error=abs(e-c)))
def stats(x,p,y,q,budget):
    X,Y=x@p,y@q
    return dict(mean_short=X,mean_long=Y,linear=(8*X+4*Y)/9,means=cost(X,Y).item(),
                sorted=quantile(x,p,y,q),budget=budget,margin=(8*X+4*Y)/9-budget)
def records(eff,d,N=100000):
    n=rng.choice([0,1,2],p=[.02,.95,.03],size=N)
    launch=np.repeat(np.arange(N),n)
    w=rng.uniform(1,1.2,n.sum())
    z=np.exp(-1j*d*tau*w)
    port=rng.random(len(w))<abs((1-z)/2)**2
    detected=rng.random(len(w))<eff
    a,b=[np.bincount(launch,weights=w*detected*arm,minlength=N) for arm in (~port,port)]
    samples.append(dict(eff=eff,passes=d,N=N,vacuum=sum(n==0),single=sum(n==1),double=sum(n==2),
            none=sum((a+b)==0),plus_only=sum((a>0)&(b==0)),minus_only=sum((a==0)&(b>0)),both=sum((a*b)>0)))
    return np.mean(np.minimum(2.4,np.maximum(a,b) if d==1 else b))
for eff in (1.,.85,.70):
    x=np.arange(2);p=np.array([1-eff,eff])
    data.append(dict(source='line',eff=eff,**stats(x,p,x,p,1.),sample_margin=''))
    prev=None
    for n in (4,8,16,32,64,128,256,512):
        (x,p),(y,q)=laws(n,eff)
        row=stats(x,p,y,q,1.111)
        val=row['sorted']
        lp=transport(x,p,y,q) if n<=8 else ''
        if n<=8:assert abs(val-lp)<1.e-7
        change=abs(val-prev) if prev is not None else 0
        steps.append(dict(n=n,eff=eff,sorted=val,change=change,lp=lp,linear=row['linear']))
        prev=val
    assert change<1.e-6,change
    data.append(dict(source='band',eff=eff,**row,sample_margin=(8*records(eff,1)+4*records(eff,2))/9-1.111))
for label in ('powered','unmatched'):
    # Unit supply sends one retained unit to the larger short port and one
    # to the long minus. Achievable only by breaking the stated assumptions.
    u=np.exp(1j*np.pi/3) if label=='powered' else 1.
    v=u*u if label=='powered' else -1.
    supplied=.25 if label=='powered' else 0.
    short=max(abs((1+u)/2)**2,abs((1-u)/2)**2)+supplied
    long=abs((1-v)/2)**2+supplied
    assert max(abs(short-1),abs(long-1))<1.e-12
    t=np.array([1.])
    data.append(dict(source=label,eff=1,**stats(np.array([short]),t,np.array([long]),t,1.),sample_margin=''))
save('minpower-data',data);save('minpower-phase',checks);save('minpower-steps',steps);save('minpower-trials',samples)
fig,(a,b)=figure('minpower','What must arrive to supply two different readings?',size=(10.4,3.85))
t=np.linspace(.21,np.pi/2,400)
for v,lab,c in [(1/np.cos(t/2)**2,'Supply for short reading',blue),(1/np.sin(t)**2,'Supply for long reading',orange)]:
    a.plot(t,v,label=lab,c=c)
a.scatter([np.pi/3],[4/3],c=green,s=40,zorder=4)
a.set(xlabel='Phase on one traversal (radians)',ylabel='Incident energy for one unit retained',ylim=(.9,2.55))
a.legend(fontsize=8)
e=np.linspace(0,1)
b.plot(e,e*4/3,color=blue,label='One excitation, one frequency')
b.axhline(1,color=gray,ls=':',label='Available mean energy')
b.scatter([r['eff'] for r in data if r['source']=='band'],[r['sorted']/r['budget'] for r in data if r['source']=='band'],
          c=orange,label='Finite band and imperfect source',zorder=5)
b.set(xlabel='Probability of capturing each excitation',ylabel='Minimum supply / available mean',xlim=(.5,1.02),ylim=(.56,1.52))
b.legend(loc='upper left',fontsize=8)
finish(fig,'minpower')
print(data[3])
