"""Least ray length with two interrupted probes. Direct four-variable spherical optimization."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import brentq,minimize
from scipy.linalg import expm

name='longerturn'
rng=np.random.default_rng(75011)
pi=np.pi
eye=np.eye(2)
P=np.array([[[0.,1.],[1.,0.]],[[0.,-1j],[1j,0.]],[[1.,0.],[0.,-1.]]])
north=np.array([0.,0.,1.])
south=-north
u=np.array([[.5,-np.sqrt(3)/2,0.],[.5,np.sqrt(3)/2,0.]])


def cap(e):
    if e==0:
        return 1.,0.
    if e>=pi/3:
        return 2.,pi/3
    def derivative(s):
        return -np.sin(s)+np.sqrt(3*np.sin(e)/np.sin(2*s-e))*np.cos(2*s-e)
    s=brentq(derivative,e,pi/2,xtol=1.e-14)
    return np.cos(s)+np.sqrt(3*np.sin(e)*np.sin(2*s-e)),s


def point(t,p):
    return np.array([np.sin(t)*np.cos(p),np.sin(t)*np.sin(p),np.cos(t)])


def angle(a,b):
    return np.arctan2(np.linalg.norm(np.cross(a,b)),a@b)


def path(e):
    value,s=cap(e)
    t=s-e
    p=np.arctan2(np.sqrt(max(0.,np.sin(e)*np.sin(2*s-e))),np.cos(s))
    return np.array([north,point(pi/2-t,-p),point(pi/2+t,p),south])


def propagate(line):
    w=np.array([1.,0.],complex)
    cost=0.
    score=0.
    for i,(a,b) in enumerate(zip(line,line[1:])):
        ang=angle(a,b)
        if ang>1.e-12:
            axe=np.cross(a,b)
            H=np.einsum('i,ijk->jk',axe/np.linalg.norm(axe),P)*ang/2
            mean=(w.conj()@H@w).real
            cost+=np.sqrt(max(0.,(w.conj()@H@H@w).real-mean**2))
            w=expm(-1j*H)@w
        s=np.einsum('i,kij,j->k',w.conj(),P,w).real
        assert np.linalg.norm(s-b)<1.e-9
        if i<2:
            score+=s@u[i]
    return cost,score


# Full ordered sphere. The constraint uses only the direct path length,
# with no imposed symmetry, common meridian, or reduced solution as a seed.
def solve(e):
    def neg(z):
        a,p,b,q=z
        return -(np.sin(a)*np.cos(p+pi/3)+np.sin(b)*np.cos(q-pi/3))
    def room(z):
        a,p,b,q=z
        x,y=point(a,p),point(b,q)
        return 2*e+b-a-np.arctan2(np.linalg.norm(np.cross(x,y)),x@y)
    cost=[]
    failed=0
    for _ in range(20):
        start=rng.uniform([0,-pi,0,-pi],[pi,pi,pi,pi])
        opt=minimize(neg,start,constraints={'type':'ineq','fun':room},
                     bounds=[(0.,pi),(-2*pi,2*pi)]*2,method='SLSQP',
                     options={'ftol':1.e-12,'maxiter':450})
        if opt.success and room(opt.x)>-1.e-9:
            cost.append(-opt.fun)
        else:
            failed+=1
    return max(cost),min(cost),failed,sum(abs(np.array(cost)-max(cost))>1.e-5)


target=.65*np.sqrt(3)
required=brentq(lambda x:cap(x)[0]-target,0,pi/3)
data=[]
for e in [0.,.00002,.0002,.002,.008,required,.03,.075,.18,.3,.49,.76,1.,pi/3]:
    value,s=cap(e)
    line=path(e)
    cost,score=propagate(line)
    assert abs(score-value)<1.e-8 and abs(cost-pi/2-e)<1.e-8
    if 0<e<pi/3:
        best,worst,fail,sub=solve(e)
        assert abs(best-value)<1.e-5
    else:
        best=worst=fail=sub=''
    data.append(dict(excess=e,score=value,s=s,theta1=pi/2-s+e,theta2=pi/2+s-e,
                     equator=2*np.cos(pi/3-e),power_approx=1+1.5*(1.5*e)**(2/3),
                     propagated=score,uncertainty=cost,best=best,worst=worst,
                     failed=fail,suboptimal=sub))
save(name+'-data',data)

# Independent held-out paths of varying lengths and arbitrary phase order.
checks=[]
for i in range(120):
    n=rng.integers(1,10)
    pts=rng.normal(size=(n,2,3))
    pts/=np.linalg.norm(pts,axis=2,keepdims=True)
    weights=rng.dirichlet(np.ones(n))
    e=y=0.
    for mix,p in zip(weights,pts):
        L,F=propagate(np.vstack((north,p,south)))
        e+=mix*(L-pi/2)
        y+=mix*F
        assert F<=cap(L-pi/2)[0]+1.e-9
    limit=cap(e)[0]
    assert y<=limit+1.e-9
    checks.append(dict(block=i,paths=n,mean_excess=e,score=y,upper=limit))
save(name+'-checks',checks)
r=.65
equator=pi/3-np.arccos(target/2)
power=[dict(score=target,minimum=required,equator=equator,
            phase_plate_extra=r*pi/6,shortest=pi/2,
            required_fraction=2*required/pi)]
save(name+'-comparison',power)
n=32768
limit=cap(.002)[0]
cut=limit+.008+np.sqrt(4*np.log(1000)/n)
trials=[]
for case,c,bias in [('boundary',limit,0.),('boundary adverse',limit,.002),
                    ('phase plate',target,0.),('phase plate adverse',target,-.002),
                    ('slight excess',cap(.003)[0],0.)]:
    rates=.5+c/4+bias
    score=(2*rng.binomial(n,rates,size=(20000,2))/n-1).sum(axis=1)
    trials.append(dict(case=case,n=n,mean=score.mean(),cut=cut,
                       reject=(score>cut).sum(),repeats=len(score)))
save(name+'-trials',trials)

fig,(a,b)=figure(name,'A small detour can change both interference readings',(11.4,4.2))
e=np.linspace(0,pi/3,512)
y=np.array([cap(t)[0] for t in e])
a.plot(e,y,color=blue,lw=2.4,label='Best possible score')
a.plot(e,2*np.cos(pi/3-e),color=orange,lw=1.9,label='Equatorial turn only')
a.scatter([v['excess'] for v in data[1:-1]],[v['best'] for v in data[1:-1]],
          ec=green,fc='white',label='Independent search',zorder=5,s=26)
a.set(xlabel='Extra ray length (radians)',ylabel='Sum of signed means',title='All pole-to-pole paths')
a.legend(fontsize=8,loc='lower right')
e=np.linspace(0,.085,451)
b.plot(e,[cap(t)[0] for t in e],color=blue,lw=2.4)
b.plot(e,2*np.cos(pi/3-e),color=orange,lw=1.9)
for v,c in [(required,blue),(equator,orange)]:
    b.vlines(v,1,target,color=c,ls=':')
    b.scatter([v],[target],color=c,s=36,zorder=4)
    b.text(v+.001,1.025,'%.4f'%v,color=c,fontsize=9)
b.axhline(target,color=gray,ls='--',lw=1)
b.set(xlim=(0,.085),ylim=(1,1.32),xlabel='Extra ray length (radians)',ylabel='Sum of signed means',
      title='At a score of 1.126')
finish(fig,name)
