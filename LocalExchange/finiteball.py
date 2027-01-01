"""A finite private control per receiver and a geometric error budget."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import betainc
from scipy.stats import binom
from math import gamma,pi
from itertools import product
from collections import Counter
name='finiteball'
rng=np.random.default_rng(78012)
# Two digits name the settings from the CEG list. Guard rows in the seven bases.
ray={'15':[0,0,1,0],'13':[1,1,0,0],'17':[1,-1,0,0],
     '25':[0,1,0,0],'28':[1,0,1,0],'24':[1,0,-1,0],
     '34':[1,-1,1,-1],'37':[0,0,1,1],'48':[0,1,0,-1],'78':[1,1,-1,1]}
guard={'12':[0,0,0,1],'36':[1,-1,-1,1],'46':[1,1,1,1],
       '59':[1,0,0,1],'56':[1,0,0,-1],'79':[1,1,1,-1],'89':[-1,1,1,1]}
V='1234578'
psi=np.array([0,1,-1,0])/np.sqrt(2)
def unit(v):return np.array(v)/np.linalg.norm(v)

L=np.array([s.split() for s in ['13 15 17 12','24 28 25 12','13 34 36 37','24 34 48 46',
       '56 15 25 59','78 79 17 37','78 28 48 89']])
scored=np.isin(L,list(ray))
W=np.array([[unit((ray|guard)[e]) for e in line] for line in L])
h=.00025
a,b=.985,.0075
eps=.00025
n=4096
V8=pi**4/24
V7=pi**3.5/gamma(4.5)
d=betainc(.5,4.5,(a*h*np.sqrt(1-h*h/4)/b)**2)
def budget(n,e):
    c=.5/n
    s=c+e
    low=max(0.,1-np.sqrt(8)*c)**8
    high=(1+np.sqrt(8)*c)**8
    outer=16*s*V7/V8*(1+np.sqrt(8)*s)**7
    delta=min(1.,(outer+high-1)/low)
    bias=min(1.,d+2*delta)
    wave=(6+max(bias,2*bias*(1-bias),3*bias*(1-bias)**2))/7
    photon=.95*max(0.,a*np.sqrt(1-2*h*h)-b*np.sqrt(24)*e)**2
    pmin=V8*low/256
    return dict(levels=2*n,coordinate_error=e,capacity_low=low,capacity_high=high,
       shell=outer,delta=delta,bias=bias,wave=wave,photon=photon,gap=photon-wave-.01,
       proposal_lower=pmin,exhaustion_upper=min(1.,4*(1-pmin)**1024))
data=[budget(2**k,e) for k in range(1,17) for e in [0.,eps,.001]]
save(name+'-data',data)
target=budget(n,eps)
# Count with integer dynamic programming, one odd-square coordinate at a time.
# Compare exact halfspace errors with continuous one-dimensional marginals.
def counts(n):
    agg=Counter({0:1})
    for j in range(7):
        new=Counter()
        for i in range(1,2*n,2):
            for s,m in agg.items():
                k=s+i*i
                if k<=4*n*n:new[k]+=2*m
        agg=new
    return {i:sum(v for k,v in agg.items() if k+i*i<=4*n*n) for i in range(1-2*n,2*n,2)}
def cdf(z):
    return .5+.5*np.sign(z)*betainc(.5,4.5,min(1.,z*z))
def cdf_error(n,c):
    N=sum(c.values())
    m=0
    error=0
    for k in sorted(c):
        p=cdf(k/(2*n))
        error=max(error,abs(p-m/N),abs(p-(m+c[k])/N))
        m+=c[k]
    return error
mesh=[]
for j in [2,3,4,6,8,12,16,24,32,48,64]:
    c=counts(j)
    count=sum(c.values())
    if j<=3:
        grid=range(1-j*2,j*2,2)
        direct=sum(sum(i*i for i in q)<=4*j*j for q in product(grid,repeat=8))
        assert count==direct
    approx=count/j**8
    pct=budget(j,0.)
    err=cdf_error(j,c)
    assert pct['capacity_low']<=approx/V8<=pct['capacity_high'] and err<=pct['delta']+1e-8
    mesh.append(dict(levels=2*j,points=count,volume=approx,exact_volume=V8,halfspace_error=err,
                   uniform_bound=pct['delta']))
save(name+'-mesh',mesh)

# Actual 13-bit proposal vectors. Batch sampling until the needed number of successes.
def proposals(need):
    accum=[]
    m=0
    tries=0
    while m<need:
        u=rng.integers(-n,n,size=(131072,8),dtype=np.int32)*2+1
        accepted=u[(u*u).sum(axis=1)<=4*n*n]
        accum.append(accepted)
        tries+=len(u)
        m+=len(accepted)
    return np.concatenate(accum)[:need]/(2*n),m/tries
def complex_rows(z):return z[...,:4]+1j*z[...,4:]
def perturb(x):
    # Dependent errors among coordinates are allowed within a port.
    moved=x+eps*np.sign(x)
    return np.where((np.linalg.norm(moved,axis=-1)<=1)[...,None],moved,x)
def unit_balls(size):
    z=rng.normal(size=(size,8))
    return z*(rng.random((size,1))**(1/8))/np.linalg.norm(z,axis=1,keepdims=True)
z,acceptance=proposals(262144)
changed=perturb(z)
assert np.max(abs(changed-z))<=eps+1e-12 and np.max(np.linalg.norm(changed,axis=1))<=1+1e-12
# Check the geometric margin on convex examples, with the continuous result
# estimated independently or integrated exactly.
samples=[]
for N in [4096,32768,262144]:
    ball=unit_balls(N)
    for key,f in [('axis',lambda x:x[:,0]<=.055),('sphere',lambda x:np.sum(x*x,axis=1)<.95**2),
       ('tilted ellipsoid',lambda x:(x[:,1]+.1*x[:,3])**2+np.sum(x[:,2:]**2,axis=1)<.79),
       ('near edge',lambda x:x[:,0]>=.85)]:
        p={'axis':cdf(.055),'sphere':.95**8,'near edge':1-cdf(.85)}.get(key,np.mean(f(ball)))
        for what,w in [('exact grid',z),('perturbed grid',changed)]:
            obs=f(w[:N]).mean()
            # Conservative standard deviation ceiling for two independent averages.
            noise=np.sqrt(.5/N)
            assert abs(p-obs)<target['delta']+6*noise
            samples.append(dict(n=N,shape=key,control=what,estimate=obs,reference=p,se_upper=noise,
                    allowance=target['delta']))
save(name+'-samples',samples)
N=len(changed)//4
setting=rng.integers(7,size=N)
R=complex_rows(changed.reshape(N,4,8))
U=np.exp(1j*2*np.arcsin(h/2))*W[setting]
y=(a*U+b*R)@psi
photon=.95*np.sum(abs(y)**2*scored[setting],axis=1)
flag=rng.random(N)<photon
assert abs(flag.mean()-photon.mean())<6*.5/np.sqrt(N)
assert photon.mean()>=target['photon']-6*.5/np.sqrt(N)
# Check a field with multiple modes and unequal quadratic receivers directly.
V0=np.array([[1.,.1j,0],[1j,.5,-.2],[.3,.7j,.6],[0,1.,.4j]])
field=(a*U+b*R)@V0
values=((abs(field)**2)*np.array([.3,.6,1.])).sum(axis=2)
optics=[]
for label,threshold in [('first',[.4,.5,.37,.2]),('diagnostic near edge',[.6,.72,.4754,.78])]:
    flags=values>=np.array(threshold)
    valid=(flags.sum(axis=1)==1)&((flags&scored[setting]).sum(axis=1)==1)
    assert valid.mean()<target['wave']+6*.5/np.sqrt(N)
    optics.append(dict(n=N,case=label,proposal_acceptance=acceptance,photon_mean=photon.mean(),
                photon_seen=flag.mean(),field_seen=valid.mean(),max_row_norm=np.linalg.norm(R,axis=-1).max()))
save(name+'-optics',optics)

# A tiny arbitrary per-point shift can hide an isolated, nonconvex lookup table
# with just one marked point on any coordinate line. Small lattice for audit.
m=2
t=np.array([x for x in product(range(-3,4,2),repeat=8) if sum(i*i for i in x)<=16])/(2*m)
E=np.array([0.,0.,0.,0.,0.,0.,0.,1.])
# Slight contractions to keep all points inside the ball, and tiny distinct codes.
q=(1-eps/2)*t+eps/16*np.linspace(-1,1,len(t))[:,None]
assert np.max(abs(t-q))<=eps and np.max(np.linalg.norm(q,axis=1))<=1
assert all(len(np.unique(q[:,i]))==len(q) for i in range(8))
right=q+.013*E
left=q-.013*E
marked={tuple(z) for z in right}
assert all(tuple(z) not in marked for z in left)
# A single extra hit off the finite probe list defeats certification of convexity.
probes=list(range(-10,11))
trigger=lambda t: abs(t-.125)<.001
save(name+'-controls',[
    dict(case='distinct right points',tested=len(q),hits=sum(tuple(x) in marked for x in right)),
    dict(case='left points',tested=len(q),hits=sum(tuple(x) in marked for x in left)),
    dict(case='calibration silent',tested=len(probes),hits=sum(trigger(t) for t in probes)),
    dict(case='between probes',tested=1,hits=trigger(.125)),
    dict(case='other hidden state at same probes',tested=len(probes),hits=len(probes))])
risk=[]
nexp=8192
cut=int(binom.isf(.001,nexp,target['wave']+.005))+1
assert binom.sf(cut-1,nexp,target['wave']+.005)<=.001<binom.sf(cut-2,nexp,target['wave']+.005)
for label,p in [('wave upper',target['wave']+.005),('photon lower',target['photon']-.005),
                ('main contribution only',.95*a*a)]:
    risk.append(dict(case=label,n=nexp,p=p,cut=cut,reject=binom.sf(cut-1,nexp,p),
                        miss=binom.cdf(cut-1,nexp,p),sim=np.mean(rng.binomial(nexp,p,100000)>=cut)))
save(name+'-trials',risk)
fig,(ax,bx)=figure(name,'A finite controller needs a restriction on the receiver',(12.,4.3))
from matplotlib.patches import Circle, Rectangle
c=np.arange(-.95,1.,.1)
for u0,v0 in product(c,repeat=2):
    if u0*u0+v0*v0>1:continue
    m0=(u0+.2)**2+(v0-.15)**2
    ax.add_patch(Rectangle((u0-.05,v0-.05),.099,.099,fc=orange if abs(np.sqrt(m0)-.53)<.08
           else blue if m0<.53**2 else '#d7e2ec',alpha=.7,ec='white',lw=.45))
ax.add_patch(Circle((-.2,.15),.53,fill=False,color=gray,lw=1.7))
ax.add_patch(Circle((0,0),1,fill=False,color=gray,lw=1.))
ax.set(xlim=(-1.1,1.1),ylim=(-1.1,1.1),aspect='equal',title='Only cells at the boundary are ambiguous')
ax.axis('off')
for err,col in [(0.,blue),(eps,green),(.001,orange)]:
    items=[x for x in data if x['coordinate_error']==err]
    bx.plot(np.arange(2,18),[x['gap']*100 for x in items],label=f'Coordinate error {err:g}',c=col)
bx.axhline(0,c=gray,ls='--')
bx.axvline(13,c=gray,ls=':')
bx.set(xlim=(6,17),ylim=(-5,4),xticks=[6,8,10,12,13,15,17],title='After the separate fault allowances',
    xlabel='Random bits per proposed coordinate',ylabel='Guaranteed gap in percentage points')
bx.legend(fontsize=8,loc='lower right')
finish(fig,name)
