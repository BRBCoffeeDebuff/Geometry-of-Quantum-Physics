"""Finite resolution, two classical oscillators. Angles in radians, one action bin = 1."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import gamma
from scipy.integrate import solve_ivp,cumulative_trapezoid
from scipy.optimize import linear_sum_assignment
from scipy.stats import binom

name='betweenlines'
rng=np.random.default_rng(76022)
def step(x):
    v=np.clip(x,1e-10,1-1e-10)
    a=np.exp(-1/v)
    b=np.exp(-1/(1-v))
    return a/(a+b)
def rate(t,r2,eps):
    # The Hamiltonian is turned off near corners and midway in each cell pair.
    d=np.minimum(t,2-t)
    gate=step(2*d/eps-1)*step(2*(1-d)/eps-1)
    return gate*step(2*r2/eps-1)*step(2*(1-r2)/eps-1)
def area(k):
    return 4*gamma(1+1/(2*k))**2/gamma(1+1/k)

def orbit(q,p,t,k,eps,res=16384):
    # Polar area angle obtained by quadrature, then invert by interpolation
    theta=np.linspace(0,2*np.pi,res+1)
    power=2*k
    def rim(a):
        return (np.cos(a)**power+np.sin(a)**power)**(-1/power)
    coord=cumulative_trapezoid(rim(theta)**2,theta,initial=0)
    coord/=coord[-1]
    a=np.arctan2(p,q)%(2*np.pi)
    old=np.interp(a,theta,coord)
    r2=(q**power+p**power)**(1/k)
    speed=rate(t,r2,eps)
    new=np.interp((old+speed/2)%1,coord,theta)
    r=np.sqrt(r2)*rim(new)
    return np.where(speed>0,r*np.cos(new),q),np.where(speed>0,r*np.sin(new),p)

def differential(q,p,t,k,eps,tol):
    # Integrate the vector field, with no target angle or reversal instruction
    def rhs(_,v):
        a,b=v
        h=a**(2*k)+b**(2*k)
        if h<1e-110:
            return np.zeros(2)
        f=area(k)*rate(t,h**(1/k),eps)*h**(1/k-1)
        return [-f*b**(2*k-1),f*a**(2*k-1)]
    sol=solve_ivp(rhs,(0,1),[q,p],method='DOP853',rtol=tol,atol=tol/5,max_step=1/12)
    assert sol.success
    return sol.y[:,-1]

checks=[]
for k in (1,4,12,24):
    eps=.005 if k==24 else .04
    q,p=(rng if k!=24 else np.random.default_rng(76023)).uniform(-.95,.95,(2,12))
    t=rng.uniform(.2,.8,12)
    # Include the transition layers, not only full reversals
    q=np.r_[q,.08,.16,.61,np.sqrt(.97)]
    p=np.r_[p,.1,.015,-.4,0.]
    t=np.r_[t,.7,.42,.03,.44]
    if k==24:
        q[-1]=np.sqrt(.996)
        t[-2]=.0035
    for tol in [1e-7,1e-11]:
        sol=np.array([differential(*v,k,eps,tol) for v in zip(q,p,t)]).T
        for res in [512,4096,65536]:
            known=np.array(orbit(q,p,t,k,eps,res))
            err=np.max(abs(sol-known))
            checks.append(dict(k=k,tolerance=tol,area_grid=res,max_difference=err))
    assert err<1e-6
save(name+'-solver',checks)
# Discrete assignment on each fixed-sum diagonal, independently of the smooth flow
assign=[]
for n in [2,4,8,16,32,64,128]:
    best=0
    for s in range(2*n-1):
        v=(np.arange(max(0,s-n+1),min(n,s+1))+.5)/n
        cost=np.subtract.outer(v,v)**2
        i,j=linear_sum_assignment(-cost)
        best+=cost[i,j].sum()/n**2
    assert abs(best-(1-1/n**2)/6)<1e-9
    assign.append(dict(sublevels=n,best=best,limit_gap=1/6-best))
save(name+'-assignment',assign)

N=2**18
x,c=rng.uniform(0,4,(2,N))
i,j=np.floor(x),np.floor(c)
u,v=x-i,c-j
t=u+v
width=np.minimum(t,2-t)
q=(u-v)/width
p=rng.uniform(-1,1,N)
off=rng.random((2,N))
records=[]
def record(tag,z,y,k=0,eps=0,broken=False):
    balance=max(abs(z+y-x-c))
    mismatch=(np.floor(z)!=i)|(np.floor(y)!=j)
    if not broken:
        assert not any(mismatch) and balance<1e-9
    moves=np.floor(x+off)!=np.floor(z+off)
    loss=(z-x)**2
    for n in [4096,32768,N]:
        records.append(dict(case=tag,k=k,epsilon=eps,samples=n,
            mean_square=np.mean(loss[:n]),se=np.std(loss[:n],ddof=1)/np.sqrt(n),
            shifted=np.mean(moves[0,:n]&moves[1,:n]),duplicate=np.mean(moves[0,:n]),
            bin_errors=np.sum(mismatch[:n]),max_balance=max(abs((z+y-x-c)[:n])),
            identity_gap=np.mean((loss+(z-i-v)**2-(u-v)**2)[:n])))
record('exchange',x,c)
record('fine swap',i+v,j+u)
record('unbalanced',i+1-u,j+v,broken=True)
for k,eps in [(1,.10),(2,.06),(4,.04),(8,.02),(12,.01),(24,.005)]:
    Q,P=orbit(q,p,t,k,eps)
    z=i+(t+Q*width)/2
    y=j+(t-Q*width)/2
    assert max(abs(Q))<1 and max(abs(P))<1
    record('smooth',z,y,k,eps)
    if k==12:
        illustration=z.copy()
    if k==24:
        qf,pf=orbit(q,p,t,k,eps,res=65536)
        refine=max(np.max(abs(qf-Q)),np.max(abs(pf-P)))
        assert refine<1e-6
        print('whole sample refinement',refine)
save(name+'-data',records)
trials=[]
n=2000
cut=int(binom.isf(.001,n,.01))+1
for prob in [.01,.09,records[-1]['shifted']]:
    draws=rng.binomial(n,prob,20000)
    trials.append(dict(rate=prob,N=n,reject_at=cut,exact=binom.sf(cut-1,n,prob),
        miss=binom.cdf(cut-1,n,prob),simulated=np.mean(draws>=cut)))
assert trials[0]['exact']<=.001 and trials[1]['exact']>.95
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Every fixed label agrees. How much can move inside it?',(10.4,4.35))
a.scatter(x[:2400],illustration[:2400],s=2,c=blue,alpha=.48)
a.plot([0,4],[0,4],c=orange,lw=1.2)
a.set(xlabel='Incident action in bin widths',ylabel='Stored action',xticks=range(5),yticks=range(5),
      title='A smooth conservative interaction')
a.grid(alpha=.22)
rs=[r for r in records if r['case']=='smooth' and r['samples']==N]
ix=range(1,len(rs)+1)
b.axhline(1/6,color=gray,ls=':',label='Sharp limit')
b.plot(ix,[r['mean_square'] for r in rs],'o-',label='Actual mean square',color=blue)
b.plot(ix,[r['shifted'] for r in rs],'x',ms=8,color=orange,label='Two shifted scales')
b.plot(ix,np.zeros(len(rs)),'.-',color=green,label='Fixed bin errors')
b.set(xlabel='Successive smooth designs',ylabel='Error in squared bin widths',
      xticks=list(ix),title='Two random shifts reveal the error',ylim=(-.012,.19))
b.legend(loc='center right',fontsize=9)
finish(fig,name)
