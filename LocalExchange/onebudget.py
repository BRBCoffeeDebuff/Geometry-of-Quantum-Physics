"""All-launch reserve cap, plus-only discrimination and the compressed upper bound."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import differential_evolution
rng=np.random.default_rng(81012)
c=2**-.5
l,h=(1-c)/2,(1+c)/2
s,z=np.sqrt([l,h])
p=np.array([[s,z],[s,-z]])
name='onebudget'
def trace(A):
    return np.trace(A).real
def pure(x):
    return np.outer(x,x.conj())
def adj(x):
    return x.conj().T
def positive(A):
    v,W=np.linalg.eigh(A)
    B=W[:,v>1e-10]
    return B@adj(B)
def state(n):
    X=rng.normal(size=(3,n))+1j*rng.normal(size=(3,n))
    return X@adj(X)/trace(X@adj(X))
def lower(O):
    return (1-np.sqrt(1-.5*O))/2
def line(O):
    return l+(O-1)/(8*c)
checks=[]
for n in [1,2,3]:
    slack=[]
    for i in range(512):
        t,u=state(n),state(n)
        X,Y=[np.kron(a,pure(v)) for a,v in zip([t,u],p)]
        val=(1-trace(positive(X-Y)@(X-Y)))/2
        O=trace(t@u)
        slack.append(val-lower(O))
        assert val>=lower(O)-1e-9 and lower(O)>=line(O)-1e-10
    checks.append(dict(tag_rank=n,reps=len(slack),min_gap=min(slack),max_gap=max(slack)))
data=[]
trials=[]
N=300000
for overlap in [0,.04,.25,.5,.75,.90,.95,1.]:
    t,u=np.array([1.,0.]),np.sqrt([overlap,1-overlap])
    V=np.stack([np.kron(a,b) for a,b in zip([t,u],p)])
    X,Y=map(pure,V)
    A=positive(X-Y)
    pr=np.sum((V@A)**2,axis=1)
    exact=(1-pr[0]+pr[1])/2
    coincidence=np.linalg.norm(np.outer(t,u)-np.outer(u,t))**2/4
    assert abs(exact-lower(overlap))<1e-9
    data.append(dict(overlap=overlap,measured=exact,helstrom=lower(overlap),
         tangent=line(overlap),coincidence=coincidence,pooled=exact/2+coincidence/(8*c)))
    # Helstrom port -> reserves at or on either side of the threshold.
    i=rng.integers(2,size=N)
    g=(rng.random(N)>=pr[i]).astype(int)
    j=rng.integers(2,size=N)
    tap=rng.random(N)<coincidence
    for model in ['allocated','ties','midpoint','excess','label']:
        choice=i if model=='label' else g
        high=.93 if model!='ties' else h
        amount=np.where(choice==0,high,1-high)
        R=np.where(i==0,amount,1-amount)
        if model=='midpoint':
            R=np.full(N,.5)
        if model=='excess':
            R=np.full(N,h)
        # The receiver attempts every matched plus sign. Count any nominal
        # shortfall of at least half the incompatibility gap as a failure.
        loss=(i==j)&(R<=.5)
        H=loss.astype(float)+tap/(8*c)
        prediction=dict(excess=0.,label=0.,midpoint=.5).get(model,exact/2)
        assert abs(prediction-loss.mean())<.004
        trials.append(dict(overlap=overlap,model=model,n=N,loss=loss.mean(),expected=prediction,
            score=H.mean(),se=H.std(ddof=1)/np.sqrt(N)))
def caps(r,t):
    return np.array([(l*r-t*t)/(l*h+l*r-c*t),(h*(1-r)-t*t)/(h*l+h*(1-r)-c*t)])
beta=(4*np.sqrt(2)-5)/9
target=.5+np.sqrt(2)/6
def objective(y):
    r,x=y
    return -np.minimum(caps(r,x*np.sqrt(l*r)),[.5,1]).mean()
opt=differential_evolution(objective,[(0,.5),(-1,1)],seed=81012,tol=1e-12)
assert opt.success and abs(opt.fun+target)<1e-9
grid=[]
for n in [50,100,250,500,1000]:
    r=np.linspace(0,.5,n+1)[:,None]
    t=np.linspace(-1,1,n+1)[None,:]*np.sqrt(l*r)
    A,D=caps(r,t)
    slack=(.5*beta+.5+np.sqrt(2)/3+4*(np.sqrt(2)-1)*(r-.5)/9)-(beta*A+D)
    assert slack.min()>-1e-10
    grid.append(dict(n=n,maximum=np.max((np.minimum(.5,A)+D)/2),upper=target,
        min_tangent_slack=np.min(slack),fit=-opt.fun))
# Test a saturation attempt with orthogonal plus tags. Minus tag
# components along both plus tags are fixed by their cross amplitudes.
B=np.array([[l,.25],[.25,.5]])
q=np.array([z,-s])
v=np.linalg.solve(np.eye(2)-B,q)
D=1/(v@q)
R=np.diag([1.,-1.])
other=np.sqrt(D/2)*(p[1]@v)/(p[1]@q)
own=np.sqrt(2*D)-other
need=D*(v@(np.eye(2)-B-R@B@R)@R@v)/(q@R@q)
possible=1-(own-other)**2
assert need>possible+1e-4
bad=[dict(plus=.5,minus=D,own=own,other=other,required=need,maximum=possible)]
risk=[]
for n in [1000,3000,6000,10000]:
    risk.append(dict(n=n,floor=l/2,cut=l/4,bias=.008,
        tail=np.exp(-2*n*((l/4-.008)/(1+1/(8*c)))**2)))
for key,rows in [('data',data),('trials',trials),('checks',checks),
                 ('grid',grid),('failed',bad),('risk',risk)]:
    save(name+'-'+key,rows)
fig,(a,b)=figure(name,'Which pad must be ready before the choice?',(11.2,4.25))
o=np.linspace(0,1,200)
a.plot(o,lower(o),label='Least binary error',color=blue)
a.plot(o,line(o),ls='--',color=green,label='Line for the paired test')
a.scatter([r['overlap'] for r in data],[r['measured'] for r in data],color=orange,s=24)
a.set(xlabel='Overlap of the extra modes',ylabel='Error probability',
      title='The two plus calibrations',ylim=(-.015,.196))
a.legend(fontsize=8)
for tag,label,col in [('allocated','One pulse',blue),('label','Preparation label leaked',orange)]:
    rs=[r for r in trials if r['model']==tag]
    b.plot([r['overlap'] for r in rs],[r['score'] for r in rs],'.-',label=label,color=col)
b.axhline(l/2,ls='--',color=gray,label='Lower bound')
b.set(xlabel='Overlap of the extra modes',ylabel='Mean score per pair',
      title='Include an independent overlap reading',ylim=(-.006,.116))
b.legend(fontsize=8)
finish(fig,name)
print(checks,risk[2],bad)
