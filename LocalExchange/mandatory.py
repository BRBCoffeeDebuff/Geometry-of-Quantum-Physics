"""Sphere transition tests. Independent angular quadratures and finite menus."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import eval_legendre,roots_legendre
from scipy.stats import binom
name='mandatory'
rng=np.random.default_rng(80011)
pi=np.pi
n=220000
def dot(x,y):
    return np.sum(x*y,axis=-1)
def unit(n):
    x=rng.normal(size=(n,3))
    return x/np.linalg.norm(x,axis=-1,keepdims=True)
def sample(axis,w,v):
    p=v-dot(v,axis)[:,None]*axis
    p/=np.linalg.norm(p,axis=-1,keepdims=True)
    return w[:,None]*axis+np.sqrt(1-w*w)[:,None]*p
def sign(x):
    return np.where(x<0,-1,1)
def polar(c):
    return np.array([np.sqrt(1-c*c),0.,c])
s=polar(1.)
x=sample(s,np.sqrt(rng.random(n)),unit(n))
other=unit(n)
random_axis=unit(n)
w=np.sqrt(rng.random(n))
rows=[]
for h in [1.,.5,0.,-.75,-1.,None]:
    a=polar(h) if h is not None else random_axis
    y=sign(dot(x,a))
    pole=y[:,None]*a
    b=polar(.5) if h==1 else np.array([-.4,.8,np.sqrt(.2)])
    target=(1+dot(s,a))*(1+dot(a,b))/4
    expect=(pi/2-pi/4*abs(dot(x,a))).mean()
    for rule in ['independent','square_root']:
        state=sample(pole,w,other) if rule=='independent' else sample(pole,np.sqrt(dot(x,pole)),x)
        z=sign(dot(state,b))
        obs=np.mean((y>0)&(z>0))
        cost=np.arccos(dot(x,state).clip(-1,1))
        if rule=='independent':
            assert abs(obs-target.mean())<.006 and abs(cost.mean()-expect)<.005
            if h is None:
                assert abs(cost.mean()-3*pi/8)<.005
        if h==1 and rule=='square_root':
            assert abs(obs-27/32)<.006
        rows.append(dict(model=rule,initial_dot_axis='uniform' if h is None else h,
                         n=n,joint=obs,ideal=target.mean(),error=obs-target.mean(),
                         mean_angle=cost.mean(),mean_angle_independent=expect,
                         peak_angle=cost.max()))
eigen=[]
u,W=roots_legendre(72)
for l in range(21):
    t=(1+u)/2
    mult=np.dot(W,t*(eval_legendre(l,t)+eval_legendre(l,-t)))/4
    formula=0. if l%2 else -eval_legendre(l,0)/((l-1)*(l+2))
    assert abs(mult-formula)<1e-12
    eigen.append(dict(degree=l,cosine=mult,formula=formula))
# Discretize the even cosine transform with directions representing antipodal pairs.
matrices=[]
for m in [12,36,96,192]:
    xgrid=unit(m)
    xgrid[xgrid[:,2]<0]*=-1
    zgrid=unit(2*m)
    A=np.abs(zgrid@xgrid.T)/m
    h=rng.uniform(-1,1,m)
    recovered=np.linalg.lstsq(A,A@h,rcond=None)[0]
    sv=np.linalg.svd(A,compute_uv=False)
    matrices.append(dict(cols=m,inputs=2*m,min_sv=sv[-1],max_sv=sv[0],
                         condition=sv[0]/sv[-1],recovery_error=abs(h-recovered).max()))
    assert matrices[-1]['recovery_error']<1e-9
# 5 pure inputs and 6 longitude sectors of the plus hemisphere. Fit a null direction.
axes=unit(6)
def weights(m):
    d,W=roots_legendre(m)
    t=(1+d)/2
    phi=(np.arange(6)[:,None]+(1+d[None,:])/2)*2*pi/6
    xy=np.sqrt(1-t*t)
    ux=xy[None,:,None]*np.cos(phi)[:,None,:]
    uy=xy[None,:,None]*np.sin(phi)[:,None,:]
    return np.array([np.einsum('ijk,j,k->i',np.maximum(0,v[0]*ux+v[1]*uy+
                     v[2]*t[None,:,None]),W,W)/12 for v in axes])
coarse=weights(128)
fine=weights(384)
f=np.linalg.svd(coarse[:-1],full_matrices=True)[2][-1]
f/=abs(f).max()
challenge=[]
for j,v in enumerate(axes):
    change=.25*f@fine[j]
    challenge.append(dict(axis=j,fit=int(j<5),x=v[0],y=v[1],z=v[2],
                          coarse_shift=.25*f@coarse[j],refined_shift=change,
                          base_AA=.25*(1+v[2])))
assert max(abs(r['refined_shift']) for r in challenge[:5])<1e-4
assert abs(challenge[-1]['refined_shift'])>.0001
risk=[dict(n=3000,highest_reject=2390,redraw_upper=.76,root_lower=27/32-.01,
           reject_root_if_low=binom.cdf(2390,3000,27/32-.01),
           reject_redraw_if_high=binom.sf(2390,3000,.76))]
for tag,data in [('data',rows),('grid',matrices),('multipliers',eigen),('trials',challenge),
                 ('sectors',[dict(sector=j,h=v) for j,v in enumerate(f)]),('risk',risk)]:
    save(name+'-'+tag,data)
fig,(a,b)=figure(name,'What the arrow must forget when every input is allowed',(10.8,4.15))
t=np.arange(5)
for rule,color,dx,lab in [('independent',blue,-.16,'independent redraw'),('square_root',orange,.16,'square root')]:
    yy=[r['error'] for r in rows if r['model']==rule][:5]
    a.bar(t+dx,100*np.array(yy),width=.31,color=color,label=lab)
a.axhline(0,color=gray,lw=.8)
a.set_xticks(t,['aligned','0.5','0','−0.75','opposite'])
a.set(xlabel='Initial direction dotted with first axis',ylabel='AA error (percentage points)')
a.legend(fontsize=8)
b.bar(range(6),100*np.array([r['refined_shift'] for r in challenge]),color=[blue]*5+[orange])
b.set_xticks(range(6),['1','2','3','4','5','held out'])
b.axhline(0,color=gray,lw=.8)
b.set(xlabel='Five preparations used to conceal a changed rule',ylabel='Change in AA (percentage points)')
finish(fig,name)
print(risk,matrices[-1])
