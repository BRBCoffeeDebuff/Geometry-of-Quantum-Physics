"""All settings matter. Fixed credits with an independent later choice."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from itertools import product
rng=np.random.default_rng(81014)
name="otherquestion"
c=2**-.5
l,h=(1-c)/2,(1+c)/2
X=np.fliplr(np.eye(2))
Z=np.diag([1.,-1.])
S=[c*(t*X-Z) for t in [1,-1]]
plus=np.array([np.linalg.eigh(B)[1][:,-1] for B in S])
probes=[(tag,np.linalg.eigh(bit*B)[1][:,-1])
        for tag,(B,bit) in zip(['plus1','minus1','plus2','minus2'],product(S,[1,-1]))]
states=[('opposite',[0.,1.]),('target',[1.,0.])]+probes
def probabilities(v):
    return np.clip(abs(plus@np.array(v))**2,0,1)
def price(p,q,weight=.5):
    return min(weight,1-weight)*max(p.sum()-1,0)*max(1-q.sum(),0)
def LP(p,q,n,weight=.5,knots=True):
    A=np.linspace(0,1,n+1)
    if knots:
        A=np.unique(np.r_[A,1-q[0],q[1]])
    A=np.repeat(A,4)
    answers=np.tile(list(product([0,1],repeat=2)),(len(A)//4,1))
    store=np.column_stack([A,1-A])
    need=np.where(answers,1-q,q)
    held=np.where(answers,store,1-store)
    diff=np.maximum(need-held,0)
    J=np.array([weight,1-weight])
    def cost(v):
        res=linprog(v@J,A_eq=np.vstack([np.ones(len(A)),answers.T]),b_eq=np.r_[1,p],
                    bounds=(0,None),method="highs")
        assert res.success
        return res.fun
    return cost(diff),cost((diff>=(1-q.sum())/2-1e-11).astype(float))
data=[]
grid=[]
for tag,v in states:
    p=probabilities(v)
    q=np.full(2,l)
    for n in [5,10,20,40,80,160]:
        opt,large=LP(p,q,n)
        wrong,_=LP(p,q,n,knots=False)
        exact=price(p,q)
        assert abs(exact-opt)<1e-9 and abs(c*large-exact)<1e-9
        grid.append(dict(state=tag,steps=n,plain=wrong,knots=opt,tail=large,exact=exact))
    data.append(dict(state=tag,p1=p[0],p2=p[1],rate=p.mean(),minimum_mean=opt,
                     minimum_tail=large))
checks=[]
for i in range(128):
    A=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
    W=np.linalg.qr(A)[0]
    v=W[:,0]
    p=probabilities(v)
    U=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
    assert max(abs(abs((plus@U.conj().T)@(U@v))**2-p))<1e-9
    q=rng.dirichlet(np.ones(3))[:2]
    w=rng.uniform(.05,.95)
    a,t=LP(p,q,19,w)
    assert max(abs(a-price(p,q,w)),abs(a-t*(1-q.sum())))<1e-9
    checks.append(dict(case=i,p1=p[0],p2=p[1],credit1=q[0],credit2=q[1],weight=w,
                       optimum=a,bound=price(p,q,w),tail=t))

trials=[]
for tag,v in states:
    p=probabilities(v)
    N=320000
    u=rng.random(N)
    first=u<p[0]
    second=u>=1-p[1]
    A=np.where(first,h,np.where(second,l,.5))
    j=rng.integers(2,size=N)
    win=np.where(j==0,first,second)
    for model in ['minimum','unfunded','withhold','late_leak','surplus','reprogram','ordinary']:
        left,right=A,1-A
        credit=np.full(N,l)
        y=win
        if model=='ordinary':
            # Projective answer independent of the reserve. A separate drive pays the shortfall.
            y=rng.random(N)<p[j]
            left=right=np.full(N,.5)
        if model=='late_leak':
            left=np.where(j==0,h,l)
            right=1-left
        if model=='surplus':
            left=right=np.full(N,h)
        if model=='reprogram':
            left=u
            right=1-u
            credit=p[j]
            y=np.where(j==0,left,right)>1-credit
        if model=='withhold':
            y=win&~(first&second&(j==1))
        need=np.where(y,1-credit,credit)
        stored=np.where(y^(j==1),left,right)
        debt=np.maximum(need-stored,0)
        fail=(debt>1e-10)&(model=='unfunded')
        extra=np.where(fail,0.,debt)
        paid=y&~fail
        score=paid*np.maximum(0,1-extra/c)
        trials.append(dict(state=tag,controller=model,n=N,plus=y.mean(),p1=y[j==0].mean(),
                       p2=y[j==1].mean(),miss=fail.mean(),mean_extra=extra.mean(),
                       big=np.mean(extra>=c/2),credited=score.mean(),sampling_se=score.std()/np.sqrt(N)))
        if model=='minimum':
            assert abs(extra.mean()-price(p,np.full(2,l)))<.004
            assert abs(score.mean()-min(.5,p.mean()))<.004
        if model in ['late_leak','surplus','reprogram']:
            assert max(debt)<1e-10 and abs(y.mean()-p.mean())<.004
        if model in ['ordinary','withhold','minimum','unfunded']:
            assert score.mean()<=.504
risk=[]
for n in [100,150,250,500]:
    risk.append(dict(n=n,cap=.5,ideal=h,cut=(.5+h)/2,bias=.03,
                  tail=np.exp(-2*n*((h-.5)/2-.03)**2)))
for key,table in [('data',data),('grid',grid),('checks',checks),('trials',trials),('risk',risk)]:
    save(name+'-'+key,table)
fig,(a,b)=figure(name,'The question the calibration left out',(11.1,4.35))
t=np.linspace(0,2*np.pi,401)
p=np.array([probabilities([np.cos(x/2),np.sin(x/2)]) for x in t])
deg=np.rad2deg(t)
a.plot(deg,p[:,0],color=blue,label='Question 1')
a.plot(deg,p[:,1],color=green,label='Question 2')
a.plot(deg,p.mean(1),color=orange,lw=2,label='Fair average')
a.axhline(.5,color=gray,ls='--')
a.fill_between(deg,.5,p.mean(1),where=p.mean(1)>.5,color=orange,alpha=.15)
a.set(xlim=(0,360),xticks=[0,90,180,270,360],xlabel='Preparation angle on the sphere (degrees)',
      title='Full qubit predictions',ylabel='Probability of plus',ylim=(-.03,1.23))
a.legend(fontsize=8,ncol=3,loc='upper center')
b.fill_between(deg,c*np.maximum(0,p.mean(1)-.5),color=blue,alpha=.16)
b.plot(deg,c*np.maximum(0,p.mean(1)-.5),color=blue)
b.scatter([135,180,225],[c/4,.25,c/4],color=orange,s=30,zorder=4)
b.set(xlim=(0,360),xticks=[0,90,180,270,360],xlabel='Preparation angle on the sphere (degrees)',
      ylim=(0,.31),title='Least extra supply for complete payments',ylabel='Mean extra pulses per launch')
b.annotate('Opposite pole',xy=(180,.25),xytext=(180,.27),ha='center')
finish(fig,name)
print(data,risk[2])
