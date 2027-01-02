"""Intensity along r=t. Units c=1. No dispersion law assumed in the integral."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import sqrt,pi
from scipy.stats import binom
rng=np.random.default_rng(70010)
def score(x,y,p):
    m=sum(p/x)
    q=p/x/m
    left,right=y-x,y+x
    def masses(a):
        return {j:sum(q[a==j]) for j in set(a)}
    u,v,g=map(masses,(left,right,x))
    val=sum((u.get(k,0)-v.get(k,0))**2 for k in set(u)|set(v))
    best=1+sum(b*b for b in g.values())
    deficit=best-val
    most=max(max(u.values()),max(v.values()))
    incompatible=q@((left[:,None]!=left)&(right[:,None]!=right))@q
    assert deficit>=incompatible-1e-9
    assert most>=1-deficit-sqrt(max(0,deficit)/2)-1e-9
    assert (deficit<1e-11)==(most>1-1e-11)
    return dict(norm=m,score=val,max_score=best,deficit=deficit,line=most,conflict=incompatible)
def match(x,y,p,t,a=0):
    phi=np.exp(-1j*np.outer(t,y))
    if a:
        z,g=np.polynomial.legendre.leggauss(a)
        return abs(sum(w*np.exp(1j*t[:,None]*(r*z-u))@(g/2) for w,r,u in zip(p,x,y)))**2
    return abs((phi*np.sinc(np.outer(t,x)/pi))@p)**2
def window(x,y,p,T):
    e=np.r_[y-x,y+x]
    q=p/x
    w=np.r_[q,-q]/sum(q)
    return w@np.sinc((e[:,None]-e)*T/pi)@w
x=np.arange(1.,4.)
p=x/sum(x)
cases=[('straight',x,x,p),('reversed',x,8-x,p),('fold',x,np.array([1.,2.,1.]),p),
       ('cancel',x,np.array([1.,4.,1.]),p),('almost',x,x+np.array([0.,0.,.001]),p),
       ('one radius',x*0+1,x*0,p),('split',x*0+1,2*x,p)]
data=[]
checks=[]
for key,r,w,g in cases:
    res=score(r,w,g)
    S=window(r,w,g,pi)
    if key!='almost': assert abs(S-res['score'])<1e-9
    for n in (12,24,48,96):
        u,h=np.polynomial.legendre.leggauss(n)
        t=pi*(1+u)/2
        for a in (6,12,24,48):
            K=match(r,w,g,t,a)
            c=(h/2)@(K*4*t*t/res['norm']**2)
            checks.append(dict(case=key,times=n,angles=a,estimate=c,error=abs(c-S),
                               angular=max(abs(K-match(r,w,g,t)))))
    assert abs(c-S)<1e-9 and checks[-1]['angular']<1e-9
    rate=3*S*res['norm']**2/(4*pi**2)
    t=pi*rng.uniform(size=150000)**(1/3)
    f=match(r,w,g,t)
    se=f.std(ddof=1)/sqrt(len(t))
    assert abs(f.mean()-rate)<5*se
    data.append(dict(case=key,**res,finite=S,mean_match=rate,sampled=f.mean(),se=se))
save('fronttrace-data',data)
save('fronttrace-grid',checks)
random=[]
for i in range(1200):
    n=rng.integers(2,20)
    r=rng.integers(1,12,n)*1.
    a=rng.integers(-4,5,n)
    if i%5==0: a[:]=a[0]
    g=rng.dirichlet(np.ones(n))
    w=r+2*a
    res=score(r,w,g)
    assert abs(window(r,w,g,pi)-res['score'])<1e-9
    random.append(dict(index=i,**res))
# Three intervals, small mutually conflicting groups.
for d in (.1,.01,.001):
    res=score(np.array([2.,3.,1.]),np.array([2.,3.,3.]),
              np.array([2*(1-2*d),3*d,d])/(2*(1-2*d)+4*d))
    assert abs(res['deficit']-2*d*d)<1e-9 and abs(res['line']-(1-d))<1e-9
save('fronttrace-random',random)
# Continuum Q uniform on [1,2], physical density proportional to radius.
# Straight law gives a fixed endpoint and a continuum. Direct quadrature on increasing windows.
continuous=[]
for T in (1,2,4,8,16,32,64):
    for n in (48,96,192):
        z,g=np.polynomial.legendre.leggauss(n)
        r=(3+z)/2
        t=(1+z)*T/2
        q=g/2
        v=match(r,r,q*r/1.5,t)
        direct=q@(9*t*t*v)
        analytic=q@(abs(1-np.exp(-3j*t)*np.sinc(t/pi))**2)
        continuous.append(dict(T=T,n=n,estimate=direct,integral=analytic,limit=1.))
    assert abs(direct-analytic)<1e-9
save('fronttrace-continuum',continuous)
trials=[]
for row,err in [(data[0],-.0005),(data[3],.0005)]:
    z=.8*row['mean_match']+err
    n=6000
    risk=binom.cdf(75,n,z) if err<0 else binom.sf(75,n,z)
    assert risk<.001
    v=rng.binomial(n,z,50000)
    se=sqrt(z*(1-z)/n/len(v))
    assert abs(v.mean()/n-z)<5*se
    trials.append(dict(case=row['case'],N=n,cut=76,rate=z,risk=risk,batches=len(v),mean=v.mean()/n,se=se))
save('fronttrace-trials',trials)
fig,(a,b)=figure('fronttrace','What survives when a receiver follows an expanding sphere?',(11.1,4.2))
for j,(name,r,w,g) in enumerate([cases[0],cases[3]]):
    for i,(R,Y) in enumerate(zip(r,w)):
        y=6-4*j-i
        a.plot([Y-R,Y+R],[y,y],lw=2,color=gray)
        a.scatter(Y-R,y,color=blue,s=43,zorder=3)
        a.scatter(Y+R,y,color=orange,s=43,zorder=3)
a.set(xlabel='endpoint frequency',yticks=[1,5],yticklabels=['altered','straight'],ylim=(-.6,6.7),
      title='Blue starts add, orange ends subtract')
T=np.geomspace(pi,10000,450)
for j,col in [(0,blue),(4,orange)]:
    key,r,w,g=cases[j]
    b.semilogx(T,[window(r,w,g,t) for t in T],label=key,color=col)
b.axhline(data[4]['score'],color=gray,ls='--',lw=1,label='split limit')
b.set(title='A 0.001 shift resolves slowly',xlabel='duration of scan',ylabel='scaled mean match',ylim=(.72,1.56))
b.legend(ncol=3,fontsize=9)
finish(fig,'fronttrace')
