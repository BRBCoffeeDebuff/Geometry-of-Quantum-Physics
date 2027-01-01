"""Stress of isotropic Maxwell modes versus a Lorentz invariant background."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import roots_legendre
from itertools import combinations
name='nullstress'
rng=np.random.default_rng(71018)
eta=np.diag([-1.,1.,1.,1.])
target=np.diag([1.,1/3,1/3,1/3])
axes=np.eye(3)

def fields(d):
    # Lower indices in signature -+++.
    ref=axes[np.argmin(abs(d),axis=1)]
    e=np.cross(d,ref)
    e/=np.linalg.norm(e,axis=1)[:,None]
    b=np.cross(d,e)
    energy=(np.sum(e**2,axis=1)+np.sum(b**2,axis=1))/2
    stress=np.zeros((len(d),4,4))
    stress[:,0,0]=energy
    stress[:,0,1:]=stress[:,1:,0]=-np.cross(e,b)
    stress[:,1:,1:]=energy[:,None,None]*np.eye(3)
    for field in [e,b]:
        stress[:,1:,1:]-=field[:,:,None]*field[:,None,:]
    return stress

rows=[]
for n in [1,3,12]:
    z,w=roots_legendre(n)
    phi=np.arange(2*n)*np.pi/n
    x,y=np.sqrt(1-z[:,None]**2)*np.array([np.cos(phi),np.sin(phi)])[:,None,:]
    d=np.column_stack((x.ravel(),y.ravel(),np.repeat(z,2*n)))
    t=np.einsum('n,nij->ij',np.repeat(w/(4*n),2*n),fields(d))
    if n>=3:
        assert np.linalg.norm(t-target)<1e-10
    rows.append(dict(rule='product',n=len(d),max_error=abs(t-target).max(),largest_se=0,
                     energy=t[0,0],px=t[1,1],py=t[2,2],pz=t[3,3]))

def sample(n):
    d=rng.normal(size=(n,3))
    d/=np.linalg.norm(d,axis=1)[:,None]
    return d,fields(d)

for n in [2000,40000]:
    d,t=sample(n)
    se=t.std(axis=0,ddof=1)/np.sqrt(n)
    m=t.mean(axis=0)
    assert np.all(abs(m-target)<5*se+1e-10)
    rows.append(dict(rule='random',n=n,max_error=abs(m-target).max(),largest_se=se.max(),
                     energy=m[0,0],px=m[1,1],py=m[2,2],pz=m[3,3]))
save(name+'-data',rows)

def light(n):
    return np.r_[1.,n/np.linalg.norm(n)]

dirs=np.vstack((axes,-axes,[(x+y)/np.sqrt(2) for x,y in combinations(axes,2)]))
hold=light(np.array([2.,3.,6.]))
ij=np.triu_indices(4)
def red(k):
    return np.outer(k,k)[ij]*np.where(ij[0]==ij[1],1.,2.)

design=np.array([red(light(d)) for d in dirs])
rank=[]
for n in [8,9]:
    _,s,v=np.linalg.svd(design[:n],full_matrices=True)
    assert np.linalg.matrix_rank(design[:n])==n
    k=v[n:]
    residue=np.linalg.norm(k@red(hold))
    if n==9:
        assert residue<1e-10 and np.linalg.norm(design@eta[ij])<1e-10
    else:
        assert residue>1e-2
    rank.append(dict(directions=n,rank=n,nullity=len(k),smallest_singular=s[-1],
                     unseen_at_holdout=residue))
save(name+'-rank',rank)

data=[]
flow=fields(axes[:1])[0]
for r in sorted(set(list(np.linspace(-1,1,51))+[np.log(2)])):
    B=np.eye(4)
    B[:2,:2]=[[np.cosh(r),np.sinh(r)],[np.sinh(r),np.cosh(r)]]
    u=B[:,0]
    ell=light(axes[0])
    assert np.linalg.norm(B.T@eta@B-eta)<1e-10
    for label,A in [('radiation',target),('metric',-eta),('flow',flow)]:
        boosted=B.T@A@B
        assert abs(ell@boosted@ell-np.exp(2*r)*(ell@A@ell))<1e-10
        data.append(dict(case=label,rapidity=r,density=u@A@u,null=ell@boosted@ell,
                         trace=np.trace(eta@A),holdout=hold@A@hold))
save(name+'-boost',data)
trials=[]
d,t=sample(500)
obs=np.einsum('i,nij,j->n',hold,t,hold)
assert np.max(abs(obs-(1-d@hold[1:])**2))<1e-10
for flag,score,mu in [('metric',np.zeros(500),0.),('radiation',obs,4/3)]:
    margin=abs(mu-.6)-.05
    bound=np.exp(-2*500*(margin/4)**2)
    assert bound<.001 and abs(score.mean()-mu)<=5*score.std(ddof=1)/np.sqrt(500)+1e-10
    trials.append(dict(case=flag,n=500,target=mu,observed=score.mean(),bias=.05,risk=bound))
save(name+'-trials',trials)

fig,(a,b)=figure(name,'Two tensors with the same energy in one frame',(11,4))
for label,col in [('radiation',blue),('metric',orange),('flow',gray)]:
    rr=[z for z in data if z['case']==label]
    z=[t['rapidity'] for t in rr]
    for ax,k in [(a,'density'),(b,'null')]:
        ax.plot(z,[t[k] for t in rr],color=col,label=label)
a.set(xlabel='Observer rapidity along x',ylabel='Measured energy density',title='Only the metric gives a constant')
b.set(xlabel='Boost rapidity along x',ylabel='Stress on a boosted lightlike vector',title='A metric shift drops out')
a.legend(fontsize=8)
b.text(.91,.34,'flow and metric coincide',ha='right',color=gray,fontsize=9)
finish(fig,name)
