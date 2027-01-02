"""Delay spread, relative loss, reference leakage and randomized branch decision."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import hadamard
from scipy.stats import binom
from scipy.integrate import quad
rng=np.random.default_rng(77022)
name='slotguard'
c,t=.82,.85
z=.01
phase=.05
W=hadamard(8)/np.sqrt(8.)
def apply(f,shifts,angles):
    m=f.shape[1]
    g=np.zeros((8,m+max(shifts)),complex)
    for i,s in enumerate(shifts):
        g[i,s:s+m]=f[i]*np.exp(1j*angles[i])*np.sqrt(c)
    out=W@g
    energies=(abs(out)**2).sum(axis=1)
    assert abs(energies.sum()-c*np.linalg.norm(f)**2)<1e-9
    return energies[0],sum(energies[1:])
def peak(f,width):
    a=np.r_[0.,np.cumsum(abs(f.ravel())**2)]
    return t*max(a[width:]-a[:-width])
def ceiling(b,d):
    return t/c*(np.sqrt(b/8)+np.sqrt(d*7/8))**2
def ref(delta,theta):
    overlap=1-abs(delta[:,None]-delta[None,:])
    return c*(1-np.mean(overlap*np.cos(theta[:,None]-theta[None,:])))
worst=c*(.5*z+.25*phase**2)
assert 2*worst<.015
mesh=[]
for m in [100,200,400,800,1600]:
    span=m//100
    slack,errors,dark=[],[],[]
    for _ in range(60):
        s=rng.integers(0,span+1,8)
        a=rng.random(8)*phase
        flat=np.ones((8,m))/np.sqrt(8*m)
        b,d=apply(flat,s,a)
        errors.append(abs(d-ref(s/m,a)))
        dark.append(d)
        f=rng.normal(size=(8,m))+1j*rng.normal(size=(8,m))
        f+=rng.uniform(0,5)*np.exp(1j*rng.uniform(0,2*np.pi,m))
        f/=np.linalg.norm(f)
        b,d=apply(f,s,a)
        slack.append(ceiling(b,d)-peak(f,m-span))
    assert min(slack)>-1e-9 and max(errors)<1e-9 and max(dark)<=worst+1e-9
    # Two pulses in the same output slice, originally less than a slot apart.
    s=np.zeros(8,dtype=int)
    s[4]=span
    mask=np.zeros(8)
    mask[3:5]=1
    same=np.full(8,mask.mean())
    diff=mask-same
    v=(np.sqrt(2.)*same/np.linalg.norm(same)+np.sqrt(.05)*diff/np.linalg.norm(diff))/np.sqrt(c)
    f=np.zeros((8,m))
    for j in range(8):
        f[j,m//2-s[j]]=v[j]
    b,d=apply(f,s,np.zeros(8))
    protect=peak(f,m-span)
    extended=peak(f,m-span+1)
    assert b<2.15 and d<.06 and protect<=ceiling(b,d)+1e-9 and extended>.75
    # A missed residual port has no finite upper bound on incident action.
    f=np.outer(W[5],np.ones(m)/np.sqrt(m))*4
    observed=W@f
    invisible=np.linalg.norm(np.delete(observed,5,axis=0))
    blind_peak=peak(f,m-span)
    assert invisible<1e-9 and blind_peak>.75
    mesh.append(dict(ticks=m,cases=len(slack),slack=min(slack),overlap_error=max(errors),
        residual_max=max(dark),shifted_bright=b,shifted_dark=d,guarded=protect,one_tick_over=extended,
        broken_seen_norm=invisible,missed_channel=blind_peak))
save(name+'-mesh',mesh)
held=[]
for k in range(9):
    d=np.r_[np.zeros(k),np.ones(8-k)*z]
    h=np.r_[np.zeros(k),np.ones(8-k)*phase]
    p=ref(d,h)
    assert -1e-9<=p<=worst
    held.append(dict(first_group=k,per_photon=p,pair_leakage=1-(1-p)**2,
                      conditional_budget_left=.015-(1-(1-p)**2)))
save(name+'-leakage',held)
def geom(skew):
    side=7.74
    return ((side-.04)**2-(side-.74+skew)**2)/64
def vertical(x):
    return 2*max(0.,min(x+.73,7.87)-x-.04)/64
assert abs(quad(vertical,.13,7.87,points=[7.14,7.83])[0]-geom(z))<1e-9
def win(tau):
    return .5*(1+geom(z)*(.79*tau)**2)-.015
curve=[]
for T in np.arange(60,101)/100:
    curve.append(dict(timing=T,check=c,max_interval=T/t*ceiling(2.30,.11),
        certifies=int(T/t*ceiling(2.30,.11)<.75),min_success=win(T),ceiling=.515))
save(name+'-data',curve)
assert ceiling(2.3,.11)<.75<ceiling(2.3,.11)/t
n=524288
a,b=np.sort(8*rng.random((n,2)),axis=1).T
inside=(a>=.13)&(b<=7.87)&(b-a>.04)&(b-a<=.73)
ok=(rng.random((n,2))<t).all(axis=1)&(rng.random((n,2))<.79).all(axis=1)
x=a+rng.uniform(-.01,.01,n)
y=b+rng.uniform(-.01,.01,n)
seen=(x>=.12)&(y<=7.88)&(y-x<=.75)&(b-a>.04)&ok
assert seen[inside&ok].all()
# Equal subgroups at extreme phase and time shifts, counts sorted into three destinations.
q=held[4]['per_photon']
out=rng.multinomial(2,[c-q,q,1-c],size=n)
passed=(out[:,0]<=2.15)&(out[:,1]<=.06)
choice=rng.random(n)<.5
won=np.where(choice,seen,passed)
samples=[]
for m in [4096,32768,n]:
    def avg(y):return np.mean(y[:m])
    samples.append(dict(launches=m,pair_target=geom(z),pair=avg(inside),protected=avg(inside&ok),
        clock=avg(seen),dark=avg(~passed),dark_target=held[4]['pair_leakage'],wins=avg(won)))
save(name+'-samples',samples)
N=200000
cut=int(binom.isf(.001,N,.515))+1
assert binom.sf(cut-1,N,.515)<=.001<binom.sf(cut-2,N,.515)
trials=[]
for label,p in [('null ceiling',.515),('protected',win(t)),('equalized at .82',win(c)),
                ('hypothetical loss .4 dB per stage in both paths',win(10**(-.4*3/10))),
                ('equalized at .01',win(.01))]:
    draws=rng.binomial(N,p,100000)
    trials.append(dict(case=label,p=p,n=N,cut=cut,upper=binom.sf(cut-1,N,p),miss=binom.cdf(cut-1,N,p),
        sim_reject=(draws>=cut).mean()))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Matching losses can protect the test, but costs real counts',(11.8,4.25))
T=np.asarray([r['timing'] for r in curve])
a.plot(T*100,[r['max_interval'] for r in curve],color=blue)
a.axhline(.75,color=orange,ls='--',label='Required for two marks')
a.scatter([85],[ceiling(2.30,.11)],color=blue)
a.annotate(f'{ceiling(2.30,.11):.3f} unit',(85,ceiling(2.30,.11)),xytext=(68,.785),fontsize=9,
           arrowprops=dict(arrowstyle='-',color=gray))
a.set(xlim=(60,100),ylim=(.46,.92),xlabel='Transmission to timing meter (%)',
      ylabel='Most action allowed by check',title='82% transmission to interferometer')
a.legend(loc='lower right',fontsize=8)
b.plot(T*100,[r['min_success']*100 for r in curve],color=blue,label='Protected quantum comparison')
b.axhline(51.5,color=orange,ls='--',label='Payment ceiling when certified')
b.axvspan(100*t*.75/ceiling(2.30,.11),100,color=gray,alpha=.16,label='Storage proof unavailable')
b.scatter([85],[win(t)*100],color=blue)
b.set(xlim=(60,100),ylim=(49.7,53.8),xlabel='Transmission to timing meter (%)',
      ylabel='Successes per 100 launches',title='Too little transmission loses the contrast')
b.legend(fontsize=8,loc='upper left')
finish(fig,name)
