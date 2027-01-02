"""One finite random group. Conditional tests on arbitrary nonnegative vectors."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import roots_legendre,comb
from scipy.stats import binom
from itertools import product

name='randomgroup'
rng=np.random.default_rng(77007)
pi=np.pi
def score(y):
    return np.sin(pi*y)**2
def integral(y,n):
    p,w=roots_legendre(n)
    factors=1+(p[:,None]+1)*np.expm1(2j*pi*y[None,:])/2
    return .5-.25*(w@np.prod(factors,axis=1).real)
def residual(y):
    v=y-np.floor(y+.5)
    return v@v,v.sum(),np.sum(abs(v))
def lower(y):
    u,s,_=residual(y)
    return max((1-np.exp(-2*u))/3,(1-np.sinc(2*s))/2-pi*pi*u/6)
def direct(y):
    masks=np.array(list(product([0,1],repeat=len(y))))
    weights=1/(len(y)+1)/comb(len(y),masks.sum(axis=1))
    return weights@score(masks@y)
def sample(y,n):
    # Uniformly permute the fixed entries and choose a prefix including both extremes.
    a=np.zeros(n)
    for j in range(0,n,2048):
        block=a[j:j+2048]
        perm=rng.permuted(np.broadcast_to(y,(len(block),len(y))),axis=1)
        k=rng.integers(len(y)+1,size=len(block))
        block[:]=score(((np.arange(len(y))<k[:,None])*perm).sum(axis=1))
    return a
def trials(m):
    return {'two units':np.r_[2.,np.zeros(m-1)],
            'diffuse':np.full(m,2/m),
            'opposite':1+np.tile([-1,1],m//2)/m,
            'pair':np.r_[1.5,.5,np.zeros(m-2)],
            'one error':np.r_[.48,1.52,np.zeros(m-2)]}
checks=[]
for m in [4,6,8,10,12]:
    for label,y in trials(m).items():
        exact=direct(y)
        for n in [2,4,8,16]:
            v=integral(y,n)
            checks.append(dict(m=m,case=label,nodes=n,direct=exact,integral=v,error=abs(v-exact)))
        assert abs(v-exact)<1e-11
save(name+'-checks',checks)
rows=[]
for m in [4,8,16,32,64,128,256,512,1024]:
    for label,y in trials(m).items():
        value=integral(y,32)
        u,s,l1=residual(y)
        fair=(1-np.prod((1+np.exp(2j*pi*y))/2).real)/2
        if label=='diffuse':
            assert abs(value-m/(2*(m+1)))<1e-10
            assert abs(fair-(1-np.cos(2*pi/m)**m)/2)<1e-10
            assert score(m/2*y[0])<1e-20
        assert value>lower(y)-1e-10
        rows.append(dict(m=m,case=label,sq=u,net=s,absolute=l1,random_size=value,
                         fair_coins=fair,lower=lower(y)))
save(name+'-data',rows)
samples=[]
for tag,y in trials(64).items():
    x=sample(y,2**17)
    expected=integral(y,33)
    for n in [2048,16384,len(x)]:
        samples.append(dict(case=tag,n=n,exact=expected,mean=x[:n].mean(),
                        se=x[:n].std()/np.sqrt(n),error=abs(x[:n].mean()-expected)))
    assert samples[-1]['error']<.005
save(name+'-samples',samples)
# Exact polynomial integration of many additional vectors by Gaussian quadrature.
stress=[]
for m in [3,7,16,32,64]:
    p,w=roots_legendre(m//2+1)
    f=rng.normal(size=(1500,m))*np.exp(rng.uniform(-5,.4,(1500,1)))
    f[::2]=abs(f[::2])
    y=f-np.floor(f)+1
    y[::2]=f[::2]
    # Include the all-diffuse case with sum exactly one half.
    y[0]=.5/m
    s=np.array([residual(row) for row in y])
    values=.5-.25*sum(b*np.prod(1+(a+1)*np.expm1(2j*pi*y)/2,axis=1).real for a,b in zip(p,w))
    gap=values-np.array([lower(row) for row in y])
    flag=(s[:,0]>=.25)|(abs(s[:,1])>=.5)
    assert np.min(gap)>-1e-10 and values[flag].min()>.105
    stress.append(dict(m=m,n=len(y),flagged=sum(flag),min_flagged=values[flag].min(),
                       min_slack=gap.min()))
save(name+'-stress',stress)
assert min((1-np.exp(-.38))/3,(1-1/(2*pi))/2-pi*pi*.19/6)>.105
# Adaptive control. Always divide two units equally among three sites in the larger group.
for k in range(65):
    y=np.zeros(64)
    y[:3]=2/3 if k>=32 else 0
    y[-3:]=0 if k>=32 else 2/3
    assert score(y[:k].sum())<1e-20 and residual(y)[0]>.25
# One experimental rule. Bounded randomized score, independent of all group choices.
N=20000
cut=.002+np.sqrt(np.log(1000)/(2*N))
result=[]
for frac,bias in [(0,.002),(.1,-.002)]:
    q=frac*32/65+bias
    sims=rng.binomial(N,q,50000)
    result.append(dict(diffuse_fraction=frac,mean=q,threshold=cut,n=N,
              exact_reject=binom.sf(np.floor(cut*N),N,q),
              exact_miss=binom.cdf(np.floor(cut*N),N,q),
              tail=np.exp(-2*N*(q-cut)**2),reject_simulation=np.mean(sims/N>cut)))
assert result[1]['tail']<.05
save(name+'-trials',result)
fig,(a,b)=figure(name,'How much of the detector should we read?',(11.1,4.1))
k=np.arange(65)
a.plot(k,score(2*k/64),color=blue,lw=2.3)
a.fill_between(k,0,score(2*k/64),color=blue,alpha=.08)
a.scatter([32],[0],color=orange,label='Exactly half',s=54,zorder=4)
a.axhline(32/65,ls='--',c=green,label='Random group size, mean')
a.set(xlabel='Cells included out of 64',ylabel='Periodic score',title='Two units spread evenly',ylim=(-.07,1.24))
a.legend(ncol=2,fontsize=8,loc='upper center')
for tag,key,caption,c in [('diffuse','random_size','Diffuse, random size',blue),
                          ('diffuse','fair_coins','Diffuse, fair coins',orange),
                          ('opposite','random_size','Opposite errors, random size',green)]:
    data=[r for r in rows if r['case']==tag]
    b.semilogx([r['m'] for r in data],[r[key] for r in data],color=c,marker='o',ms=4,label=caption)
b.set(xlabel='Number of cells',ylabel='Mean score',title='Tiny shares can add up',ylim=(-.025,.732))
b.legend(fontsize=8,loc='upper center')
finish(fig,name)
