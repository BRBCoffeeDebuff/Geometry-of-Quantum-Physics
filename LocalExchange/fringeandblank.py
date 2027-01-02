"""One binary detector, two input waves, four switch settings and opposite phases."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import poisson,binom
from scipy.spatial import ConvexHull

name='fringeandblank'
rng=np.random.default_rng(77011)
fields=['blank','left','right','both','plus','minus']
weights=np.array([1.5,-1.5,-1.5,1.5,1.,-1.])
def stats(r):
    C=r[...,1]+r[...,2]-r[...,0]-r[...,3]
    D=r[...,4]-r[...,5]
    return C,D,.5+(r@weights)/8
def beam(a,b,amp=1):
    norm=lambda z: np.sum(abs(z)**2,axis=-1)
    x,y=norm(a),norm(b)
    return np.stack([0*x,x,y,x+y,amp*norm((a+b)/np.sqrt(2)),amp*norm((a-b)/np.sqrt(2))],axis=-1)
def detect(t,d=0):
    return d-(1-d)*np.expm1(-t)
def curve(c):
    return 2*np.sqrt(np.maximum(0,c))-c

# No use of a proposed bound in generating clicks.
rows=[]
def case(label,r):
    c,v,w=stats(r)
    rows.append(dict(case=label,**dict(zip(fields,r)),C=c,D=v,limit=curve(c),success=w))
def src(a,b,amp=1):
    return beam(np.atleast_1d(a),np.atleast_1d(b),amp)
eta=.80
d=.01
coh=src(np.sqrt(.4),np.sqrt(.4))
case('equal coherent, mean detected total .8',detect(coh,d))
case('alternating single bright arm',.5*(detect(src(5,0))+detect(src(0,5))))
case('orthogonal modes',detect(src([1,0],[0,1])))
case('tangent coherent',detect(src(*[np.sqrt(-np.log(.6))]*2)))
case('opposite relative sign',detect(src(.7,-.7)))
# Single photon amplitude law. Inefficiency is represented by a vacuum component.
single=src(np.sqrt(.5),np.sqrt(.5))
case('one excitation',d+(1-d)*eta*single)
case('one excitation, dephased',d+(1-d)*eta*.5*(src(1,0)+src(0,1)))
# One in each arm, ideal balanced combiner produces pairs in either output.
pair=1-(1-eta)**2
case('one per arm',d+(1-d)*np.array([0,eta,eta,pair,pair/2,pair/2]))
case('classical linear until saturated',np.minimum(1.,coh))
case('combiner receives twice the gain',detect(src(np.sqrt(.4),np.sqrt(.4),2)))
assert rows[3]['success']-.55 < 1e-12 and rows[5]['success']>.59
assert all(rows[j]['success']>.55 for j in [8,9])
save(name+'-data',rows)

# Explicit propagation of coherent-state photon numbers in measured output modes.
checks=[]
for aa,bb in [(0,0),(.6,.6),(.4,-1.),(1+2j,1-2j),(.1j,2.7)]:
    mu=src(aa,bb)
    for cutoff in [4,8,16,32,64]:
        j=np.arange(cutoff+1)
        p=poisson.pmf(j,mu[:,None])
        val=p@(1-(1-d)*(1-eta)**j)
        err=max(abs(val-detect(eta*mu,d)))
        checks.append(dict(a=str(aa),b=str(bb),cutoff=cutoff,max_error=err,tail=max(1-p.sum(axis=1))))
    assert err<1e-8
save(name+'-checks',checks)
sample=[]
for m in [1,3]:
    shape=(64000,m)
    def draw():
        z=rng.normal(size=shape)+1j*rng.normal(size=shape)
        return z/np.linalg.norm(z,axis=1)[:,None]*10**rng.uniform(-3,1,(shape[0],1))
    r=detect(beam(draw(),draw()),rng.uniform(0,.1,(shape[0],1)))
    for k in [1,4,16]:
        v=r.reshape(-1,k,6).mean(axis=1)
        c,h,w=stats(v)
        gap=curve(c)-abs(h)
        assert c.min()>-2e-15 and gap.min()>-1e-8
        for n in [250,len(v)]:
            sample.append(dict(modes=m,components=k,n=n,min_slack=gap[:n].min(),best_win=w[:n].max()))
save(name+'-samples',sample)

# Independent grid over amplitude, second amplitude and phase. Compute a hull, then its support.
# Include (1,+/-1) from the limiting perfectly bright aligned pulse.
grid=[]
for steps in [12,24,48,96,192]:
    u=np.linspace(0,3,steps+1)
    aa,bb,ph=np.meshgrid(u,u,np.arange(9)*np.pi/8,indexing='ij')
    C,V,_=stats(detect(beam(aa.reshape(-1,1), (bb*np.exp(1j*ph)).reshape(-1,1))))
    pts=np.vstack((np.column_stack((C,V)),[[1,1],[1,-1]]))
    hull=ConvexHull(pts)
    xx=np.linspace(0,1,1001)**2
    yy=np.full_like(xx,np.inf)
    for x,y,j in hull.equations:
        if y>1e-11:
            yy=np.minimum(yy,-(x*xx+j)/y)
    gap=curve(xx)-yy
    grid.append(dict(steps=steps,raw=len(C),hull_vertices=len(hull.vertices),
                     max_shortfall=gap.max(),max_excess=max(0,-gap.min()),best_linear=max(V-1.5*C)))
    assert gap.min()>-1e-9
assert gap.max()<.001
save(name+'-grid',grid)
N=18000
p0=.55+.004
p1=.99*(.5+.99*.80/8)-.004
cut=int(binom.isf(.001,N,p0))+1
assert binom.sf(cut-1,N,p0)<=.001<binom.sf(cut-2,N,p0)
assert binom.sf(cut-1,N,p1)>.95
trials=[]
for label,p in [('classical boundary',.55),('null with error',p0),('controlled alternative',p1)]:
    rand=rng.binomial(N,p,100000)
    trials.append(dict(case=label,N=N,p=p,cut=cut,upper=binom.sf(cut-1,N,p),
                    miss=binom.cdf(cut-1,N,p),fraction_reject=np.mean(rand>=cut)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Can a bright fringe coexist with no simultaneous detections?',(11.3,4.2))
x=np.linspace(0,1,1001)**2
a.fill_between(x,0,curve(x),color=blue,alpha=.10)
a.plot(x,curve(x),color=blue,label='Classical Poisson limit')
a.plot(x[:640],.4+1.5*x[:640],ls='--',color=gray,label='One fixed test')
for j,col,label,s in [(5,orange,'One photon','o'),(0,green,'Coherent pulse','s'),(6,blue,'Dephased photon','D')]:
    a.scatter(rows[j]['C'],rows[j]['D'],color=col,marker=s,s=41,zorder=5,label=label)
a.set(xlim=(-.025,1),ylim=(-.05,1.06),xlabel='Overlap from four switches, C',ylabel='Change in click probability, D',title='Two extra settings measure interference')
a.legend(fontsize=8,loc='lower right',frameon=True)
z=np.arange(9680,10900)
for p,col,label in [(p0,blue,'Null ceiling'),(p1,orange,'Photon floor')]:
    b.plot(z,binom.pmf(z,N,p),color=col,label=label)
b.axvline(cut,color=green,ls='--',label='Reject from '+str(cut))
b.set(xlabel='Successes in 18,000 scheduled gates',ylabel='Probability',title='Assumed efficiency 80%, no lab data',ylim=(0,.0078))
b.legend(loc='upper center',fontsize=8,ncol=2)
finish(fig,name)
