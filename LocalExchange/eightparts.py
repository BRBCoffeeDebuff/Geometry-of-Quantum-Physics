"""Eight-period field check and independent two-time samples, all in action units and microseconds."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad
from scipy.linalg import hadamard
from scipy.stats import binom
name='eightparts'
rng=np.random.default_rng(77021)
def optics(f):
    # Rows are successive one-microsecond segments. Keep every sample and every channel.
    x=f.copy()
    step=1
    while step<len(f):
        for i in range(0,len(f),2*step):
            a=x[i:i+step].copy()
            b=x[i+step:i+2*step].copy()
            x[i:i+step]=(a+b)/np.sqrt(2.)
            x[i+step:i+step*2]=(a-b)/np.sqrt(2.)
        step*=2
    assert np.max(abs(hadamard(len(f))@f/np.sqrt(len(f))-x))<1e-9
    ports=np.sum(abs(x)**2,axis=1)
    assert abs(sum(ports)-np.sum(abs(f)**2))<1e-9
    return ports[0],sum(ports[1:])
def bound(b,d,k=1):
    return (np.sqrt(k*b/8)+np.sqrt((8-k)*d/8))**2
def greatest(f,ticks):
    cs=np.r_[0.,np.cumsum(abs(f.ravel())**2)]
    return max(cs[ticks:]-cs[:-ticks])
def shape(mask,B,D):
    # Build a field from the symmetric part of a localized mask and its residual.
    v=np.broadcast_to(mask.mean(axis=0),mask.shape)
    h=mask-v
    return np.sqrt(B)*v/np.linalg.norm(v)+np.sqrt(D)*h/np.linalg.norm(h)
mesh=[]
for m in [16,64,256,1024]:
    gaps=[]
    for _ in range(100):
        a=rng.standard_normal((8,m))+1j*rng.standard_normal((8,m))
        a=a/np.linalg.norm(a)*rng.uniform(.2,3.)+rng.normal(size=m)/np.sqrt(m)
        b,d=optics(a)
        gaps.append(bound(b,d)-greatest(a,m))
    assert min(gaps)>-1e-9
    mask=np.zeros(8*m)
    mask[3*m//2:5*m//2]=1
    a=shape(mask.reshape(8,m),2.30,.11)
    b,d=optics(a)
    peak=greatest(a,m)
    assert abs(peak-bound(2.30,.11))<1e-9 and peak<.75
    # Deliberately extend the time span by just one mesh tick.
    mask=np.zeros((8,m))
    mask[3:5,m//2]=1
    a=shape(mask,2.,.05)
    bb,dd=optics(a)
    short,long=greatest(a,m),greatest(a,m+1)
    assert bb<2.15 and dd<.06 and short<.75<long and abs(long-bound(2.,.05,2))<1e-9
    mesh.append(dict(samples_per_slot=m,fields=len(gaps),least_random_slack=min(gaps),
                     crossing_energy=peak,bright=b,residual=d,broken_span=1+1/m,
                     broken_bright=bb,broken_residual=dd,one_slot=short,extended=long))
save(name+'-mesh',mesh)
# Enumerate all 80 by 80 conditional intensity profiles. Pay each mark in its own tenth.
sums=np.zeros(80)
fake=[]
for i in range(80):
    for j in range(80):
        z=np.bincount([i,j],minlength=80)
        sums+=z
        v=np.sqrt(z.reshape(8,10))
        y=hadamard(8)@v/np.sqrt(8)
        ports=(y*y).sum(axis=1)
        fake.append([ports[0],ports[1:].sum()])
assert abs(sums/6400-.025).max()<1e-9
fake=np.asarray(fake)
assert fake[:,1].min()>.11 and abs(fake.sum(axis=1)-2).max()<1e-9
save(name+'-bursts',[dict(profiles=len(fake),bins=len(sums),min_mean_per_bin=min(sums)/len(fake),
         max_mean_per_bin=max(sums)/len(fake),bright_max=fake[:,0].max(),residual_min=fake[:,1].min(),
         pass_count=np.sum((fake[:,0]<=2.15)&(fake[:,1]<=.06)))])
def protected(error,dead,w):
    side=8-2*(w+error)
    cap=1-2*(w+error)
    return ((side-dead)**2-(side-cap)**2)/64 if cap>dead else 0.
def sections(error,dead,w):
    def height(t):
        hi=min(t+1-2*w-2*error,8-w-error)
        return max(0.,hi-t-dead)*2/64
    return quad(height,w+error,8-w-error,points=[7+w+error,8-w-error-dead],
                epsabs=1e-13)[0]
curve=[]
for w in np.arange(0,46)/100:
    a=protected(0,0,w)
    z=protected(.01,.04,w)
    assert abs(sections(.01,.04,w)-z)<1e-9 and abs(sections(0,0,w)-a)<1e-9
    curve.append(dict(width=w,ideal_timing=a,protected_timing=z,
        lower_success=.5*(1+z*.79**2)-.015,ceiling=.515))
save(name+'-data',curve)
# Generate complete launches from independent photon times and Bernoulli loss.
n=524288
t=rng.uniform(0,8,(n,2))
x,y=np.sort(t,axis=1).T
ideal=(x>=.12)&(y<=7.88)&(y-x<=.76)
safe=(x>=.13)&(y<=7.87)&(y-x<=.74)&(y-x>.04)
see=(rng.random((n,2))<.79).all(axis=1)
u,v=np.sort(t+rng.uniform(-.01,.01,t.shape),axis=1).T
actual=(u>=.12)&(v<=7.88)&(v-u<=.76)&see&(y-x>.04)
assert actual[safe&see].all()
coin=rng.integers(0,2,n).astype(bool)
# Ideal sorter. Both photons in one equal-phase mode leave via the sum output.
phi=np.ones((8,1))/np.sqrt(8.)
b,d=optics(phi)
assert abs(b-1)<1e-9 and d<1e-9
checked=rng.multinomial(2,[b/(b+d),d/(b+d)],size=n)
clear=(checked[:,0]<=2.15)&(checked[:,1]<=.06)
won=np.where(coin,actual,clear)
samples=[]
for m in [4096,32768,n]:
    def avg(f):return f[:m].mean()
    samples.append(dict(launches=m,ideal=avg(ideal),ideal_target=protected(0,0,.12),
        protected=avg(safe),protected_target=protected(.01,.04,.12),registered=avg(actual),
        time_branch=avg(coin),check_pass=avg(clear),success=avg(won)))
save(name+'-samples',samples)
p0=.515
p1=.5*(1+.79**2*protected(.01,.04,.12))-.015
N=20000
cut=int(binom.isf(.001,N,p0))+1
assert binom.sf(cut-1,N,p0)<=.001<binom.sf(cut-2,N,p0)
trials=[]
for label,p in [('null ceiling',p0),('protected comparison',p1),('perfect instrument',.5*(1+protected(0,0,.12)))]:
    draws=rng.binomial(N,p,100000)
    trials.append(dict(case=label,p=p,cut=cut,n=N,upper=binom.sf(cut-1,N,p),
            miss=binom.cdf(cut-1,N,p),sim_reject=(draws>=cut).mean()))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Could a hidden burst pay for two close flashes?',(11.8,4.25))
z=np.linspace(0,.26,260)
for E,c in [(2,blue),(2.30,orange)]:
    a.plot(z,bound(E,z),color=c,label=f'Sum output {E:.2f} units')
a.axhline(.75,lw=1.5,color=gray,ls='--',label='Required supply')
inside=z[z<=.11]
a.fill_between(inside,0,bound(2.30,inside),color=green,alpha=.10)
a.scatter([.11],[bound(2.30,.11)],color=orange,zorder=3)
a.text(.029,.30,'Allowed by\nthe check',color=green,fontsize=9)
a.set(xlim=(0,.26),ylim=(.19,1.11),xlabel='Action outside the sum output',ylabel='Upper bound in one microsecond',
    title='Any interval up to 1 μs, including a boundary')
a.legend(fontsize=8,loc='lower right')
b.plot([1000*t['width'] for t in curve],[100*t['lower_success'] for t in curve],color=blue,
       label='Protected quantum prediction')
b.axhline(51.5,color=orange,ls='--',label='Continuous payment ceiling')
b.scatter([120],[100*p1],color=blue)
b.annotate(f'{100*p1:.2f}% at 120 ns',(120,100*p1),xytext=(153,55.1),fontsize=9,
           arrowprops=dict(arrowstyle='-',color=gray))
b.set(xlim=(0,450),ylim=(48,56.6),xlabel='Payment allowance on either side (ns)',ylabel='Successes per 100 random choices',
    title='Count every launch, including missing reports')
b.legend(loc='lower left',fontsize=8)
finish(fig,name)
