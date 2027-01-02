"""92S. Positivity of a candidate list distribution with Poisson background."""
from common import np,save,figure,finish,blue,green,orange,gray
from math import comb
from scipy.stats import binom,poisson
from scipy.optimize import linprog
from numpy.polynomial import Polynomial
name='totaldark'
rng=np.random.default_rng(92019)
a,h=.5,.75
samples={'single':[0,1],'pair':[0,0,1],'fair':[.5,0,.5],'rare_vacuum':[.1,0,.9],
         'coherent_loss':[.65,.35],'mixed':[.15,.5,.1,.25]}


def inv(ns,b,size=140):
    x=b/a
    pol=Polynomial(ns)(Polynomial([1-h/a,h/a]))
    out=np.convolve(pol.coef,poisson.pmf(np.arange(size),x))[:size]
    if x>0:
        idx=np.arange(size)
        r=idx*0.+1
        val=0.
        for i,y in enumerate(pol.coef):
            val+=y*r
            r*=(idx-i)/x
        assert max(abs(out-val*poisson.pmf(idx,x)))<1e-8
    assert abs(out.sum()-1)<1e-8
    return out


def allocate(k,p,ns):
    t=p*(1-np.arange(k+1)/k)
    y=t*0.
    y[0]=1.
    z=y*0.
    for x in ns:
        z+=x*y
        y=y*(1-t)+np.roll(t*y,1)
    return z


def noise(k,b):
    q=-np.expm1(-b/k)
    return np.array([[binom.pmf(i-j,k-j,q) for j in range(k+1)] for i in range(k+1)])


def urn(k):
    return np.array([[comb(r,i)*comb(2*k-r,k-i)/comb(2*k,k) for r in range(2*k+1)]
                     for i in range(k+1)])


def tv(H,v):
    n,m=H.shape
    c=np.r_[np.zeros(m),np.ones(n)/2]
    opts={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10}
    res=linprog(c,A_ub=np.r_[np.c_[H,-np.eye(n)],np.c_[-H,-np.eye(n)]],
                b_ub=np.r_[v,-v],A_eq=[np.r_[np.ones(m),np.zeros(n)]],b_eq=[1],options=opts)
    assert res.success,res.message
    assert res.fun>=-1e-8
    return max(0.,res.fun)


rows=[]
for key,ns in samples.items():
    for b in [0,.01,.05,.1,.2,.3,.35,.4,.45,.5,.55,.59,.6,.61,.7,.8,1,1.5,2,3]:
        p=inv(ns,b)
        if key=='fair':
            assert (min(p)>-1e-10)==(b>=.6)
        if key in ['single','pair']:
            assert min(p)<0
        for k in [3,6,12]:
            U=urn(k)
            E=noise(k,b)
            v=E@allocate(k,h,ns)
            representation=U@allocate(2*k,1,p)
            assert max(abs(v-representation))<1e-8
            free=tv(U,v)
            independent=tv(E@U,v)
            assert free<=independent+1e-8
            if min(p)>-1e-10:
                assert free<1e-8
            rows.append(dict(k=k,model=key,b=b,min_checked=min(p),index=np.argmin(p),
                             p0=p[0],p1=p[1],p2=p[2],free=free,independent=independent))
save(name+'-data',rows)
# One-power series check on mixtures of the even parent with nonempty vacuum.
checks=[]
for i in range(100):
    w=rng.uniform(.05,.95)
    x=1+1/w
    # Sufficient condition by completing a square in the integer index.
    b=a*x
    u=inv([w,0,1-w],b,256)
    assert min(u)>-1e-8
    checks.append(dict(w=w,b=b,normal=u.sum(),p0=u[0],p1=u[1]))
save(name+'-parents',checks)
Y=np.array([0,-1,3,-18])/21
def study(b):
    U=urn(3)
    W=noise(3,b)
    v=W@allocate(3,h,samples['fair'])
    # Compare also with the transported score, renormalized to range one.
    corrected=np.linalg.solve(W.T,Y)
    corrected/=np.ptp(corrected)
    assert max(abs(v@corrected-(allocate(3,h,samples['fair'])@Y)/np.ptp(np.linalg.solve(W.T,Y))),
               abs(np.max(corrected@W@U)))<1e-8
    N=200000
    cutoff=.002+np.sqrt(np.log(200)/(2*N))
    counts=rng.multinomial(N,v,6000)/N
    return dict(b=b,per_gate=-np.expm1(-b/3),mean=v@Y,corrected=v@corrected,
                cutoff=cutoff,pass_rate=(counts@Y>cutoff).mean(),adjusted_rate=(counts@corrected>cutoff).mean(),
                unconstrained_ceiling=np.max(corrected@U))
trial=[study(b) for b in [0,.01,.03,.05,.1,.2,.3,.4,.5,.6,.7,.8,1,1.5,2]]
save(name+'-power',trial)
fig,(ax,bx)=figure(name,'When can accidental marks be folded into the answers?',(10.5,3.95))
for key,lab,col in [('free','Any local answer',blue),('independent','Independent dark channel',orange)]:
    rs=[r for r in rows if r['model']=='fair' and r['k']==12 and r['b']<=1]
    ax.plot([r['b'] for r in rs],[r[key] for r in rs],color=col,label=lab,marker='.')
ax.axvline(.6,ls='--',color=gray,label='Large-array boundary')
ax.set(xlabel='Mean background events in all active gates',ylabel='Distance with 12 active sites')
ax.legend(fontsize=8)
for key,lab,col in [('mean','Original score',blue),('corrected','Calibrated score',orange)]:
    bx.plot([r['b'] for r in trial],[r[key] for r in trial],color=col,label=lab,marker='.')
bx.axhline(trial[0]['cutoff'],color=gray,ls='--',label='Earlier sensitivity cutoff')
bx.set_yscale('symlog',linthresh=.015,linscale=2)
bx.set(xlabel='Mean background events in three gates',ylabel='Mean score (linear near 0)',ylim=(-.16,.017))
bx.set_yticks([-.1,-.01,0,.005,.01,.015],['−.1','−.01','0','.005','.01','.015'])
bx.legend(fontsize=8,loc='center right')
finish(fig,name)
