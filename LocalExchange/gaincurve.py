"""Independent dynamics and steering comparison for the finite star."""
from common import np, save, figure, finish, green, blue, orange, gray
from scipy.integrate import solve_ivp
from scipy.spatial import cKDTree

name = 'gaincurve'
rng = np.random.default_rng(74014)
p0,p1 = .70,.02


def evolve(d,e,T,rtol=2e-10,gain=.4):
    d,e = np.broadcast_arrays(np.atleast_1d(d),np.atleast_1d(e))
    z = np.zeros((3,len(d)),complex)
    z[0] = 1.
    def rhs(s,y):
        u,v,w = y.reshape(z.shape)
        a = -.2+1.4*s*s*(3-2*s)
        b = gain*np.sin(np.pi*s)**2/np.sqrt(2)
        return (-1j*T*np.array([a*u+b*(v+w),d*v+b*u,e*w+b*u])).ravel()
    f = solve_ivp(rhs,(0.,1.),z.ravel(),t_eval=[1.],rtol=rtol,atol=rtol*.002,
                  method="DOP853")
    assert f.success
    q = abs(f.y[:,-1].reshape(z.shape))**2
    assert np.max(abs(q.sum(0)-1.))<1e-7
    return q[1:].T


def solve(x,p,T,**kw):
    return evolve(x/(p+x),(1-x)/(2-p-x),T,**kw)


def mid(n):
    return (np.arange(n)+.5)/n


def split(q,h=.20):
    return (q.min(axis=1)>=h).mean()


curves = {}
rows = []
for T in (8,32,128):
    for p in [p0,p1,.5,.17]:
        for n in [256,512,1024]:
            q = solve(mid(n),p,T)
            if n==1024:
                curves[T,p] = q
            # Both conjugate tags. Their relative weights drop out for symmetric tests.
            val = split(q)
            rows.append(dict(T=T,p=p,n=n,both=val,both_guarded=split(q,.21),
                             both_possible=split(q,.19),center=1-q.sum(1).mean(),
                             mean_low=q.min(1).mean(),first= q[:,0].mean(),
                             mean_first_mixed=q.mean(),product=(4*q.prod(1)).mean()))
save(name+'-data',rows)
assert abs(split(curves[32,p0])-.6340625)<.002

checks = []
for T in (1,8,32,128):
    for p in [p0,p1,.5,.17]:
        x = np.r_[np.linspace(0,1,65),p]
        q = solve(x,p,T)
        refined = solve(x,p,T,rtol=2e-12)
        swap = solve(1-x,1-p,T)[:,::-1]
        off = solve(x,p,T,gain=0.)
        errors = [abs(q-refined).max(),abs(q-swap).max(),
                  abs(q[-1,0]-q[-1,1]),abs(off).max()]
        assert max(errors)<1e-7
        checks.append(dict(T=T,p=p,refined=errors[0],swap=errors[1],tie=errors[2],
                           zero=errors[3]))
save(name+'-checks',checks)

# Centered differences on a mixed physical and mathematical detuning grid.
# Only rank diagnostics. No small determinant threshold enters the inference.
rank = []
for T in [.125,1,8,32,128]:
    d = np.array([.1,.35,.52,.71,1.2])
    e = np.array([.66,.74,.24,.44,-.2])
    for step in [1e-4,1e-5]:
        u = (evolve(d+step,e,T)-evolve(d-step,e,T))/(2*step)
        v = (evolve(d,e+step,T)-evolve(d,e-step,T))/(2*step)
        for j,det in enumerate(u[:,0]*v[:,1]-v[:,0]*u[:,1]):
            rank.append(dict(T=T,d=d[j],e=e[j],step=step,jacobian=det))
save(name+'-rank',rank)

