"""Same propagation front, different local response and positive-frequency matches."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import pi,sqrt
from scipy.special import j0
from scipy.stats import binom
rng=np.random.default_rng(70013)
def pulse(r):
    return np.maximum(0.,1-(r/.45)**2)**6
# 3D radial velocity data. Extend r u to the full line as an odd function.
def solve(mu,n,sub,t=1.5):
    h=1/n
    r=np.arange(-3*n,3*n+1)*h
    steps=int(round(t*n*sub))
    dt=t/steps
    old=np.zeros_like(r)
    u=dt*r*pulse(r)
    for j in range(1,steps):
        z=(2-dt*dt*mu**2)*u-old
        z[1:-1]+=(dt/h)**2*(u[2:]+u[:-2]-2*u[1:-1])
        old,u=u,z
    R=np.arange(1,57)/20
    return R,u[3*n+np.rint(R*n).astype(int)]/R
def integral(mu,R,n,t=1.5):
    a,g=np.polynomial.legendre.leggauss(n)
    # Retarded solution for the odd one-dimensional field.
    l=np.clip(R-t,-.45,.45)
    u=np.clip(R+t,-.45,.45)
    x=(u+l)[:,None]/2+(u-l)[:,None]*a/2
    delay=np.sqrt(np.maximum(t*t-(R[:,None]-x)**2,0))
    return ((x*pulse(x)*j0(mu*delay))@g)*(u-l)/(4*R)
grid=[]
profiles=[]
for mu in (0,4):
    for n in (80,160,320):
        for sub in (2,4,8):
            R,f=solve(mu,n,sub)
            G=integral(mu,R,96)
            peak=max(abs(G))
            err=max(abs(f-G))/peak
            tail=max(abs(G[R<1]))/peak
            outside=max(abs(f[R>2.05]))/peak
            grid.append(dict(mu=mu,n=n,sub=sub,relative=err,tail=tail,outside=outside))
    assert err<.002 and max(abs(G-integral(mu,R,48)))<1e-9
    assert max(abs(G[R>1.95]))==0
    assert (tail<1e-9)==(mu==0)
    profiles.append(G)
save('causalfront-grid',grid)
save('causalfront-field',[dict(r=r,free=a,massive=b) for r,a,b in zip(R,*profiles)])
x=np.arange(1.,4.)
p=x/6
def score(y):
    v=np.r_[y-x,y+x]
    w=np.r_[p/x,-p/x]/sum(p/x)
    return w@(np.sinc((v[:,None]-v)/2)**2)@w
def angular(y,n,m):
    z,h=np.polynomial.legendre.leggauss(n)
    u,g=np.polynomial.legendre.leggauss(m)
    v=(1+z)/2
    K=abs(sum(b*np.exp(1j*pi*np.outer(v,r*u-f))@(g/2) for r,f,b in zip(x,y,p)))**2
    return (6*h*v**2*(1-v))@K
data=[]
check=[]
trials=[]
for mu in (0.,.5,1.,2.,4.,8.,16.):
    y=np.hypot(mu,x)
    J=score(y)
    rate=J*.25/(4*pi*pi/6)
    data.append(dict(mu=mu,speed=1,score=J,ideal=rate,observed=.8*rate))
    for n in (8,16,32,64):
        for m in (6,12,24,48):
            z=angular(y,n,m)
            check.append(dict(mu=mu,n=n,m=m,integral=z,error=abs(z-rate)))
    assert abs(z-rate)<1e-9
    if mu not in (0,4): continue
    a=.8*rate+(.0005 if mu else -.0005)
    for N,cut in [(24000,840),(60000,2220)]:
        risk=binom.sf(cut-1,N,a) if mu else binom.cdf(cut-1,N,a)
        b=rng.binomial(N,a,50000)
        se=sqrt(a*(1-a)/N/len(b))
        assert abs(b.mean()/N-a)<5*se
        trials.append(dict(mu=mu,rate=a,N=N,cut=cut,risk=risk,batches=len(b),mean=b.mean()/N,se=se))
save('causalfront-data',data)
save('causalfront-angles',check)
save('causalfront-trials',trials)
# Isotropic nonlocal law on equally spaced nonnegative wave numbers.
control=[]
k=np.arange(4.)
c=np.array([-1.,3.,-3.,1.])
for name,q in [('free',k*k),('massive',k*k+16),('bounded nonlocal',2-2*np.cos(k))]:
    for t in 2.**(-np.arange(2,10)):
        v=np.sinc(t*np.sqrt(q)/pi)
        estimate=-6*(c@v)/t**2
        control.append(dict(law=name,t=t,estimate=estimate,limit=c@q))
    assert abs(estimate-c@q)<.001
assert abs(c@q)>.1
save('causalfront-controls',control)
fig,(a,b)=figure('causalfront','Equal signal fronts do not give equal boundary matches',(11.1,4.05))
for G,key,col in zip(profiles,['zero gap','gap 4'],[blue,orange]):
    a.plot(R,G,label=key,color=col)
a.axvline(1.95,color=gray,ls=':')
a.set(title='Local velocity pulse at time 1.5',xlabel='radius',ylabel='field amplitude')
a.legend()
xx=np.linspace(0,16,221)
b.plot(xx,[score(np.hypot(m,x)) for m in xx],color=green)
b.scatter([0,4],[data[i]['score'] for i in (0,4)],c=[blue,orange])
b.set(title='Positive branch on three shells',xlabel='rest angular frequency',ylabel='weighted boundary score')
finish(fig,'causalfront')
assert max(r['risk'] for r in trials if r['N']==24000)>.2
assert max(r['risk'] for r in trials if r['N']==60000)<.0005
