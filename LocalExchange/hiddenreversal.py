"""90X. Testing hidden order without observing an instruction list."""
from common import np, save, figure, finish, blue, green, orange, gray
from itertools import product
from scipy.stats import beta

name='hiddenreversal'
rng=np.random.default_rng(90024)


def direct(a,b):
    # Entries represent equal-width bins. Include the half-area of diagonal cells.
    n=len(a)
    mass=2*(np.triu(np.outer(a,b),1).sum()+a@b/2)/n**2
    # Enumerate cuts directly instead of fitting a score.
    mask=np.arange(n)[None,:]>=np.arange(n+1)[:,None]
    cost=(np.sum(a!=mask,axis=1)+np.sum(b==mask,axis=1)).min()/n
    bound=1-a.mean()-b.mean()+2*np.sqrt(mass)
    assert cost<=bound+1e-8
    return cost,mass,bound


checks=[]
for n in range(1,7):
    vals=[]
    for pair in product([0,1],repeat=2*n):
        a,b=np.split(np.array(pair),2)
        vals.append(direct(a,b))
    cost,mass,bound=np.array(vals).T
    checks.append(dict(length=n,pairs=len(cost),max_residual=max(cost-bound),
                       tight=np.sum(abs(cost-bound)<1e-9),positive=np.sum(cost>0)))
for n in [11,37,79]:
    cost,mass,bound=np.array([direct(*rng.integers(0,2,(2,n))) for _ in range(500)]).T
    checks.append(dict(length=n,pairs=len(cost),max_residual=max(cost-bound),
                       tight=np.sum(abs(cost-bound)<1e-9),positive=np.sum(cost>0)))
save(name+'-check',checks)
values, trials=[],[]
for m in [1,2,3,4,8]:
    h=1/(2*m)
    for k in [1,2,4,8,16,32,64]:
        results=[]
        for bit in [0,1]:
            a=(np.arange(2*k)+bit)%2
            vals=direct(a,1-a)
            results.append(vals)
        r,c,_=np.mean(results,axis=0)
        assert abs(r-(1-1/(2*k)))<1e-8 and abs(c-.25)<1e-8
        values.append(dict(h=h,cycles=k,loss_double=c*h*h,mean_distance=h*r,
                           bound=2*np.sqrt(c)*h,ratio=r))
        if k not in [1,8,64]:
            continue
        size=200000
        start=h*(2*rng.integers(m,size=size)+rng.random(size))
        parity=rng.integers(2,size=size)
        def answer(x):
            return (x>=start+h)|((x>=start)&((np.floor(2*k*(x-start)/h)+parity)%2==1))
        x,y=np.sort(rng.random((2,size)),axis=0)
        doubles=answer(x)&~answer(y)
        assert np.sum(doubles&(y-x>=h))==0
        trials.append(dict(h=h,k=k,n=size,large_gap=np.sum(y-x>=h),large_double=0,
                           double=doubles.mean(),target=c*h*h,se=np.sqrt(c*h*h*(1-c*h*h)/size),
                           marginal=answer(.37).mean(),goal=.37))
save(name+'-data',values)
save(name+'-trials',trials)
N=20000
def upper(k):
    u,idx=np.unique(k,return_inverse=True)
    values=np.ones(len(u))
    mask=u<N
    values[mask]=beta.ppf(.9975,u[mask]+1,N-u[mask])
    return values[idx].reshape(k.shape)


powers=[]
for eta,v,p,d in [(1,0,0,0),(.999,.0005,.0005,.00001),(.995,.001,.0005,.00001),
                  (.99,.002,.001,.0001),(.95,.01,.004,.0002)]:
    # Uniform ordered gaps have E[x]=E[1-y]=1/3, E[x(1-y)]=1/12.
    empty=(1-d)**2*(v+(1-v-p)*(1-eta)+p*(1-eta)**2)
    # For each photon the two retained fractions are x and 1-y.
    # No dark event gives optical double, one dark needs the opposite lamp.
    one=(1-v-p)*eta/3+p*(2*eta/3-eta**2/6)
    double=d*d+2*d*(1-d)*one+(1-d)**2*p*eta**2/6
    k=rng.binomial(N,empty,5000)
    j=rng.binomial(N,double,5000)
    limit=upper(k)+2*np.sqrt(upper(j))+.005
    powers.append(dict(eta=eta,vacuum=v,extra=p,dark=d,empty=empty,double=double,
                       median_limit=np.median(limit),power=(limit<=.10).mean()))
save(name+'-power',powers)
fig,(ax,bx)=figure(name,'An answer can reverse inside an unseen interval',(10.6,3.9))
x=np.linspace(0,1,2001)
start,h,k=.20,.25,4
a=(x>=start+h)|((x>=start)&(np.floor(2*k*(x-start)/h)%2==0))
ax.step(x,a.astype(int),where='post',color=blue)
ax.axvspan(start,start+h,color=orange,alpha=.15)
ax.annotate('Hidden window',xy=(start+h/2,1.10),ha='center')
ax.set(yticks=[0,1],yticklabels=['Quiet','Fires'],ylim=(-.12,1.31),xlabel='Local fraction')
for cycles,color in [(1,orange),(4,green),(64,blue)]:
    v=[r for r in values if r['cycles']==cycles]
    bx.plot([r['loss_double'] for r in v],[r['mean_distance'] for r in v],
            'o-',color=color,label=f'{cycles} cycle'+('s' if cycles>1 else ''))
s=np.linspace(0,.063,301)
bx.plot(s,2*np.sqrt(s),'--',color=gray,label='Upper bound')
bx.set(xlabel='Double rate with random loss',ylabel='Summed disagreement',ylim=(0,.53))
bx.legend(loc='lower right',fontsize=8)
finish(fig,name)
