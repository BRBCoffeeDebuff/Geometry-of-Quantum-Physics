"""Direction codebooks for a single return score."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import combinations
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.stats import binom
name='menucost'
rng=np.random.default_rng(80015)
pi=np.pi
n=260000
def exact(L,m):
    c=np.cos(L)
    if m==1:
        return .5*(1-c)
    if m==2:
        return 1-c
    return 1-c*m/pi*np.arctan(c*np.tan(pi/m))
def integral(L,m):
    if L==0:
        return 0.
    def val(z):
        p=np.arctan2(z,np.cos(L)*np.sqrt(1-z*z))/pi
        return 2*z*min(1,m*p)*np.sin(L)**2
    return quad(val,0,1,epsabs=1e-11,epsrel=1e-11,limit=220)[0]
data=[]
for m in [1,2,3,4,5,7,8,16,32,64,256]:
    Lmin=brentq(lambda L:exact(L,m)-1/3,0,pi/2)
    for d in [0,35,41,45,60,90]:
        L=np.radians(d)
        f=exact(L,m)
        numeric=integral(L,m)
        data.append(dict(M=m,cap=d,max_negative=f,quadrature=numeric,error=numeric-f,
                         min_angle_deg=np.degrees(Lmin),known_label=np.sin(L)**2))
        assert abs(numeric-f)<1e-7
def circle(ang,cap):
    return np.column_stack((np.sin(cap)*np.cos(ang),np.sin(cap)*np.sin(ang),
                            np.cos(cap)*np.ones_like(ang)))
def random_unit():
    v=rng.normal(size=(n,3))
    return v/np.linalg.norm(v,axis=1)[:,None]
def dot(u,v):
    return np.sum(u*v,axis=1)
# Generate pure inputs and their cosine arrows first, then form tangent frames.
s=random_unit()
def experiment(s):
    u=random_unit()
    u-=dot(u,s)[:,None]*s
    u/=np.linalg.norm(u,axis=1)[:,None]
    t=rng.random((n,1))
    x=s*np.sqrt(t)+u*np.sqrt(1-t)
    b=random_unit()
    b-=dot(b,x)[:,None]*x
    b/=np.linalg.norm(b,axis=1)[:,None]
    return np.column_stack([dot(s,b),dot(s,np.cross(x,b)),dot(s,x)])
def code(v,d,m,rule):
    ang=np.arange(m)*2*pi/m
    if rule=='cluster':
        ang=ang*.23
    if rule=='repeat':
        ang*=0
    candidates=circle(ang,np.radians(d))
    products=v@candidates.T
    choice=np.argmin(products,axis=1)
    if rule=='random_receiver':
        choice=rng.integers(0,m,n)
    rate=(products[np.arange(n),choice]<0).mean()
    return rate
v=experiment(s)
trials=[]
for d,m in [(45,1),(45,2),(45,3),(45,4),(45,8),(41,7),(60,3),(35,12)]:
    for rule in ['regular','cluster','repeat','random_receiver']:
        rate=code(v,d,m,rule)
        bound=exact(np.radians(d),m)
        assert rate<=bound+.006
        if rule=='regular':
            assert abs(rate-bound)<.006
        elif rule in ['repeat','random_receiver']:
            assert abs(rate-exact(np.radians(d),1))<.006
        trials.append(dict(cap=d,M=m,rule=rule,n=n,observed=rate,bound=bound))
# A trial-independent random rotation of the tangent frame is already included.
conditional=[]
mix=1/(3*exact(pi/4,3))
for label,s0,truth in [('aligned',[0.,0.,1.],0.),('perpendicular',[1.,0.,0.],.5)]:
    v=experiment(np.tile(s0,(n,1)))
    choose=v@circle(np.arange(3)*2*pi/3,pi/4).T
    f=np.mean((np.min(choose,axis=1)<0)&(rng.random(n)<mix))
    conditional.append(dict(input=label,negative=f,ideal=truth,n=n,mix=mix))
    assert abs(f-1/3)<.006
# Exhaustive maximization on a discrete angular alphabet. Common circle
# rotation is redundant. At each height, a covered direction receives one count.
grids=[]
for N,m in [(12,2),(12,3),(12,4),(18,3),(20,4),(24,3),(24,4)]:
    ang=np.arange(N)*2*pi/N
    centers=circle(ang,pi/4)
    B=350
    v=np.sqrt((np.arange(B)+.5)/B)
    a=ang+.13/N
    dirs=np.column_stack([np.outer(np.sqrt(1-v*v),np.cos(a)).ravel(),
                           np.outer(np.sqrt(1-v*v),np.sin(a)).ravel(),np.repeat(v,N)])
    hit=(centers@dirs.T)<0
    def score(idx):
        return np.any(hit[list(idx)],axis=0).sum()
    vals=[score((0,)+ids) for ids in combinations(range(1,N),m-1)]
    reg=score(range(0,N,N//m))
    assert max(vals)==reg
    grids.append(dict(N=N,m=m,examined=len(vals),best=max(vals)/(B*N),
                      regular=reg/(B*N),limit=exact(pi/4,m)))
p0=exact(pi/4,2)+.006
p1=1/3-.006
risk=[dict(n=30000,threshold=9390,upper_null=p0,lower_ideal=p1,
           false_reject=binom.sf(9389,30000,p0),miss=binom.cdf(9389,30000,p1))]
for key,vals in [('data',data),('trials',trials),('grid',grids),('risk',risk),
                 ('conditional',conditional)]:
    save(name+'-'+key,vals)
fig,(a,b)=figure(name,'One bit can pick two turns. At 45° that is too few.',(11,4.15))
mm=[1,2,3,4,8,16]
a.bar(range(6),[exact(pi/4,m) for m in mm],color=[blue,blue,green,green,green,green])
a.axhline(1/3,color=orange,ls='--',label='projective target')
a.set_xticks(range(6),mm)
a.set(ylabel='Largest negative rate at 45°',xlabel='Number of choices per trial',ylim=(0,.60))
a.legend(loc='upper left',fontsize=8)
for l,col in [(0,blue),(1,green)]:
    q=[0.,.5] if l==0 else [i['negative'] for i in conditional]
    b.bar(np.arange(2)+(l-.5)*.31,q,width=.31,color=col,label=['projection','three choices'][l])
b.set_xticks([0,1],['aligned','perpendicular'])
b.axhline(1/3,color=gray,ls='--',label='uniform average')
b.set(xlabel='Preparation relative to the intervening axis',ylabel='Negative return probability',ylim=(0,.63))
b.legend(loc='upper left',fontsize=8)
finish(fig,name)
print(risk,conditional)
