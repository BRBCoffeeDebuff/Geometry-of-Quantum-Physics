"""Independent optical variations on four complex amplitude rows."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import betainc, beta, logsumexp
from scipy.integrate import quad
from scipy.stats import binom
from itertools import product
name='privaterows'
rng=np.random.default_rng(78011)
# Two digits name the settings from the CEG list. Guard rows in the seven bases.
ray={'15':[0,0,1,0],'13':[1,1,0,0],'17':[1,-1,0,0],
     '25':[0,1,0,0],'28':[1,0,1,0],'24':[1,0,-1,0],
     '34':[1,-1,1,-1],'37':[0,0,1,1],'48':[0,1,0,-1],'78':[1,1,-1,1]}
guard={'12':[0,0,0,1],'36':[1,-1,-1,1],'46':[1,1,1,1],
       '59':[1,0,0,1],'56':[1,0,0,-1],'79':[1,1,1,-1],'89':[-1,1,1,1]}
V='1234578'
psi=np.array([0,1,-1,0])/np.sqrt(2)
def unit(v):return np.array(v)/np.linalg.norm(v)

order=['13 15 17 12','24 28 25 12','13 34 36 37','24 34 48 46',
       '56 15 25 59','78 79 17 37','78 28 48 89']
L=np.array([s.split() for s in order])
scored=np.isin(L,list(ray))
active=np.isin(L,['17','25','34'])
targets=np.isin(L,['78','28','48'])
W=np.array([[unit((ray|guard)[e]) for e in line] for line in L])
assert np.max(abs(W@W.transpose(0,2,1)-np.eye(4)))<1e-8
h=.00025
b=.0075
a=1-2*b
rows_all=np.array([unit(q) for q in (ray|guard).values()])
min_gap=min(np.linalg.norm(x-y) for i,x in enumerate(rows_all) for y in rows_all[i+1:])
assert a*min_gap>2*(a*h+b)
for e in ray:
    where,jj=np.where(L==e)
    assert ''.join(V[i] for i in where)==e and len(set(jj))==1
phase=2*np.arcsin(h/2)
U=W*np.exp(1j*phase*np.array([-1]*6+[1])[:,None,None])
assert np.max(np.linalg.norm(U-W,axis=2))<=h+1e-12
def distance(x,tol):
    return 2*(1-2*x)*tol*np.sqrt(1-tol*tol/4)
def tv(x,tol):
    if x==0:return 1. if tol>0 else 0.
    z=min(1.,distance(x,tol)/(2*x))
    return betainc(.5,4.5,z*z)
def ceiling(d):
    return (6+max(d,2*d*(1-d),3*d*(1-d)**2))/7
def reference(x,tol):
    return .95*((1-2*x)**2*(1-2*tol**2)+2*x*x/5)
d=tv(b,h)
# Independent cross-section quadrature and Monte Carlo using polar sampling.
caps=[]
for z in [0.,a*np.sin(phase)/b,.02,.1,.2,.55,.99,1.]:
    value=betainc(.5,4.5,z*z)
    area=2*quad(lambda t:(1-t*t)**3.5,0,z,epsabs=1e-13,epsrel=1e-13)[0]/beta(.5,4.5)
    assert abs(value-area)<1e-8
    x=rng.normal(size=(262144,8))
    x/=np.linalg.norm(x,axis=1,keepdims=True)
    x*=rng.random((len(x),1))**(1/8)
    outside=np.linalg.norm(x+np.array([2*z]+[0]*7),axis=1)>1.
    se=np.sqrt(value*(1-value)/len(x))
    assert abs(outside.mean()-value)<6*se+1e-8
    caps.append(dict(half_separation=z,tv=value,slice=area,observed=outside.mean(),se=se))
save(name+'-caps',caps)
# Exact discrete variable elimination over 6^10 paired probability vertices.
def optimum(d):
    pairs=np.array([[0,0],[0,d],[d,0],[1,1],[1,1-d],[1-d,1]])
    factors=[]
    for s in V:
        E=sorted(e for e in ray if s in e)
        X=np.array(list(product(range(6),repeat=len(E))))
        p=np.stack([pairs[X[:,j],e.index(s)] for j,e in enumerate(E)])
        val=np.zeros(len(X))
        for j in range(len(E)):
            val+=p[j]*(1-np.delete(p,j,axis=0)).prod(axis=0)
        factors.append((E,val.reshape([6]*len(E))))
    for e in sorted(ray):
        group=[(v,x) for v,x in factors if e in v]
        factors=[(v,x) for v,x in factors if e not in v]
        keys=sorted(set().union(*(set(v) for v,x in group)))
        val=sum(x.reshape([6 if k in v else 1 for k in keys]) for v,x in group)
        factors.append(([k for k in keys if k!=e],np.max(val,axis=keys.index(e))))
    return sum(x for v,x in factors)/7
results=[]
for t in [0.,.001,d,.12,.21,.31,1/3,.42,.55,1.]:
    val=optimum(t)
    formula=(6+3*t*(1-t)**2)/7
    # Enumerate each possible defective three-bit answer and all independently
    # uncertain subsets. Compare with the global maximization over ten pairs.
    local=[]
    for base in product(range(2),repeat=3):
        if sum(base)==1:continue
        for pert in product(range(2),repeat=3):
            p=np.array([t if u and not w else 1-t if u else w for w,u in zip(base,pert)])
            local.append(sum(p[i]*np.prod(1-np.delete(p,i)) for i in range(3)))
    assert abs(val-ceiling(t))<1e-8 and abs(val-(6+max(local))/7)<1e-8
    results.append(dict(paired_bias=t,maximum=val,three_attempts=formula,
           best_blank=ceiling(t),worst_failed_context=max(local),union_bound=min(1,(6+10*t)/7)))
save(name+'-vertices',results)
curves=[]
for x in np.arange(0,301)/10000:
    err=tv(x,h)
    curves.append(dict(radius=x,tv=err,wave_upper=ceiling(err),photon_lower=reference(x,h),
                    protected_gap=reference(x,h)-ceiling(err)-.01))
save(name+'-data',curves)

# Independent optical sampling from the first four elements of a complex
# five-dimensional ray. Four temporary copies each get power b/2.
samples=[]
checks=[]
tot=np.zeros(4)
for q in range(64):
    m=4096
    idx=rng.integers(7,size=m)
    r=rng.normal(size=(m,4,5))+1j*rng.normal(size=(m,4,5))
    r/=np.linalg.norm(r,axis=2,keepdims=True)
    R=r[:,:,:4]
    D=a*U[idx]+b*R
    main=np.sqrt(a)*(U[idx]@psi)
    tap=np.sqrt(b/2)*(R@psi)
    y=np.sqrt(a)*main+np.sqrt(2*b)*tap
    other=-np.sqrt(2*b)*main+np.sqrt(a)*tap
    loss=2*b-(abs(tap)**2).sum(axis=1)+(abs(other)**2).sum(axis=1)
    err=np.max(abs(y-D@psi))
    cons=np.max(abs((abs(y)**2).sum(axis=1)+loss-1))
    norm=np.linalg.svd(D,compute_uv=False)[:,0].max()
    assert max(err,cons,norm-1)<1e-8
    checks.append(dict(batch=q,propagation=err,conservation=cons,norm=norm))
    p=.95*(abs(y)**2*scored[idx]).sum(axis=1)
    photon=rng.random(m)<p

    # Orthogonal waveforms expose the whole row. Referenced complex
    # amplitudes can be read locally, without the perturbation's seed.
    probe=D.reshape(-1,4)
    labels=np.array(sorted(ray|guard))
    vectors=np.array([unit((ray|guard)[e]) for e in labels])
    dist=np.linalg.norm(probe[:,None,:]-a*vectors[None,:,:],axis=2)
    found=labels[np.argmin(dist,axis=1)].reshape(m,4)
    assert np.array_equal(found,L[idx])
    center=a*np.exp(-1j*phase)*W[idx]
    novel=np.linalg.norm(D-center,axis=2)>b+1e-13
    flags=np.isin(found,['17','25','34'])|(np.isin(found,['78','28','48'])&novel)
    success=(flags.sum(axis=1)==1)&((flags&scored[idx]).sum(axis=1)==1)
    tot+=np.array([success.sum(),photon.sum(),p.sum(),(idx==6).sum()])
    if q in (0,7,63):
        N=(q+1)*m
        for kind,observed,expected in [('sensitive field',tot[0]/N,ceiling(d)),
                ('photon',tot[1]/N,.95*(a*a+20/7*b*b/5))]:
            se=np.sqrt(expected*(1-expected)/N)
            assert abs(observed-expected)<6*se
            samples.append(dict(n=N,case=kind,observed=observed,expect=expected,se=se,
                            mean_optical=tot[2]/N))
save(name+'-samples',samples)
save(name+'-checks',checks)

# Correlate continuous row noise so each setting has exactly one low radial
# quantile among its supported rays. Every single noise law is still uniform.
m=65536
idx=rng.integers(7,size=m)
p=abs(W[idx]@psi)**2
sel=(rng.random(m)[:,None]>=np.cumsum(p,axis=1)).sum(axis=1)
win=np.arange(4)[None,:]==sel[:,None]
u=rng.random((m,4))
ranks=np.where(win,p*u,p+(1-p)*u)
assert ((ranks<p).sum(axis=1)==1).all()
# Finite grid and continuity controls with one repeated name in the blank basis.
v0=unit(ray['78'])
cloud=rng.normal(size=(1024,4))+1j*rng.normal(size=(1024,4))
cloud*=rng.random((len(cloud),1))**(1/8)/np.linalg.norm(cloud,axis=1,keepdims=True)
left=a*np.exp(-1j*phase)*v0+b*cloud
right=a*np.exp(1j*phase)*v0+b*cloud
sep=np.linalg.norm(left[:,None,:]-right[None,:,:],axis=2).min()
assert sep>1e-12
# A raw perturbation monitor lets each receiver subtract the mask.
# A second optical frequency that bypasses the auxiliary arms gives the same leak.
def focus8(reconstructed):
    detector=(np.linalg.norm(reconstructed[:,0]-a*W[idx,0]*np.exp(1j*phase),axis=1)<1e-10)
    trial=active[idx].copy()
    trial[:,0]|=detector&(L[idx,0]=='78')
    return (trial.sum(axis=1)==1).mean()
seen=U[idx]*a
measured=seen.copy()
local=rng.normal(size=measured.shape)+1j*rng.normal(size=measured.shape)
local*=b/np.linalg.norm(local,axis=2,keepdims=True)
measured+=local
controls=[dict(case='correct law',success=ceiling(d),diagnostic=d),
   dict(case='distinct name separation',success=ceiling(d),diagnostic=min_gap),
   dict(case='correlated radial uniforms',success=np.mean((ranks<p).sum(axis=1)==1),diagnostic=ranks.mean()),
   dict(case='finite grid disjoint supports',success=1.,diagnostic=sep),
   dict(case='reveal the added row',success=focus8(measured-local),diagnostic=distance(b,h)),
   dict(case='zero radius nonzero mismatch',success=focus8(seen),diagnostic=distance(0,h)),
   dict(case='one unmasked spectral mode',success=focus8(np.stack((measured,seen))[-1]),diagnostic=distance(b,h))]
save(name+'-controls',controls)
scales=[]
for f in [1e-9,1.,1e12,1e20]:
    pad=np.eye(4,9,dtype=complex)
    # Embedded in a larger mode space and recovered by a receiver with a reference.
    for label,points in [('left',left),('right',right)]:
        rec=points@(f*pad)/f
        narrow=np.linalg.norm(rec[:,:4,None]-left.T[None,:,:],axis=1).min(axis=1)<sep/3
        scales.append(dict(scale=f,cloud=label,classed_left=narrow.mean(),separation=sep))
        assert narrow.mean()==int(label=='left')
save(name+'-scales',scales)
n=8192
bound=ceiling(d)+.005
floor=reference(b,h)-.005
cut=int(binom.isf(.001,n,bound))+1
assert binom.sf(cut-1,n,bound)<=.001<binom.sf(cut-2,n,bound)
trials=[]
for label,p in [('wave upper',bound),('photon lower',floor),('sensitive wave',ceiling(d)),
                 ('photon nominal',.95*(a*a+20/7*b*b/5))]:
    trials.append(dict(case=label,p=p,cut=cut,n=n,reject=binom.sf(cut-1,n,p),
        miss=binom.cdf(cut-1,n,p),sim=np.mean(rng.binomial(n,p,100000)>=cut)))
save(name+'-trials',trials)
fig,(ax,bx)=figure(name,'Independent optical variations can mask a small difference between settings',(12.,4.1))
from matplotlib.patches import Circle
for u0,col in [(-.32,blue),(.32,orange)]:
    ax.add_patch(Circle((u0,0),1,ec=col,facecolor=col,alpha=.26))
    ax.plot(u0,0,'o',color=col,ms=5)
ax.text(-.91,.0,'Only A',ha='center',fontsize=9)
ax.text(.91,.0,'Only B',ha='center',fontsize=9)
ax.text(0,-.42,'Either',ha='center')
ax.set(xlim=(-1.46,1.46),ylim=(-1.14,1.14),aspect='equal',title='Two possible settings, enlarged cross section')
ax.axis('off')
for key,color,label in [('wave_upper',blue,'Local field upper bound'),('photon_lower',orange,'Photon lower bound')]:
    bx.plot([r['radius'] for r in curves],[r[key] for r in curves],c=color,label=label)
bx.axvline(b,c=gray,ls=':',lw=1.1)
bx.set(xlim=(0,.03),ylim=(.82,1.01),xlabel='Radius of the optical variation in amplitude units',
       ylabel='Success probability',title='Without the separate fault allowance')
bx.legend(loc='upper right',fontsize=8)
finish(fig,name)