# Distance to sampled reference points is an upper bound on distance to
# the true curve up to integration error. Refine the reference separately.
dist = []
for T in [8,32,128]:
    for n in [512,2048,8192]:
        x = np.linspace(0,1,n+1)
        ref = solve(x,p0,T)
        tree = cKDTree(np.vstack([ref,ref[:,::-1]]))
        for p in [p0,p1,.5,.17]:
            distances = tree.query(curves[T,p],p=np.inf)[0]
            for h in [1e-4,.001,.01,.02,.05]:
                dist.append(dict(T=T,p=p,n_reference=n+1,n_test=1024,radius=h,
                                 near_fraction=(distances<=h).mean(),
                                 median=np.median(distances),max_distance=distances.max()))
save(name+'-distance',dist)

# Check the quantum reference directly via the two remote bras and random
# complete local effects. No remote outcome is postselected away.
ref = []
A = rng.normal(size=(15,2))+1j*rng.normal(size=(15,2))
val,V = np.linalg.eigh(A.conj().T@A)
A = A@V@np.diag(1/np.sqrt(val))@V.conj().T
for p in [p0,p1,.5,.17]:
    W = np.array([[np.sqrt(p),np.sqrt(1-p)],
                  [np.sqrt(1-p),-np.sqrt(p)]])
    bell = np.eye(2)/np.sqrt(2)
    unnormalized = W@bell
    joint = abs(unnormalized@A.T)**2
    reduced = (abs(A)**2).sum(1)/2
    assert abs(joint.sum(0)-reduced).max()<1e-12
    assert abs(joint.sum(1)-.5).max()<1e-12
    ref.append(dict(p=p,tag0=joint[0].sum(),tag1=joint[1].sum(),
                    max_discrepancy=abs(joint.sum(0)-reduced).max()))
save(name+'-quantum',ref)

# Do not refit the interval to a simulated grid.
lo,hi = 2275/4096-.02,507/4096+.02
gap = lo-hi
assert gap>.15
trials = []
for n in [128,512,2048]:
    width = np.sqrt(np.log(1000)/n)
    for label,u,v in [('boundary',lo,hi),('equal',.5,.5),
                        ('direct',split(curves[32,p0]),split(curves[32,p1]))]:
        diff = (rng.binomial(n,u,20000)-rng.binomial(n,v,20000))/n
        trials.append(dict(case=label,n=n,first=u,second=v,minimum=gap,allowance=width,
                           reject_below=gap-width,rejects=(diff<gap-width).sum(),
                           repeats=len(diff)))
save(name+'-trials',trials)

fig,(a,b) = figure(name,'Changing the remote basis would change these local records',(10.9,4.7))
for p,col in [(p0,blue),(p1,orange)]:
    q = curves[32,p]
    a.plot(*q.T,color=col,lw=2.3,label=f'Basis {p:.2f}')
    a.plot(*q[:,::-1].T,color=col,lw=2.3)
a.fill_between([.2, .8],[.8,.2],[.2,.2],color=green,alpha=.12)
a.text(.295,.275,'Both arms\nat least 20%',color=green,fontsize=9)
a.set(xlabel='First deposit / incident action',ylabel='Second deposit / incident action',
      xlim=(-.02,1.02),ylim=(-.02,1.02),aspect='equal',title='Duration 32, both remote tags kept')
a.legend(loc='upper right',fontsize=9)
pos = np.array([0.,1.])
truth = [split(curves[32,p]) for p in (p0,p1)]
for i,(lower,upper,col) in enumerate([(2275/4096,1357/2048,blue),(11/128,507/4096,orange)]):
    b.plot([i,i],[lower,upper],color=col,lw=9,solid_capstyle='round',alpha=.48)
    b.scatter(i,truth[i],s=55,c=col,zorder=3)
    b.text(i+.10,truth[i],f'{truth[i]:.1%}',va='center',color=col,fontsize=11)
b.plot([0,1],[.33,.33],color=gray,ls='--',lw=1.5)
b.text(.5,.35,'Any fixed quantum meter must be level',ha='center',fontsize=8.6)
b.text(.5,.288,'Illustrative common rate',ha='center',color=gray,fontsize=8.4)
b.set(xticks=pos,xticklabels=['Basis 0.70','Basis 0.02'],xlim=(-.4,1.52),ylim=(0,.8),
      title='Certified ranges with ±0.01 meter error',ylabel='Fraction reaching 20% in both arms')
finish(fig,name)
