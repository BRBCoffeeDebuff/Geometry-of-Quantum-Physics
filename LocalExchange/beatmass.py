"""Inverse bound from out-of-cone pair mass. Angular units with c=1."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from math import sqrt,pi
rng=np.random.default_rng(70009)
x=np.array([1.,2.,3.])
p=np.array([.25,.50,.25])
def projection(x,p,t):
    return abs(p@np.exp(1j*t*x))**2
def check(x,y,p,t):
    def avg(a):
        return p@a@p
    L=np.ptp(x)
    M=np.ptp(y)
    assert L*t<pi
    U=abs(x[:,None]-x)
    Z=abs(y[:,None]-y)
    d=4*x[:,None]*x
    a=U**2-Z**2
    H=np.clip(-a/np.where(d>0,d,1),0,1)
    H[d==0]=(a[d==0]<0)
    P=avg(H)
    G=max(4*max(x)**2,M*M)
    e=projection(y,p,t)-projection(x,p,t)
    assert abs(e-avg(np.cos(t*Z)-np.cos(t*U)))<1e-9
    neg=avg(np.maximum(-a,0))
    pos=avg(np.maximum(a,0))
    assert neg<=G*P+1e-9
    s=np.sinc(t*L/pi)
    lim=(2*e/t**2+G*P)/s
    assert pos<=lim+1e-9
    J=(L**2*lim+M*M*G*P)/2
    V=p@(x-p@x)**2
    W=p@(y-p@y)**2
    C=abs(p@((x-p@x)*(y-p@y)))
    B=min(p@(w-p@w)**2 for w in (y-x,y+x))
    assert B*(V+W+2*C)<=avg(a*a)/2+1e-9<=J+2e-9
    th=sqrt(max(0,J))
    if V>0: th=min(th,J/V)
    assert B<=th+1e-9
    return dict(mass=P,excess=e,negative=neg,positive=pos,fit_squared=B,bound=th)
t=pi/4
cases=[('straight',x,x,p),('extra',x,np.array([1.,2.,4.]),p),('lost speed',x,np.array([1.,2.,2.]),p),
       ('split',x*0+2,x,p),('zero',x*0,x,p),('origin',x-1,x*1.5,p)]
data=[dict(case=tag,**check(r,w,g,t)) for tag,r,w,g in cases]
assert abs(data[1]['mass']-1/12)<1e-9
save('beatmass-data',data)
def directions(n):
    v=rng.normal(size=(n,3))
    return v/np.linalg.norm(v,axis=1)[:,None]
grid=[]
for name,r,w,g in cases:
    P=next(row['mass'] for row in data if row['case']==name)
    for m,n in [(40,4000),(400,40000),(4000,400000)]:
        u=(np.arange(m)+.5)*2/m-1
        f=0.
        for a,b,c in zip(r,w,g):
            for h,j,q in zip(r,w,g):
                f+=c*q*np.mean((b-j)**2>a*a+h*h-2*a*h*u)
        assert abs(f-P)<=1/m+1e-12
        i,j=rng.choice(len(r),size=(2,n),p=g)
        k=r[i,None]*directions(n)-r[j,None]*directions(n)
        z=abs(w[i]-w[j])
        v=np.mean(z>np.linalg.norm(k,axis=1))
        se=sqrt(P*(1-P)/n)
        assert abs(v-P)<=5*se+1e-12
        grid.append(dict(case=name,angles=m,exact=P,quadrature=f,n=n,sampled=v,se=se))
save('beatmass-grid',grid)
tests=[]
for i in range(1200):
    n=rng.integers(2,20)
    r=np.sort(rng.uniform(0.,3.,n))
    q=rng.dirichlet(np.ones(n))
    w=rng.normal(size=n) if i%2 else np.cumsum(np.r_[0,np.diff(r)*rng.uniform(-1.4,1.4,n-1)])
    tests.append(dict(index=i,**check(r,w,q,t)))
save('beatmass-random',tests)
# A rare alias at fixed radius. The radial marginal is unchanged.
tail=[]
for m in 2**np.arange(2,15):
    r=np.r_[x,2.]
    w=np.r_[x,2+8*m]
    q=np.r_[p,0.]
    q[1]-=1/m
    q[-1]=1/m
    out=check(r,w,q,t)
    assert abs(out['excess'])<1e-9 and abs(out['mass']-2*(1-1/m)/m)<1e-9
    assert abs(out['fit_squared']-64*(m-1))<1e-9
    tail.append(dict(order=m,**out))
save('beatmass-alias',tail)
# Angular dependence w=k_z passes the cone while beating the radial benchmark.
v=directions(100000)*rng.choice(x,100000,p=p)[:,None]
assert np.all(abs(v[:50000,2]-v[50000:,2])<=np.linalg.norm(v[:50000]-v[50000:],axis=1))
assert abs(np.mean(np.exp(1j*t*v[:,2])))**2<projection(x,p,t)-.25
# A tolerance band misses slightly supercritical laws.
assert check(x,x*1.01,p,t)['mass']>0
assert np.all(abs((x[:,None]-x)*1.01)<=abs(x[:,None]-x)+.021)
trials=[]
for row,err in zip(data[:2],[.004,-.004]):
    z=.85*row['mass']+err
    n=600
    risk=binom.sf(17,n,z) if err>0 else binom.cdf(17,n,z)
    assert risk<.001
    v=rng.binomial(n,z,30000)
    se=sqrt(z*(1-z)/n/len(v))
    assert abs(v.mean()/n-z)<5*se
    trials.append(dict(case=row['case'],pairs=n,threshold=18,rate=z,risk=risk,batches=len(v),observed=v.mean()/n,se=se))
save('beatmass-trials',trials)
fig,(a,b)=figure('beatmass','A small fraction of fast beats can hide a large error',(10.8,4.1))
s=np.linspace(0,5,401)
a.plot(s,np.clip((s*s-1)/24,0,1),color=blue)
a.axvspan(1,2,color=orange,alpha=.16,label='violations for gap 2')
a.scatter([2],[1/8],color=orange)
a.set(xlabel='length of wave vector difference',ylabel='fraction below that length',title='Two shells of radii 2 and 3')
a.legend()
b.loglog([r['mass'] for r in tail],[r['fit_squared'] for r in tail],'o-',color=green)
b.set(xlabel='fraction outside cone',ylabel='mean squared error',title='Same short-delay match at every point')
b.invert_xaxis()
finish(fig,'beatmass')
