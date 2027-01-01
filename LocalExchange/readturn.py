"""Measure sign disagreement, actual arrow angles and an independent spinor law."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linear_sum_assignment
from scipy.stats import binom
name='readturn'
rng=np.random.default_rng(80010)
pi=np.pi
n=260000
def unit():
    u=rng.normal(size=(n,3))
    return u/np.linalg.norm(u,axis=1)[:,None]
def dot(x,y):
    return np.sum(x*y,axis=1)
def sep(x,y):
    return np.arctan2(np.linalg.norm(np.cross(x,y),axis=1),dot(x,y))
def sign(t):
    return np.where(t>=0,1,-1)
def update(x,pole,redraw=False):
    z=dot(x,pole).clip(0,1)
    u=unit() if redraw else x
    v=u-dot(u,pole)[:,None]*pole
    v/=np.linalg.norm(v,axis=1)[:,None]
    w=np.sqrt(rng.random(n) if redraw else z)
    return w[:,None]*pole+np.sqrt(1-w*w)[:,None]*v

a,b,x=unit(),unit(),unit()
first=sign(dot(x,a))
pole=first[:,None]*a
delta=dot(pole,b)
def spinor(r):
    c=np.sqrt((1+r[:,2])/2)
    return np.array([c,(r[:,0]+1j*r[:,1])/(2*c)]).T
def prob(r,s):
    return abs(dot(spinor(r).conjugate(),spinor(s)))**2
p=prob(pole,b)
assert abs(p-(1+delta)/2).max()<1e-8
rows=[]
bins=[]
outputs={}
for tag in ['passive','rank','redraw','spinor']:
    if tag=='spinor':
        z=sign(p-rng.random(n))
        mean=peak=''
    else:
        y=x if tag=='passive' else update(x,pole,tag=='redraw')
        z=sign(dot(y,b))
        cost=sep(x,y)
        mean,peak=cost.mean(),cost.max()
        if tag=='rank':
            assert abs(mean-(1-pi/4))<.005
            assert abs(peak-(np.arccos(1/3)-np.arccos(1/np.sqrt(3))))<.0001
    outputs[tag]=z
    D=np.mean(z!=sign(delta))
    target=1/pi if tag=='passive' else .25
    assert abs(D-target)<.006
    rows.append(dict(method=tag,n=n,D=D,expected=target,mean_radians=mean,
                     max_radians=peak,observed_lower=1-pi*D))
    for j in range(12):
        left,right=-1+j/6,-1+(j+1)/6
        mask=(delta>=left)&(delta<right)
        expected=(1-np.arccos(delta[mask])/pi if tag=='passive' else (1+delta[mask])/2)
        bins.append(dict(method=tag,axis_cos=(left+right)/2,N=mask.sum(),
                         plus=np.mean(z[mask]>0),predicted=expected.mean()))
# Challenge fixed first axis. A mixture of opposite cosine laws has fair signs.
fixed=np.zeros_like(a)
fixed[:,2]=1.
north=update(x,fixed,True)
unmoved=sign(rng.normal(size=n))[:,None]*north
meas=sign(dot(unmoved,fixed))
D=np.mean(sign(dot(unmoved,b))!=meas*sign(dot(fixed,b)))
assert abs(D-.25)<.006
challenge=[dict(case='fixed_axis_prepared',n=n,observed=D,ideal=.25,score='disagreement')]
# With the same axis twice, the deterministic rank update acts twice on one number.
axis=np.zeros_like(a)
axis[:,0]=np.sqrt(.75)
axis[:,2]=.5
init=sign(dot(x,fixed))[:,None]*fixed
for tag in ['rank','redraw']:
    one=update(x,init,tag=='redraw')
    two=update(one,init,tag=='redraw')
    assert (sign(dot(two,fixed))==init[:,2]).all()
    agree=np.mean(sign(dot(two,axis))==init[:,2])
    challenge.append(dict(case='repeat_'+tag,n=n,observed=agree,ideal=.75,score='agreement'))
    assert abs(agree-.75)<.006 if tag=='redraw' else abs(agree-.75)>.02
grids=[]
for m in (32,128,512):
    u=(np.arange(m)+.5)/m
    old=np.arccos(u)
    new=np.arccos(np.sqrt(u))
    # Independent dense assignment. The order is scrambled first.
    cost=abs(old[:,None]-rng.permutation(new)[None,:])
    i,j=linear_sum_assignment(cost**2)
    vals=cost[i,j]
    assert np.max(abs(vals-(old-new)))<1e-8
    grids.append(dict(grid=m,mean=vals.mean(),RMS=np.sqrt(np.mean(vals**2)),
                      max=vals.max(),mean_error=abs(vals.mean()-(1-pi/4))))
assert grids[-1]['mean_error']<.002
risk=[dict(n=6000,highest_reject=1703,passive_lower=1/pi-.01,quantum_upper=.26,
           false_reject=binom.cdf(1703,6000,1/pi-.01),miss=binom.sf(1703,6000,.26))]
assert risk[0]['false_reject']<.005
for key,d in [('data',rows),('angles',bins),('grid',grids),('trials',challenge),('risk',risk)]:
    save(name+'-'+key,d)
fig,(a0,b0)=figure(name,'What has to change after the first answer?',(10.7,4.15))
u=np.linspace(-1,1,501)
a0.plot(u,1-np.arccos(u)/pi,color=gray,ls='--',label='passive hemisphere')
a0.plot(u,(1+u)/2,color=blue,label='qubit projection')
for t,col,marker in [('rank',orange,'o'),('redraw',green,'+')]:
    pts=[d for d in bins if d['method']==t]
    a0.scatter([d['axis_cos'] for d in pts],[d['plus'] for d in pts],color=col,
               marker=marker,label=t,s=30,facecolors='none' if t=='rank' else col)
a0.set(xlabel='Cosine between first outcome pole and next axis',ylabel='Second plus probability')
a0.legend(fontsize=8)
u=np.linspace(0,1,501)
travel=(np.arccos(u)-np.arccos(np.sqrt(u)))*180/pi
b0.plot(u,travel,color=orange)
b0.axhline((1-pi/4)*180/pi,color=blue,ls='--',label='mean over uniform heights')
b0.set(xlabel='Original height above the chosen equator',ylabel='Angular displacement (degrees)',ylim=(0,18))
b0.legend(loc='lower center',fontsize=8)
finish(fig,name)
print(rows,grids[-1])
