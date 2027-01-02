"""Cross-filter data with one calibrated reference. No inversion of the unknown state."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from math import sqrt,pi
rng=np.random.default_rng(70005)
def overlaps(w,p,x,tau):
    f=np.exp(1j*np.outer(tau,w))*np.sqrt(p)
    return abs(f@x.T)**2
def distance(x,y):
    return sqrt(max(0.,1-abs(np.vdot(x,y))**2))
rows=[]
for name,w,p in [('two',[0,1],[.5,.5]),('ladder',[0,1,2],[.2,.3,.5]),
                 ('irrational',[0,1,sqrt(2)],[.3,.3,.4]),
                 ('paired',[0,1,sqrt(2),1+sqrt(2)],[.1,.4,.3,.2]),
                 ('weak',[0,1,2],[.4,.6-1e-6,1e-6])]:
    w,p=np.array(w),np.array(p)
    d=len(w)
    gaps,idx=np.unique(np.round((w[:,None]-w).ravel(),12),return_inverse=True)
    D=len(gaps)
    # Generic step, no repeated nodes for the listed spectra.
    h=2*pi/(1.4*(max(gaps)-min(gaps)))
    tau=np.arange(D)*h
    V=np.exp(1j*np.outer(tau,gaps))
    assert np.linalg.matrix_rank(V)==D
    grid=np.linspace(-4,6,301)
    x=rng.normal(size=(100,d))+1j*rng.normal(size=(100,d))
    x/=np.linalg.norm(x,axis=1)[:,None]
    y=overlaps(w,p,x,tau)
    coef=np.linalg.solve(V,y)
    z=x*np.sqrt(p)
    summed=np.array([np.bincount(idx,weights=u.real,minlength=D)+1j*np.bincount(idx,weights=u.imag,minlength=D)
                     for u in (z[:,:,None]*z.conj()[:,None,:]).reshape(len(z),-1)])
    pred=np.exp(1j*np.outer(grid,gaps))@coef
    direct=overlaps(w,p,x,grid)
    err=max(abs(pred-direct).ravel())
    cerr=max(abs(coef-summed.T).ravel())
    assert err<1e-9 and cerr<1e-9
    # Ray at t and reference at t+tau evaluated independently.
    a=rng.uniform(-3,3,len(x))
    lab=x*np.exp(-1j*np.outer(a,w))
    R=np.sqrt(p)*np.exp(-1j*(a[:,None,None]+tau[None,:,None])*w)
    assert max(abs(abs(np.sum(R.conj()*lab[:,None,:],axis=2))**2-y.T).ravel())<1e-9
    rows.append(dict(case=name,d=d,delays=D,step=h,condition=np.linalg.cond(V),heldout_error=err,coeff_error=cerr))
save('onehistory-data',rows)
w=np.array([0.,1.])
t=np.linspace(0.,1.,201)
theta=pi/4+(2*t-1)*pi/6
x=np.stack([np.cos(theta),np.sin(theta)],axis=1)
jump=np.where(t[:,None]<.5,x[0],x[-1])
tau=np.arange(64)*2*pi/64
u=overlaps(w,[.5,.5],x,tau)
v=overlaps(w,[.5,.5],jump,tau)
assert max(abs(v-v[:,0:1]).ravel())<1e-9
assert max(abs(u[0]-(1+np.sin(2*theta))/2))<1e-9
# A moving co-rotating diagonal mixture escapes the same filters as a fixed pole.
R=np.exp(-1j*np.outer(tau,w))/sqrt(2)
mix=np.array([np.diag([1-r,r]) for r in t])
m=np.einsum('vi,tij,vj->tv',R.conj(),mix,R).real
assert max(abs(m-.5).ravel())<1e-9
# Missing third mode. The third phase changes independently, spoiling stationarity of the candidate.
c=np.stack([np.ones(len(t)),np.exp(-1j*t),np.exp(-1j*7*t*t)],axis=1)/sqrt(3)
ref=np.exp(-1j*(t[:,None,None]+tau[None,:,None])*np.array([0,1,2]))*np.sqrt([.5,.5,0.])
cross=abs(np.sum(ref.conj()*c[:,None,:],axis=2))**2
selfcheck=abs(np.sum(c[:-25].conj()*c[25:],axis=1))**2
assert max(abs(cross-cross[0]).ravel())<1e-9 and np.ptp(selfcheck)>.1
save('onehistory-controls',[dict(time=z,continuous=u[0,i],jump=v[0,i],mixture=m[i,0],
         missing=cross[i,0],distance=distance(x[0],x[i])) for i,z in enumerate(t)])
# A delay grid only sampling cosines cannot distinguish the two complex phases.
X=np.array([[1,1j],[1,-1j]])/sqrt(2)
ali=overlaps(w,[.5,.5],X,[0,pi,2*pi,pi/2])
assert max(abs(ali[:3,0]-ali[:3,1]))<1e-9 and abs(ali[3,0]-ali[3,1])>.99
save('onehistory-alias',[dict(tau=z,left=a,right=b) for z,(a,b) in zip([0,pi,2*pi,pi/2],ali)])
# A family of near-invisible traversals through the equator.
S=[]
for beta in [.5,.2,.1,.05,.02,.01,.005]:
    q=pi/4+(2*t-1)*beta
    X=np.stack([np.cos(q),np.sin(q)],axis=1)
    for r in [.5,.05,.0001]:
        match=overlaps(w,[r,1-r],X,tau)
        # For an unbalanced reference the diagonal term also changes.
        error=max(abs(match-match[:,0:1]).ravel())
        D=distance(X[0],X[-1])
        if r==.5:
            assert abs(error-np.sin(beta)**2)<1e-9 and D<=(1+sqrt(2))*sqrt(error)
        S.append(dict(beta=beta,first_weight=r,error=error,end_distance=D))
save('onehistory-resolution',S)
# Tiny reference component and a relative phase flip, no diagonal change.
weak=[]
for p in [.5,.1,.01,.001,.0001,1e-6,1e-10]:
    Y=np.stack([np.ones(len(t)),np.exp(1j*pi*t)],axis=1)/sqrt(2)
    q=overlaps(w,[p,1-p],Y,tau)
    err=np.max(abs(q-q[:,0:1]))
    assert abs(err-2*sqrt(p*(1-p)))<1e-9
    weak.append(dict(reference=p,error=err,end_distance=distance(Y[0],Y[-1])))
save('onehistory-weak',weak)
trials=[]
for name,r in [('null',.505),('alternative',.5+.4*(u[0,100]-u[0,0])-.005)]:
    N=2000
    risk=binom.sf(1099,N,r) if name=='null' else binom.cdf(1099,N,r)
    assert risk<.001
    x=rng.binomial(N,r,50000)
    se=sqrt(r*(1-r)/N/len(x))
    assert abs(x.mean()/N-r)<5*se
    trials.append(dict(case=name,N=N,cut=1100,risk=risk,rate=r,batches=len(x),mean=x.mean()/N,
                       se=se,reject=np.mean(x>=1100)))
save('onehistory-trials',trials)
fig,(a,b)=figure('onehistory','One reference can miss the state and still constrain its motion',(10.5,4))
a.plot(t,u[0],color=orange,label='continuous switch')
a.plot(t,v[0],color=blue,ls='--',label='discontinuous jump')
a.scatter([0,1],[.75,.75],color=green,zorder=4)
a.set(xlabel='elapsed time',ylabel='simultaneous match',ylim=(.65,1.03))
a.legend(loc='lower center',fontsize=9,ncol=2)
b.loglog([r['error'] for r in S if r['first_weight']==.5],[r['end_distance'] for r in S if r['first_weight']==.5],
         'o-',color=orange,label='continuous switch')
b.loglog([r['error'] for r in weak],[r['end_distance'] for r in weak],'s--',color=blue,label='weak reference component')
b.set(xlabel='largest change of a pair intensity',ylabel='distance in the moving frame',ylim=(.005,3))
b.legend(loc='lower right',fontsize=9)
finish(fig,'onehistory')
