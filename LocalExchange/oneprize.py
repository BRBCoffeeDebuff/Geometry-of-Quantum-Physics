"""Independent counting/energy simulation and integration over blur and colors."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad
rng=np.random.default_rng(64005)
h=.02;w=.2;L=np.exp(.12)/(.04)
ceiling=(1-2*h/(3*w))/np.e
N=300000
def F(y):
    x=np.log(np.maximum(y,1.e-200))
    return sum(np.clip((.12-abs(x-q))/.04,0.,1.) for q in (0,1))
def penalty(y):return np.minimum(1.,L*y)
def avgF(y):
    # Antiderivative of each trapezoid by ramps.
    knots=np.array([-.12,-.08,.08,.12])
    def prim(x):
        return sum(sum(c*np.maximum(0.,x-q-t)**2 for c,t in zip([1,-1,-1,1],knots))
                   for q in (0,1))/.08
    x=np.log(np.maximum(1.e-200,y))
    return (prim(x+h)-prim(x-h))/(2*h)
from functools import lru_cache
@lru_cache(None)
def mesh(n,j,b):
    u=h*(2*(np.arange(n)+.5)/n-1)
    if not j:return F(b*np.exp(u)).mean()
    check=0.
    for k in range(0,n,128):
        v=u[k:k+128,None]*5
        for color in (0,1):
            check+=F((j*np.exp(v+color)+b)*np.exp(u)).sum()/(2*n*n)
    return check

def meanF(j,b):
    ans=0.
    for c in (0.,1.):
        edges=[c-.1,c+.1]
        for peak in (0.,1.):
            for dx in (-.12,-.08,.08,.12):
                for u in (-h,h):
                    v=np.exp(peak+dx+u)-b
                    if j>0 and v>0 and abs(np.log(v/j)-c)<.1:edges.append(np.log(v/j))
        edges=sorted(set(edges))
        ans+=sum(quad(lambda x:avgF(j*np.exp(x)+b),l,r,epsabs=1.e-11)[0]
                 for l,r in zip(edges,edges[1:]))
    return ans/.4
cases=[('ideal',1.,1.,1.,0.),('groups',1.,.7,1.,0.),('alias',1.,1.,np.e,0.),
       ('silent',1.,1.,0.,1.),('small',1.,1.,1.,.001),('low',.4,1.,1.,0.),
       ('high',3.,1.,1.,0.),('hide',1.,1.,0.,1.)]
rows=[];steps=[];curves=[]
for name,mu,r,j,b in cases:
    ideal=meanF(j,b)
    m=quad(lambda x:penalty(b*np.exp(x)),-h,h)[0]/(.04)
    for n in (16,64,256,1024,4096,8192):
        check=mesh(n,j,b)
        err=abs(ideal-check)
        steps.append(dict(model=name,n=n,mean=check,error=err))
    assert err<1.e-8,(name,err)
    if name=='hide':m=0.
    reward=mu*r*ideal*np.exp(-mu)
    target=reward-2*np.exp(-mu)*m
    count=rng.poisson(mu,N)
    copies=rng.binomial(count,1-r)
    # Only values on zero or one group enter this score.
    freq=np.exp(rng.integers(0,2,N)+rng.uniform(-.1,.1,N))
    y=(b+(count==1)*j*freq)*np.exp(rng.uniform(-h,h,N))
    score=F(y)*(count+copies==1)-2*(count==0)*penalty(y)*(name!='hide')
    rows.append(dict(model=name,mu=mu,one_fraction=r,payment=j,background=b,
                     reward=reward,penalty=reward-target,score=target,observed=score.mean(),
                     err=abs(score.mean()-target)))
    if name!='hide':assert target<=ceiling+1.e-10
    for x in np.linspace(0,4,201):
        curves.append(dict(model=name,mu=x,value=np.exp(-x)*(x*r*ideal-2*m)))
save('oneprize-data',rows);save('oneprize-steps',steps);save('oneprize-series',curves)
fig,(a,b)=figure('oneprize','A false match is exposed by the energy on quiet trials',size=(10.4,4))
for model,c,tag in [('ideal',blue,'Unit'),('groups',orange,'30% doubles'),('alias',green,'Shift by one band')]:
    v=[z for z in curves if z['model']==model]
    a.plot([z['mu'] for z in v],[z['value'] for z in v],c=c,label=tag)
a.scatter([1],[ceiling],c=blue)
a.set(xlabel='Mean groups per launch',ylabel='Mean score',ylim=(-.015,.455))
a.legend(fontsize=8,ncol=2,loc='upper right')
x=np.arange(4)
z=[rows[i] for i in (0,4,3,7)]
b.bar(x-.17,[q['reward'] for q in z],.34,color=gray,label='Reward alone')
b.bar(x+.17,[q['score'] for q in z],.34,color=blue,label='Include quiet penalty')
b.axhline(ceiling,color=orange,ls='--',lw=1.2,label='Ideal ceiling')
b.set(xticks=x,xticklabels=['Unit','Small drift','Silent only','Hide quiet'],ylabel='Mean score',ylim=(-.45,.55))
b.legend(loc='lower left',fontsize=8)
finish(fig,'oneprize')
