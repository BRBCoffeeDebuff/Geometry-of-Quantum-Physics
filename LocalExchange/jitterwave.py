"""Finite-time stability by continuous variation of an expanding boundary scan."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import pi,sqrt
from scipy.stats import binom
rng=np.random.default_rng(70012)
def score(x,y,p,T=pi):
    q=p/x
    q=q/sum(q)
    A=y-x
    B=y+x
    def G(a,b):
        return np.sinc((a[:,None]-b)*T/(2*pi))**2
    return q@(G(A,A)+G(B,B)-2*G(A,B))@q
def fraction(d,width,r):
    s=width*r/2
    m=min(1/s**2,max(1/pi**2,np.sinc(min(1,s/pi))**2))
    risk=max(0.,d)/(1-m)
    return min(1.,risk),max(0.,1-risk-sqrt(max(0.,risk)/2))
def check(x,y,p,r):
    q=p/x
    q=q/sum(q)
    A,B=y-x,y+x
    S=score(x,y,p)
    d=1+q@(x[:,None]==x)@q-S
    limit,low=fraction(d,pi/4,r)
    bad=q@((abs(A[:,None]-A)>r)&(abs(B[:,None]-B)>r))@q
    mass=max(np.max((abs(a[:,None]-a)<=2*r)@q) for a in (A,B))
    assert d>=-1e-9 and bad<=limit+1e-9 and mass>=low-1e-9
    return dict(score=S,deficit=d,radius=r,conflict=bad,upper=limit,near=mass,guarantee=low)
def match(x,y,p,t,n=0):
    if n:
        h,g=np.polynomial.legendre.leggauss(n)
        return abs(sum(w*np.exp(1j*np.outer(t,h*r-u))@(g/2) for r,u,w in zip(x,y,p)))**2
    return abs((np.exp(-1j*np.outer(t,y))*np.sinc(np.outer(t,x)/pi))@p)**2
x=np.array([1.,2.,3.])
p=x/6
E=pi**2/6
data=[]
grid=[]
for name,y in [('straight',x),('alias',x+[0,0,8]),('almost',x+[0,0,.001]),('flat',x*0),
               ('fold',np.array([1.,2.,1.])),('closer',x+[0,0,.12])]:
    s=check(x,y,p,.5)
    rate=s['score']*(sum(p/x)**2)/(4*E)
    for n in (16,32,64,96):
        z,g=np.polynomial.legendre.leggauss(n)
        u=(z+1)/2
        t=pi*u
        weights=6*g*u**2*(1-u)
        for a in (6,12,24,48):
            f=match(x,y,p,t,a)
            ang=max(abs(f-match(x,y,p,t)))
            grid.append(dict(case=name,times=n,angles=a,rate=weights@f,
                             error=abs(weights@f-rate),angular=ang))
    assert ang<1e-9 and grid[-1]['error']<1e-9
    for n in (20000,200000):
        t=pi*rng.beta(3.,2.,n)
        vals=match(x,y,p,t)
        se=vals.std(ddof=1)/sqrt(n)
        assert abs(vals.mean()-rate)<5*se
        data.append(dict(case=name,**s,rate=rate,draws=n,observed=vals.mean(),se=se))
save('jitterwave-data',data)
save('jitterwave-grid',grid)
# Independent mass profiles, with occasional near coincidences and very remote lines.
tests=[]
for j in range(1300):
    n=rng.integers(2,22)
    R=rng.integers(1,4,n).astype(float)
    g=rng.dirichlet(np.ones(n))
    w=R+rng.normal(size=n)*10**rng.uniform(-4,3)
    if j%3==0:
        w[:n//2]=4-R[:n//2]
    tests.append(dict(index=j,**check(R,w,g,10**rng.uniform(-1,1))))
save('jitterwave-random',tests)
# Continuous Q uniform on [1,2], independently integrate endpoint score and radial bound.
cont=[]
for T in (4,8,16,32,64,128):
    v=2/T
    eta=4*v-3*v*v+2*v*v*np.log(v)
    for n in (64,128,256,384):
        z,g=np.polynomial.legendre.leggauss(n)
        u=(z+1)/2
        t=T*u
        R=1+u
        f=match(R,R,g*R/3,t)
        measured=g@((1-u)*9*t*t*f)
        analytic=g@((1-u)*abs(1-np.exp(-3j*t)*np.sinc(t/pi))**2)
        yy=v+(1-v)*u
        integ=2*v-v**2+(1-v)*(g@((1-yy)*(v/yy)**2))
        D=1+eta-analytic
        assert D>=0
        cont.append(dict(T=T,n=n,score=measured,comparison=analytic,correction=eta,
                         integrated=integ,lower_mass=fraction(D,T,.25)[1]))
    assert abs(measured-analytic)<1e-9 and abs(eta-integ)<1e-9
    assert abs(measured-cont[-2]['score'])<1e-9
save('jitterwave-continuum',cont)
# Aliases return on a clock grid.
aliases=[]
for j in range(1,11):
    y=x+[0,0,8*j]
    F=score(x,y,p)
    assert abs(F-8/9)<1e-9
    ticks=np.arange(5)*pi/4
    assert max(abs(match(x,x,p,ticks)-match(x,y,p,ticks)))<1e-9
    aliases.append(dict(shift=8*j,continuous=F,grid=4/3))
save('jitterwave-alias',aliases)
trials=[]
for row,err in [(data[0],-.0005),(data[2],.0005)]:
    rate=.8*row['rate']+err
    n=12000
    risk=binom.cdf(399,n,rate) if err<0 else binom.sf(399,n,rate)
    assert risk<.001
    m=rng.binomial(n,rate,50000)
    se=sqrt(rate*(1-rate)/n/len(m))
    assert abs(m.mean()/n-rate)<5*se
    trials.append(dict(case=row['case'],rate=rate,N=n,cut=400,risk=risk,mean=m.mean()/n,se=se,batches=len(m)))
save('jitterwave-trials',trials)
fig,(a,b)=figure('jitterwave','Timing variation separates frequencies hidden by a clock grid',(11.2,4.1))
h=np.linspace(0,26,521)
a.plot(h,[score(x,x+[0,0,w],p) for w in h],color=blue,label='continuous')
a.scatter([8,16,24],[4/3]*3,color=orange,label='grid aliases')
a.set(xlabel='outer frequency shift',ylabel='boundary score',ylim=(0,1.58))
a.legend(ncol=2)
for r,col in [(.25,blue),(.5,orange),(1.,green)]:
    d=np.geomspace(1e-7,.2,301)
    b.semilogx(d,[fraction(e,pi/4,r)[1] for e in d],color=col,label=f'±{2*r:g}')
b.set(xlabel='shortfall from maximum',ylabel='guaranteed weighted fraction near a line',ylim=(-.04,1.24))
b.legend(ncol=3)
finish(fig,'jitterwave')
