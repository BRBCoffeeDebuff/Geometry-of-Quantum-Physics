"""90W. Can hidden binary instructions be anything besides a threshold?"""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.optimize import linprog
from scipy.stats import beta
from itertools import product

name='missingstep'
rng=np.random.default_rng(90023)
rows=[]
for n in range(2,8):
    for label,p in [('equal',np.linspace(0,1,n+1)),('irregular',np.linspace(0,1,n+1)**1.6)]:
        # All unconstrained interior A strings. Exact full rows force B=1-A.
        A = np.array([[0]+list(bits)+[1] for bits in product([0,1],repeat=n-1)])
        B = 1-A
        base = (np.arange(n+1)[None,:]>=np.arange(1,n+1)[:,None]).astype(int)
        for k in range(n):
            obj = A[:,k]*B[:,k+1]
            conditions=[A[:,i]*B[:,j] for i in range(n) for j in range(i+1,n+1) if (i,j)!=(k,k+1)]
            T = np.vstack([A.T,conditions])
            fit=linprog(-obj.astype(float),A_eq=T,b_eq=np.r_[p,np.zeros(len(conditions))],method='highs')
            width = min(p[k]-p[k-1],p[k+2]-p[k+1]) if 0<k<n-1 else 0
            assert fit.success and abs(fit.fun+width)<1e-8
            if width>0:
                changes = base[[k-1,k+1]].copy()
                changes[:,k+1] = 1-changes[:,k+1]
                bank=np.vstack([base,changes])
                weights=np.r_[np.diff(p),width,width]
                weights[[k-1,k+1]]-=width
                assert np.allclose(weights@bank,p,rtol=0,atol=1e-10)
                for i in range(n+1):
                    for j in range(i,n+1):
                        assert abs(weights@(bank[:,i]*(1-bank[:,j]))-width*((i,j)==(k,k+1)))<1e-8
            rows.append(dict(n=n,partition=label,omitted=k,attained=width,lp=-fit.fun))
save(name+'-data',rows)

checks=[]
for n in range(2,8):
    both=np.array(list(product([0,1],repeat=2*n+2)),dtype=int)
    A,B=np.split(both,2,axis=1)
    full = (A+B!=1)
    full[:,0] |= A[:,0]!=0
    full[:,-1] |= A[:,-1]!=1
    lost = A[:,1:n-1]*B[:,2:n]
    err = full.sum(axis=1)+lost.sum(axis=1)
    target=(np.arange(n+1)[None,:]>=np.arange(1,n+1)[:,None]).astype(int)
    exact=np.any(np.all(both[:,None,:]==np.hstack([target,1-target])[None,:,:],axis=-1),axis=-1)
    assert np.array_equal(err==0,exact)
    checks.append(dict(n=n,total=len(err),full_valid=np.sum(~full.any(axis=1)),all_valid=exact.sum(),
                       one_failure=np.sum(err==1)))
save(name+'-enumerated',checks)

n=8
N=10000
settings = [(i,i) for i in range(n+1)]+[(i,i+1) for i in range(1,n-1)]
alpha=.005/len(settings)
def upper(c):
    unique,index=np.unique(c,return_inverse=True)
    val=np.ones(len(unique))
    m=unique<N
    val[m]=beta.ppf(1-alpha,unique[m]+1,N-unique[m])
    return val[index].reshape(c.shape)


fig,(ax,bx)=figure(name,'A small deliberate loss checks the order of the answers',(10.5,3.95))
out, table = [],[]
for eta, vacuum, extra, dark in [(1,0,0,0),(.999,.0005,.0005,.00001),
                                (.995,.001,.0005,.00001),(.99,.002,.001,.0001),(.95,.01,.004,.0002)]:
    fails=[]
    for i,j in settings:
        x,y=i/n,1-j/n
        def silent(q,k):
            t=1-eta*q
            return (1-dark)**k*(vacuum+(1-vacuum-extra)*t+extra*t*t)
        d=silent(x+y,2)
        a,b=silent(y,1)-d,silent(x,1)-d
        c=max(0,1-d-a-b)
        fail=c if i!=j else (1-b if i==0 else 1-a if i==n else c+d)
        fails.append(fail)
        table.append(dict(eta=eta,x=x,y=y,first=a,second=b,blank=d,both=c,error=fail))
    samples=rng.binomial(N,fails,(5000,len(fails)))
    bound=np.maximum(0,1-.005-upper(samples).sum(axis=1))
    out.append(dict(eta=eta,vacuum=vacuum,extra=extra,dark=dark,error_sum=sum(fails),
                    median=np.median(bound),certified=np.mean(bound>=.90)))
save(name+'-rates',table)
save(name+'-power',out)
x=np.arange(9)/8
for values,label,color in [([0,0,0,1,0,1,1,1,1],'Hidden downward step',orange),
                           ([0,0,0,0,1,1,1,1,1],'Threshold',blue)]:
    ax.plot(x,values,marker='o',ls='--' if color==blue else '-',color=color,label=label)
ax.axvspan(3/8,4/8,alpha=.10,color=orange)
ax.set(xlabel='Fraction at the first receiver',yticks=[0,1],yticklabels=['Quiet','Fires'],ylim=(-.35,1.15))
ax.legend(fontsize=8,loc='lower right')
pos=np.arange(len(out))
bx.bar(pos,[r['median'] for r in out],color=[blue if r['median']>=.90 else orange for r in out])
bx.axhline(.90,ls='--',color=gray,label='Target of 90%')
bx.set(xticks=pos,xticklabels=[f"{r['eta']*100:g}%" for r in out],xlabel='Efficiency in each stated scenario',
       ylabel='Median certified fraction',ylim=(0,1.04))
bx.legend(loc='lower left',fontsize=8,frameon=True,framealpha=.96)
finish(fig,name)
