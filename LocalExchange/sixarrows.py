"""Randomized final axis. The target experiment uses a separate incoming sample."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import roots_legendre
from scipy.spatial.transform import Rotation
from scipy.stats import binom
from scipy.optimize import minimize_scalar
name='sixarrows'
rng=np.random.default_rng(80013)
pi=np.pi
n=270000
poles=np.vstack([np.eye(3),-np.eye(3)])
def dot(x,y):
    return np.sum(x*y,axis=-1)
def sphere(n):
    z=rng.normal(size=(n,3))
    return z/np.linalg.norm(z,axis=1)[:,None]
def cosine(s):
    # Lift a uniform disk using an independent random tangent.
    v=sphere(len(s))
    v-=dot(s,v)[:,None]*s
    v/=np.linalg.norm(v,axis=1)[:,None]
    t=rng.random((len(s),1))
    return s*np.sqrt(t)+v*np.sqrt(1-t)
def change(x,model):
    pole=np.sign(x[:,2,None])*np.array([0.,0.,1.])
    if model=='still':
        return x
    if model=='project':
        return cosine(pole)
    if model=='cone':
        v=rng.uniform(-pi,pi,len(x))
        w=np.column_stack([np.cos(v),np.sin(v),np.zeros_like(v)])
        return np.cos(.1)*pole+np.sin(.1)*w
    if model=='twist':
        v=4*x[:,2]**3+1.5*x[:,0]
        a,b,c=x.T
        return np.column_stack([a*np.cos(v)-b*np.sin(v),a*np.sin(v)+b*np.cos(v),c])
    raise ValueError(model)
rows=[]
for frame,A in [('base',poles),('tilted',Rotation.from_rotvec([.91,-.3,.22]).apply(poles))]:
    s=A[rng.integers(6,size=n)]
    x=cosine(s)
    u=sphere(n)
    for model in ['still','project','cone','twist']:
        y=change(x,model)
        v=change(u,model)
        b=cosine(s)
        zz=np.sign(dot(y,b))
        std=np.mean(np.sign(dot(s,y)))
        m=dot(u,v).mean()
        Q=zz.mean()
        rows.append(dict(frame=frame,model=model,n=n,matched=std,random_sign=Q,
                         mean_dot_uniform=m,ms_chord_uniform=np.mean(dot(v-u,v-u)),
                         ms_chord_six=np.mean(dot(y-x,y-x)),error=Q-2*m/3,
                         sign_se=zz.std()/np.sqrt(n)))
        assert abs(Q-2*m/3)<.008
        if model=='project':
            assert abs(Q-2/9)<.008
        if model=='cone':
            assert abs(Q-np.cos(.1)/3)<.008
# Two preparation menus which do not identify the cost. Integrate the hidden
# multipliers on both sides of the equator, with a separate azimuth grid.
tetra=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
den=1+4/np.sqrt(3)
def weight(model,u):
    x,y,z=u.T
    if model=='tetra':
        return (z-8/np.sqrt(3)*x*y)/den
    return np.where(z<0,z+4/(3*pi),0.)
grids=[]
for steps in [16,64,256]:
    t,w=roots_legendre(steps)
    m=steps*8
    u=np.repeat(np.r_[(t-1)/2,(t+1)/2],m)
    w=np.repeat(np.tile(w,2),m)/(4*m)
    phi=np.tile((np.arange(m)+.5)*2*pi/m,2*steps)
    r=np.sqrt(1-u*u)
    grid=np.column_stack((np.cos(phi)*r,np.sin(phi)*r,u))
    for model,axes in [('tetra',tetra),('missing_south',poles[:-1])]:
        h=weight(model,grid)
        assert np.max(abs(h))<=1
        err=max(abs((w*h)@(4*np.maximum(0,grid@s))) for s in axes)
        corr=(w*h)@u
        exact=1/(3*den) if model=='tetra' else 1/6-1/(3*pi)
        grids.append(dict(menu=model,steps=steps,n=len(u),max_abs_input_shift=err,
                          moment=corr,target=exact,cost_separation=2*corr))
        if steps==256:
            assert err<1e-5 and abs(corr-exact)<1e-8
# Simulate the indistinguishable kernels independently. Reflect the outgoing
# uniform arrow into the preferred hemisphere with the prescribed sign bias.
trials=[]
for model,axes in [('tetra',tetra),('missing_south',poles[:-1])]:
    s=axes[rng.integers(len(axes),size=n)]
    b=cosine(s)
    x=cosine(s)
    u=sphere(n)
    for sign in [-1,1]:
        def kernel(x):
            v=sphere(n)
            q=np.where(rng.random(n)<(1+sign*weight(model,x))/2,1.,-1.)
            v[:,2]=q*abs(v[:,2])
            return v
        y=kernel(x)
        z=kernel(u)
        result=np.sign(dot(y,b)).mean()
        assert abs(result)<.008
        trials.append(dict(menu=model,choice=sign,n=n,last_sign=result,
                           ms_chord=np.mean(dot(u-z,u-z)),max_error=None))
# All six axial final signs are identical under the two maps.
a=np.array([3.,1.,1.])/np.sqrt(11)
b=a[[1,0,2]]
u=sphere(n)
v=np.sign(u@(a-b))[:,None]
assert np.array_equal(np.sign((v*a)@poles.T),np.sign((v*b)@poles.T))
for j,w in enumerate([a,b]):
    z=v*w
    trials.append(dict(menu='six_final',choice=j,n=n,last_sign=None,
                       ms_chord=np.mean(dot(u-z,u-z)),max_error=0))
assert abs(trials[-1]['ms_chord']-trials[-2]['ms_chord']-np.linalg.norm(a-b))<.008
# Conventional spinors. Calculate probability amplitudes for an input, an
# unread z projection and the last analyzer, without hidden arrows.
def spin(s):
    t=np.sqrt((1+s[:,2])/2)
    q=np.divide(s[:,0]+1j*s[:,1],2*t,out=np.ones(len(t),complex),where=t>0)
    return np.column_stack((t,q))
s=poles[rng.integers(6,size=n)]
b=cosine(s)
q=2*dot(abs(spin(s))**2,abs(spin(b))**2)-1
assert abs(q.mean()-2/9)<.008
c=minimize_scalar(lambda d:d/(1-np.cos(d)),bounds=(.1,pi),method='bounded').fun
p0=.5-(1-pi/(4*c))/3+.008
p1=7/18-.008
risk=[dict(n=40000,threshold=14920,upper_null=p0,lower_ideal=p1,
           false_reject=binom.sf(14919,40000,p0),miss=binom.cdf(14919,40000,p1),
           spinor_sign=q.mean())]
for key,vals in [('data',rows),('grid',grids),('trials',trials),('risk',risk)]:
    save(name+'-'+key,vals)
fig,(a,b)=figure(name,'Six preparations can suffice if the last analyzer moves',(11.0,4.15))
t=np.arange(4)
for k,color,dx,lab,scale in [('matched',orange,-.23,'same axis',1),
                             ('random_sign',blue,0,'randomized',1.5),
                             ('mean_dot_uniform',green,.23,'direct sample',1)]:
    a.bar(t+dx,[r[k]*scale for r in rows[:4]],width=.23,color=color,label=lab)
a.set_xticks(t,['identity','projection','cone','twist'])
a.set(ylabel='Estimate of old–new dot product',ylim=(0,1.29))
a.legend(ncol=3,loc='upper center',fontsize=8)
for t,lab in enumerate(['tetrahedron','five inputs','six final axes']):
    for j,color in [(0,blue),(1,orange)]:
        b.bar(t+(j-.5)*.35,trials[2*t+j]['ms_chord'],width=.35,color=color)
b.set_xticks(range(3),['tetrahedron','five inputs','six final axes'])
b.set(ylabel='Mean squared chord',xlabel='Paired rules indistinguishable on the listed tests',ylim=(0,2.65))
finish(fig,name)
print(grids[-2:],risk)
