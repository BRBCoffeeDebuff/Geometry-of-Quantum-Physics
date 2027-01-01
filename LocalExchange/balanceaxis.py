"""Use one physical preload as a chord coordinate. Then change planes."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.optimize import linprog
from scipy.sparse import kron,eye
from scipy.stats import binom
rng=np.random.default_rng(80026)
name='balanceaxis'
N=320000
# A fixed normal k. Use vectors in the perpendicular two-dimensional plane.
def turn(a):
    return np.stack([-a[:,1],a[:,0]],axis=1)
def vec(a):
    return np.stack([np.cos(a),np.sin(a)],axis=1)
v=np.sqrt(rng.random(N))
phi=rng.uniform(0,2*np.pi,N)
s=vec(np.zeros(N))
z=v*np.sin(phi)
w=np.sqrt(1-z*z)
ell=v*np.cos(phi)
x=s*np.sqrt(1-v*v)[:,None]+turn(s)*ell[:,None]
R=.5+.5*ell/w
hist=[]
last=np.zeros(N,dtype=bool)
for i in range(9):
    if i==0:
        a=vec(np.full(N,np.arccos(.4)))
    elif i==1:
        a=-s
    else:
        a=vec(np.where(last,-.62*i,.39*i))
    flip=np.where((a*turn(s)).sum(axis=1)<0,-1,1)
    b=a*flip[:,None]
    q=np.clip((1+(s*b).sum(axis=1))/2,0,1)
    who=(x@np.array([1.,0.]))*b[:,0]+x[:,1]*b[:,1]>0
    assert np.all(who==(R+q>=1))
    pay=np.where(who,1.,-1.)
    reported=pay*flip
    assert np.all((reported>0)==((x*a).sum(axis=1)>0))
    rest=R+q-who
    other=1-R+1-q-(~who)
    assert min(rest.min(),other.min())>=-1e-11 and max(abs(rest+other-1))<1e-12
    h=np.where(who,q,1-q)
    R2=(rest-np.where(who,0,q))/h
    cost=np.abs(R2-rest)
    new=b*pay[:,None]
    ell2=w*(2*R2-1)
    x=new*np.sqrt(np.maximum(0,w*w-ell2*ell2))[:,None]+turn(new)*ell2[:,None]
    hist.append(dict(i=i,N=N,physical_A=who.mean(),expected=q.mean(),positive=(reported>0).mean(),
       projector=np.mean((1+(s*a).sum(axis=1))/2),balance=R2.mean(),after_cost=cost.mean(),
       expected_cost=np.mean(q*(1-q)),before_cost=0.,min_store=min(rest.min(),other.min())))
    assert abs(who.mean()-q.mean())<.004 and abs(cost.mean()-np.mean(q*(1-q)))<.002
    R,s,last=R2,new,reported>0
# Independent check: transportation between the four arrow sectors and the reserve.
grid=[]
for m in [8,32,128,512]:
    r=(np.arange(m)+.5)/m
    due=np.array([[1,1],[1,-1],[-1,1],[-1,-1]])[:,:,None]
    deficit=np.maximum(0.,(.5-r)*due)
    M=np.ones((1,m))
    from scipy.sparse import vstack
    constraints=vstack([kron(eye(4),M),kron(np.ones((1,4)),eye(m))])
    for gate in [-1.,0.,.08,.125,.2,.3]:
        cost=(deficit if gate<0 else deficit>gate).mean(axis=1)
        fit=linprog(cost.ravel(),A_eq=constraints,b_eq=np.r_[np.full(4,.25),np.full(m,1/m)],
                    method='highs')
        answer=1/32 if gate<0 else max(.25-gate,0.)
        assert fit.success and abs(fit.fun-answer)<=1/m+1e-9
        grid.append(dict(n=m,cut=gate,minimum=fit.fun,predicted=answer))
# Arbitrary preload correlations with x, chosen before the independent axis.
X=np.sqrt(rng.random(N))
a=rng.uniform(0,2*np.pi,N)
P=X*np.cos(a)
Q=X*np.sin(a)
A=np.sign(P)
B=np.sign(Q)
C=(A!=B)
J=rng.integers(2,size=N)
chosen=np.where(J==0,A,B)
V=rng.random(N)
Ropt=.5+.25*A*(~C+V)
# Alternative fixed-plane reserve. Other plane often needs extra energy.
Rcord=.5+.5*P/np.sqrt(1-Q*Q)
data=[]
trials=[]
for case,R,winner in [('coupled',Ropt,chosen),('one_chord',Rcord,chosen),
                       ('independent',V,chosen),('pure_qubit',V,rng.choice([-1,1],N)),
                       ('fixed_centre',np.full(N,.5),chosen),
                       ('balance_only',V,np.sign(V-.5))]:
    lack=np.maximum(0.,winner*(.5-R))
    trials.append(dict(model=case,n=N,fraction_A=np.mean(winner>0),mean_R=R.mean(),
                       mismatch=(lack>0).mean(),mean=lack.mean(),guarded=(lack>.125).mean()))
    for gate in np.arange(0,.501,.0125):
        data.append(dict(model=case,cut=gate,above=np.mean(lack>gate),
                         bound_uniform_sign=max(0,.25-gate)))
    if case=='coupled':
        assert abs(lack.mean()-1/32)<.002 and abs((lack>.125).mean()-.125)<.004
    if case=='pure_qubit':
        assert abs((lack>.125).mean()-.375)<.004
risks=[dict(n=400,limit=12,sign_low=.10,balance_high=.005,
       false_sign=binom.cdf(12,400,.10),false_balance=binom.sf(12,400,.005))]
for key,vals in [('data',data),('trials',trials),('planar',hist),('grid',grid),('risk',risks)]:
    save(name+'-'+key,vals)
fig,(a,b)=figure(name,'Can the chosen pad afford one whole pulse?',(11.15,4.5))
i=np.arange(1,10)
a.bar(i,[d['after_cost'] for d in hist],color=blue,label='after payment')
a.scatter(i,[d['expected_cost'] for d in hist],color=orange,label='planar prediction',zorder=4)
a.set(xlabel='Reading within a fixed plane',ylabel='Mean transfer in pulse units',ylim=(0,.32))
a.legend(fontsize=8,ncol=2)
for case,lab,col in [('coupled','least deficit',blue),('one_chord','one chord',orange),
                     ('pure_qubit','independent meter',gray),('balance_only','balance only',green)]:
    rows=[d for d in data if d['model']==case]
    b.plot([d['cut'] for d in rows],[100*d['above'] for d in rows],color=col,label=lab)
b.axvline(.125,ls=':',color=gray)
b.set(xlabel='Deficit threshold in pulse units',ylabel='Launches above threshold (%)')
b.legend(fontsize=8)
finish(fig,name)
print(trials[:2],risks)
