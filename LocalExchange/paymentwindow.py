"""Lossless action balance with ordered registration windows and rate-limited payments."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from scipy.stats import binom
name='paymentwindow'
rng=np.random.default_rng(77019)
def envelope(A,R,left,right):
    # Rows t, columns s. The endpoint values include due and exclude just released.
    m=len(A)
    i=np.arange(m)
    due=np.searchsorted(right,i,side='right')
    open_=np.searchsorted(left,i,side='left')
    speed=np.maximum(R[:,None]-R[None,:],0)
    def excess(x,y):
        return np.max(x[:,None]-y[None,:]-speed)
    f,p,q,z=excess(due,open_),excess(due,A),excess(A,open_),excess(A,A)
    return f,p,q,z,max(p+q,z)
def allocate(A,R,left,right,dump=False):
    # Separate variables for each job in each interval. No cumulative formula used.
    k=len(A)-1
    n=len(left)
    slots=[(j,i) for j in range(n) for i in range(left[j],right[j])]
    if dump: slots+=[(-1,i) for i in range(k)]
    cost=np.r_[0,1,np.zeros(len(slots))]
    rows=[]
    rhs=[]
    eq=np.zeros((n,len(cost)))
    for a,(j,i) in enumerate(slots):
        if j>=0: eq[j,2+a]=1
    for t in range(k+1):
        charge=np.r_[1.,0.,[-float(i<t) for j,i in slots]]
        rows.extend([-charge,charge-np.eye(1,len(cost),1)[0]])
        rhs.extend([A[t],-A[t]])
        if t<k:
            rows.append(np.r_[0.,0.,[float(i==t and j>=0) for j,i in slots]])
            rhs.append(R[t+1]-R[t])
    out=linprog(cost,A_ub=rows,b_ub=rhs,A_eq=eq if n else None,b_eq=np.ones(n) if n else None,
                method='highs',options={'primal_feasibility_tolerance':1e-9})
    assert out.status in (0,2)
    return np.inf if out.status else out.fun
def flat(times,width=.12,power=10.,refine=1):
    t=np.array(times)
    a,b=t-width,t+width
    u=np.unique(np.round(np.r_[a,b,0.,1.,-.3,1.3],12))
    v=np.unique(np.r_[u,np.linspace(u[:-1],u[1:],refine,endpoint=False).ravel()])
    l=np.searchsorted(v,np.round(a,12))
    r=np.searchsorted(v,np.round(b,12))
    return v,2*np.clip(v,0,1),power*(v+.3),l,r
cases=[]
for desc,t,w,P in [('first close pair',[.10,.30],.12,10),('centred close pair',[.44,.56],.12,10),
                   ('distant pair',[.02,.98],.12,10),('middle spacing',[.25,.75],.12,10),
                   ('coincident',[.5,.5],.12,10),('too slow',[.5,.5],.12,6),
                   ('longer allowance',[.5,.5],.22,10),('short allowance',[.1,.3],.06,10)]:
    v,A,R,l,r=flat(t,w,P)
    F,p,q,z,B=envelope(A,R,l,r)
    val=allocate(A,R,l,r)
    assert (F>1e-8 and np.isinf(val)) or abs(val-B)<1e-8
    cases.append(dict(case=desc,t1=t[0],t2=t[1],width=w,rate=P,instant_capacity=1+abs(2*(t[1]-t[0])-1),
                    time_defect=F,need_initial=p,need_room=q,burst=z,capacity='' if F>1e-8 else B,
                    lp=val if np.isfinite(val) else '',with_dump=allocate(A,R,l,r,True) if np.isfinite(val) else ''))
save(name+'-data',cases)
checks=[]
for kind,A,R,l,r in [('zero light',[0,0,0],[0,1,2],[0],[2]),('no payments',[0,1,2],[0,1,2],[],[]),
                     ('burst',[0,0,2,2],[0,1,1.2,3],[0,0],[3,3]),('singleton',[0,.3,1],[0,1,2],[0],[2]),
                     ('zero length',[0,.3,1],[0,1,2],[1],[1])]:
    A,R=np.array(A),np.array(R)
    F,p,q,z,B=envelope(A,R,l,r)
    y=allocate(A,R,l,r)
    assert (F>1e-8 and np.isinf(y)) or abs(y-B)<1e-8
    checks.append(dict(kind=kind,rate_defect=F,initial=p,headroom=q,burst=z,cap=B if np.isfinite(y) else '',
                       lp=y if np.isfinite(y) else ''))
save(name+'-examples',checks)
tests=[]
for n in [1,2,4,7]:
    maxerr=0.
    failures=0
    for _ in range(100):
        l=np.sort(rng.integers(0,10,n))
        r=np.sort([rng.integers(j+1,13) for j in l])
        A=np.r_[0,np.cumsum(rng.integers(0,13,12))]/16
        R=np.r_[0,np.cumsum(rng.integers(0,30,12))]/16
        F,p,q,z,B=envelope(A,R,l,r)
        v=allocate(A,R,l,r)
        if F>1e-8:
            assert np.isinf(v)
            failures+=1
        else:
            maxerr=max(maxerr,abs(B-v))
    assert maxerr<1e-8
    tests.append(dict(marks=n,tests=100,impossible=failures,feasible=100-failures,largest_error=maxerr))
save(name+'-checks',tests)
mesh=[]
for refin in [1,2,4,8,16]:
    for times in [[.1,.3],[.5,.5],[.02,.98]]:
        v,A,R,l,r=flat(times,refine=refin)
        val=allocate(A,R,l,r)
        results=envelope(A,R,l,r)
        assert abs(val-results[-1])<1e-8
        mesh.append(dict(t1=times[0],t2=times[1],refine=refin,knots=len(v),capacity=val))
save(name+'-mesh',mesh)

# Samples are ideal quantum times. No binning, no deletion of close arrivals.
angles=np.sort(rng.random((262144,2)),axis=1)
sep=np.diff(angles,axis=1).ravel()
selected=((sep>.05)&(sep<.13))|(sep>.87)
needed=np.maximum.reduce([1-2*(angles[:,0]+.12),2-2*(angles[:,1]+.12),np.zeros(len(sep))])
needed+=np.maximum.reduce([2*(angles[:,0]-.12),2*(angles[:,1]-.12)-1,np.zeros(len(sep))])
assert min(needed[selected])>1.25
for j in range(200):
    v,A,R,l,r=flat(angles[j])
    assert abs(needed[j]-envelope(A,R,l,r)[-1])<1e-9
samp=[]
for j in [1024,16384,len(sep)]:
    samp.append(dict(n=j,alarm=selected[:j].mean(),analytic=.95**2-.87**2+.13**2,
                 incompatible=(needed[:j]>1.25).mean(),instant_incompatible=(1+abs(2*sep[:j]-1)>1.25).mean()))
save(name+'-samples',samp)
p0=.015
p=(.93**2-.89**2+.11**2)*.79**2
N=1000
cut=int(binom.isf(.001,N,p0))+1
trials=[]
for desc,w in [('null ceiling',p0),('additive loss budget',p-.015),('independent replacements',p*.985),
               ('ideal timestamps and detection',.95**2-.87**2+.13**2)]:
    b=rng.binomial(N,w,50000)
    trials.append(dict(case=desc,N=N,p=w,cut=cut,reject=binom.sf(cut-1,N,w),miss=binom.cdf(cut-1,N,w),
                      synthetic=np.mean(b>=cut)))
save(name+'-trials',trials)
fig,(ax,bx)=figure(name,'How long can the meter take to pay for a flash?',(11.6,4.2))
v,A,R,l,r=flat([.1,.3])
D=np.searchsorted(r,np.arange(len(v)),side='right')
E=np.searchsorted(l,np.arange(len(v)),side='left')
F,p,q,z,B=envelope(A,R,l,r)
upper=np.minimum(E,A+p)
tt=np.linspace(-.1,1.1,1201)
# The cumulative arrival curve must also constrain the interpolated witness.
release=np.minimum(np.min(upper[:,None]+10*np.maximum(tt[None,:]-v[:,None],0),axis=0),
                   2*np.clip(tt,0,1)+p)
bal=p+2*np.clip(tt,0,1)-release
assert min(bal)>-1e-9 and max(bal)<B+1e-9
for i,t in enumerate([.1,.3]):
    ax.axvspan(t-.12,t+.12,color=orange,alpha=.12,label='Allowed time' if i==0 else None)
    ax.axvline(t,ls=':',color=orange)
ax.plot(tt,release,label='Paid out',color=blue)
ax.plot(tt,bal,label='In store',color=green)
ax.axhline(B,color=gray,ls='--',label='Capacity 1.16')
ax.set(xlabel='Time in microseconds',ylabel='Action units',title='Two marks at 0.10 and 0.30 μs',ylim=(-.1,2.72))
ax.legend(fontsize=8,ncol=2,loc='upper right')
z=np.linspace(0,1,241)
x,y=np.meshgrid(z,z)
cost=np.maximum.reduce([1-2*(x+.12),2-2*(y+.12),np.zeros_like(x)])+np.maximum.reduce([2*(x-.12),2*(y-.12)-1,np.zeros_like(x)])
cost[x>y]=np.nan
im=bx.pcolormesh(z,z,cost,cmap='viridis',shading='auto',vmin=0,vmax=1.8)
bx.contour(z,z,cost,levels=[1.25],colors='white',linewidths=1.7)
bx.text(.70,.22,'White line\ncapacity 1.25',ha='center',fontsize=9,color=gray)
bx.set(xlabel='First mark (μs)',ylabel='Second mark (μs)',title='Minimum store for a 0.24 μs window')
fig.colorbar(im,ax=bx,label='Action units')
finish(fig,name)
