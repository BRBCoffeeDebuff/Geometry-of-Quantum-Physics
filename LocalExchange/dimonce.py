"""An independent common transmission bit with three drifting detector thresholds."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from scipy.integrate import quad
rng=np.random.default_rng(78004)
name='dimonce'
spread=.001
step=1.05
def ceiling(g):
    if g<=1+spread:return 1.
    return min(1.,6/7+(1+g)*spread/(g-1-spread))
def photon(g):
    return .95*(1+1/g)/2
N=8192
null=ceiling(step)+.005
alt=photon(step)-.005
cut=int(binom.isf(.001,N,null))+1
assert binom.sf(cut-1,N,null)<=.001<binom.sf(cut-2,N,null)
curve=[]
for g in np.arange(1000,1151)/1000:
    curve.append(dict(inverse=g,loss_if_dimmed=1-1/g,ceiling=ceiling(g),photon=photon(g),
                      protected_difference=photon(g)-ceiling(g)-.010))
save(name+'-data',curve)
def cdf(x,b):
    if x<=0:return 0.
    if x>=1:return 1.
    if x<=b:return x*x/b
    return 1-(1-x)**2/(1-b)
def integral(x,b):
    # Uniform triangle: condition on the share u at the middle eigenvalue
    # and integrate allowed lengths of the share at the largest eigenvalue.
    marks=[0.,1.]
    if b>0:marks.append(x/b)
    if b<1:marks.append((1-x)/(1-b))
    return quad(lambda u:2*max(0.,min(1-u,x-b*u)),0,1,
               points=sorted(v for v in marks if 0<v<1),epsabs=1e-12)[0]
checks=[]
for b in [0.,.001,.17,.5,.61,.998,1.]:
    grid=np.r_[np.linspace(-.1,1.1,121),b]
    err=max(abs(cdf(x,b)-integral(x,b)) for x in grid)
    assert err<1e-8
    checks.append(dict(middle=b,cases=len(grid),max_error=err))
save(name+'-checks',checks)
mesh=[]
for n in [20,50,100,250,500]:
    i,j=np.triu_indices(n)
    k=j<n-1
    v=np.concatenate([np.array([i+1/3,j-i+1/3]),np.array([i[k]+2/3,j[k]-i[k]+2/3])],axis=1)/n
    f=(.4*v[0]+v[1])
    exact=cdf(.50,.4)-cdf(.43,.4)
    mesh.append(dict(mesh=n,cells=len(f),hit=((f>=.43)&(f<.50)).mean(),expected=exact))
save(name+'-mesh',mesh)
cases=[('level',1,1,1),('equal on minimum',1,1,1.000001),('below split',.999,1.0001,1.04799),
       ('at split',1,1.014,1.049),('above split',1.0008,1.003,1.04991),
       ('close low levels',.92,.920002,1.178),('broad mixed',.2,.71,2.1),
       ('rank one',0.,0.,(23/12)*1.25),('near maximum',0,0,2.39),
       ('close high levels',0,1.398,1.4),('bright',2,18,65)]
sums=np.zeros((len(cases),6),int)
samp=[]
for h in range(64):
    n=4096
    Q=np.linalg.qr(rng.normal(size=(n,3,3))+1j*rng.normal(size=(n,3,3)))[0]
    weights=abs(Q)**2
    idx=rng.integers(0,3,n)
    T=np.full((n,3),1+spread)
    T[np.arange(n),idx]=1.
    scaled=np.stack((T,T*step),axis=1)
    choose=rng.integers(0,2,n)
    for j,(label,c,b,a) in enumerate(cases):
        # Preserve equality on a deterministic isotropic field, avoiding QR roundoff.
        x=c+weights[:,:,1]*(b-c)+weights[:,:,2]*(a-c)
        actual=x[:,None,:]>=scaled
        equal=x[:,None,:]>=np.median(scaled,axis=2,keepdims=True)
        one=actual.sum(axis=2)==1
        if a-c<step-1-spread-1e-12:
            assert not one.all(axis=1).any()
        mismatch=(actual!=equal).any(axis=2)
        sums[j]+=np.array([sum(one[:,0]),sum(one[:,1]),sum(one[np.arange(n),choose]),
                      (equal.sum(axis=2)==1).sum(),mismatch.sum(),sum(one.all(axis=1))])
        if h in (0,7,63):
            m=n*(h+1)
            p,q,r,e,d,w=sums[j]/m
            samp.append(dict(n=m,case=label,range=a-c,open=p,dim=q,randomized=r,
                equal=e/2,flip_rate=d/2,both=w,conditional_bound=.5 if a-c<step-1-spread-1e-12 else ceiling(step)))
save(name+'-samples',samp)
# Broken controls. Easiest channel can follow a tiny imbalance, with a scalar matrix.
n=65536
dim=rng.integers(0,2,n)
factor=np.where(dim==0,1.,step)
def scalar(x,t):
    return ((x[:,None]>=t).sum(axis=1)==1).mean()
fixed=np.tile([1,1.001,1.001],(n,1))
save(name+'-controls',[
   dict(case='no attenuation',p=scalar(np.ones(n),fixed)),
   dict(case='fair attenuation',p=scalar(1/factor,fixed)),
   dict(case='source knows the transmission',p=scalar(factor/factor,fixed)),
   dict(case='thresholds know the transmission',p=scalar(1/factor,fixed/factor[:,None])),
   dict(case='only slightly dimmed',p=scalar(1.0008/np.where(dim==0,1.,1.0005),fixed))])
trials=[]
for case,p in [('wave ceiling',null),('protected photon',alt),('nominal photon',photon(step)),('isotropic',.5)]:
    x=rng.binomial(N,p,100000)
    trials.append(dict(case=case,p=p,cut=cut,n=N,upper=binom.sf(cut-1,N,p),miss=binom.cdf(cut-1,N,p),
              sim_reject=np.mean(x>=cut)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'One random reduction in brightness limits an unequal-threshold trick',(12.1,4.1))
rr=samp[-len(cases):]
ix=[0,9,5,6,8]
for key,shift,col,title in [('open',-.25,blue,'Full transmission'),('dim',0,orange,'Dimmed'),('randomized',.25,green,'Random choice')]:
    a.bar(np.arange(len(ix))+shift,[100*rr[k][key] for k in ix],width=.24,color=col,label=title)
a.set(xticks=np.arange(5),xticklabels=['Equal','Top pair','Low pair','Mixed','One shape'],ylim=(0,123),
      ylabel='Sole reports per 100 launches',title='Counter order varies from trial to trial')
a.legend(ncol=3,fontsize=8,loc='upper center')
for key,col,title in [('ceiling',blue,'Wave upper bound'),('photon',orange,'Reference photon')]:
    b.plot([100*t['loss_if_dimmed'] for t in curve],[100*t[key] for t in curve],c=col,label=title)
b.axvline(100*(1-1/step),c=gray,ls=':',lw=1.)
b.set(xlim=(0,13),ylim=(85,101),xlabel='Percentage of light removed when dimmed',
      ylabel='Sole reports per 100 launches',title='Before the separate fault allowance')
b.legend(fontsize=8,loc='upper right')
finish(fig,name)
