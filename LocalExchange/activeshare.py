"""92R. Fixed active fraction and the minimum possible thinning parameter."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.optimize import linprog
from scipy.stats import binom
from math import comb
from decimal import Decimal,localcontext
name='activeshare'
rng=np.random.default_rng(92018)


def spectral(n,k,p):
    # Draw n independent shots into k boxes with acceptance p per shot.
    a=np.zeros(k+1)
    a[0]=1
    t=p*(1-np.arange(k+1)/k)
    for _ in range(n):
        a=a*(1-t)+np.roll(a*t,1)
    return a


def table(M,k):
    return np.array([[comb(i,r)*comb(M-i,k-r)/comb(M,k) for i in range(M+1)]
                     for r in range(k+1)])


def residual(H,p):
    M=H.shape[1]
    K=len(p)
    c=np.r_[np.zeros(M),np.ones(K)*.5]
    res=linprog(c,A_ub=np.r_[np.c_[H,-np.eye(K)],np.c_[-H,-np.eye(K)]],b_ub=np.r_[p,-p],
                A_eq=[np.r_[np.ones(M),np.zeros(K)]],b_eq=[1],
                options={'dual_feasibility_tolerance':1e-10,'primal_feasibility_tolerance':1e-10})
    assert res.success
    return res.fun


def test(k,M,h,n,parent,tag,loss=1):
    H=table(M,k)
    lam=h*loss
    p=sum(w*spectral(r,k,lam) for w,r in zip(parent,n))
    tv=residual(H,p)
    model=sum(w*spectral(r,M,min(1,lam*M/k)) for w,r in zip(parent,n))
    sim=np.abs(H@model-p).sum()/2
    if k/M>=lam-1e-12:
        assert max(tv,sim)<1e-8
    if tag=='single':
        assert (tv<1e-8)==(k/M>=h-1e-12)
    if tag=='zero_two' and k>=3:
        assert (tv<1e-8)==((M-.5)*h<=k+1e-12),(k,M,h,tv)
    return dict(k=k,M=M,ratio=k/M,name=tag,eff=h,threshold=lam,
                TV=tv,construct_distance=sim,compatible=int(tv<1e-8))


rows=[]
for k in [3,4,5,8,12,16,24]:
    for M in sorted({k,k+1,2*k,3*k,int(4*k/3),int(4*k/3)+1,int(5*k/3),int(5*k/3)+1}):
        for h in [.75,.8]:
            rows.extend([test(k,M,h,[1],[1],'single'),test(k,M,h,[0,2],[.5,.5],'zero_two'),
                         test(k,M,h,[4],[1],'binomial',.8),
                         test(k,M,h,[1,3,7],[.4,.35,.25],'mixture',.6)])
save(name+'-data',rows)
random=[]
for i in range(60):
    k=rng.integers(2,15).item()
    M=rng.integers(k+1,4*k).item()
    v=rng.dirichlet(np.ones(12))
    a=rng.uniform(0,1)*k/M
    random.append(test(k,M,1,np.arange(1,13),v,'positive_parent',a))
save(name+'-parents',random)


def round_case(k):
    M=int(np.ceil(4*k/3))
    p=k/M
    # One yes slip. Probability of the only active yes is k/M.
    direct=table(M,k)[:,1]
    tv=.5*np.abs(direct-spectral(1,k,.75)).sum()
    assert abs(tv-(.75-p))<1e-8
    return dict(k=k,M=M,ratio=p,exact=int(p>=.75),distance_to_one_slip=tv)


save(name+'-rounding',[round_case(k) for k in range(2,41)])
def background(k,q):
    # Single excitation. With probability .75 choose one site forced on.
    z=np.arange(k+1)
    y=binom.pmf(z,k,q)
    d=binom.pmf(z-1,k-1,q)
    tv=.5*.75*np.abs(y-d).sum()
    rate=.75*(1-q)*binom.pmf(int(np.floor(k*q)),k-1,q)
    assert abs(tv-rate)<1e-8
    return dict(k=k,q=q,background=k*q,TV=tv,identity=rate)


dark=[background(2**i,q) for i in range(2,19) for q in [.0001,.01,.2]]
save(name+'-background',dark)
# Infinite-mean example. Evaluate silence directly and as the probability the
# random preassigned stations avoid the sample via high-precision finite differences.
curve=[]
with localcontext() as ctx:
    ctx.prec=85
    for M,k in [(8,4),(12,8),(20,16),(30,15),(50,25),(80,40)]:
        a=Decimal(k)/M
        p=a*Decimal('.8')
        # Law of the number of stations marked by a thinned positive Sibuya count.
        weights=[]
        for r in range(M+1):
            weights.append(comb(M,r)*sum((-1)**j*comb(r,j)*
                       (1-(p*(M-r+j)/k).sqrt()) for j in range(r+1)))
        v=np.array(weights,float)
        assert min(v)>-1e-8 and abs(sum(v)-1)<1e-8
        out=table(M,k)@v
        target=np.array([1-(p*j/k).sqrt() for j in range(k+1)],float)
        y=np.array([[comb(k-r,j)/comb(k,j) for r in range(k+1)] for j in range(k+1)])@out
        assert max(abs(y-target))<1e-8
        curve.append(dict(M=M,k=k,threshold=float(p),max_error=max(abs(y-target)),empty=y[-1],
                          expected_active=out@np.arange(k+1)))
save(name+'-heavy',curve)

fig,(ax,bx)=figure(name,'Choosing a fraction of the stations acts like optical loss',(10.4,3.95))
for key,lab,col in [('single','One photon',blue),('zero_two','Zero or two',orange)]:
    r=sorted([u for u in rows if u['name']==key and u['k']==12 and u['eff']==.75],key=lambda u:u['ratio'])
    ax.plot([u['ratio'] for u in r],[u['TV'] for u in r],marker='o',label=lab,color=col)
ax.axvline(.75,ls='--',color=gray,label='Large-array boundary')
ax.set(xlabel='Active fraction with twelve illuminated',ylabel='Distance to closest local count law')
ax.legend(fontsize=8)
for q,col in [(.0001,blue),(.01,orange),(.2,green)]:
    v=[r for r in dark if r['q']==q]
    bx.plot([r['k'] for r in v],[r['TV'] for r in v],color=col,label=f'{100*q:g}% per gate')
bx.set(xlabel='Number of active gates',ylabel='Distance of one photon from background',xscale='log')
bx.legend(fontsize=8)
finish(fig,name)
