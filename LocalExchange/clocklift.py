"""Stationary finite clock: fit translations of projectors to a short time segment."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import logm,expm
from scipy.stats import binom
from scipy.special import j0
from math import sqrt,pi
rng=np.random.default_rng(70003)
def gramray(v):
    return (v[:,:,None]*v[:,None,:].conj()).reshape(len(v),-1)
def loop(v):
    return np.prod((v.conj()*np.roll(v,-1,axis=0)).sum(axis=1))
def matrix(t,w,p):
    return np.exp(-1j*np.outer(t,w))*np.sqrt(p)
def translation(w,p):
    d=len(w)
    Q=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
    H=(Q*w)@Q.conj().T
    def states(t):
        return gramray(matrix(t,w,p)@Q.T)
    t=np.linspace(-1.6,1.6,151)
    test=np.r_[rng.uniform(2.,6.,50),rng.uniform(-5.,-2.,50)]
    ref=np.array([expm(-1j*H*x)@(Q@np.sqrt(p)) for x in test])
    assert np.linalg.norm(gramray(ref)-states(test))<1e-9
    X=states(t)
    _,s,V=np.linalg.svd(X,full_matrices=False)
    r=np.count_nonzero(s>1e-10)
    U=V[:r].conj().T
    a=X@U
    result=[]
    for delta in (.4,.2,.1,.05):
        M=np.linalg.lstsq(a,states(t+delta)@U,rcond=None)[0]
        G=logm(M)/delta
        err=np.linalg.norm(G+G.conj().T)
        pred=np.vstack([states([0])@U@expm(x*G)@U.conj().T for x in test])
        worst=max(np.linalg.norm(gramray(ref)-pred,axis=1))
        assert worst<1e-9 and err<1e-9
        result.append(dict(frequencies=d,rank=r,step=delta,skew_error=err,heldout=len(test),
                           worst=worst,speed=sqrt(p@(w*w)-(p@w)**2)))
    return result
rows=[]
for w,p in [(np.array([0.,1.,2.]),np.array([.64,.32,.04])),
            (np.array([0.,1.,1+sqrt(2)]),np.array([.25,.3,.45]))]:
    rows+=translation(w,p)
save('clocklift-data',rows)
def clock(t):
    return np.stack([np.cos(t)+1j*np.cos(2*t),np.sin(t),np.sin(2*t)],axis=1)/sqrt(8)
def gauss(t):
    y=clock(t)
    v=(abs(y)**2).sum(axis=1)
    assert max(abs(v-.25))<1e-9
    return np.exp(y.conj()@y.T-(v[:,None]+v)/2)
def cycle(K):
    return np.prod(K[np.arange(len(K)),np.roll(np.arange(len(K)),-1)])
def traj(t,tag):
    if tag=='oscillator':
        return gauss(t)
    if tag=='alias':
        t=t+.19*np.sin(8*t)
    if tag=='warp':
        t=t+.15*np.sin(t)
    v=matrix(t,[0,1,2],[.16,.68,.16] if tag=='B' else [.64,.32,.04])
    return v.conj()@v.T
grid=np.linspace(0,2*pi,241)
r=[]
for tag in ['A','B','alias','warp','oscillator']:
    y=[]
    for x in grid:
        K=traj(np.array([0,pi/2,pi])+x,tag)
        L=cycle(K)
        y.append(dict(case=tag,shift=x,pair=abs(K[0,1])**2,real=L.real,imag=L.imag))
    r.extend(y)
    if tag in ['A','B','oscillator']:
        assert np.ptp([v['pair'] for v in y])<1e-9
    if tag=='oscillator':
        assert abs(y[0]['imag']+np.exp(-1)*np.sin(.5))<1e-9
        assert abs(y[120]['imag']-np.exp(-1)*np.sin(.5))<1e-9
save('clocklift-loops',r)
t=np.arange(8)*pi/4
assert np.max(abs(traj(t,'alias')-traj(t,'A')))<1e-9
t=rng.uniform(0,5,140)
assert np.max(abs(abs(traj(t,'A'))-abs(traj(t,'B'))))<1e-9
assert np.max(abs(abs(traj(t,'A'))-abs(traj(t,'alias'))))>.05
K=gauss(t)
assert np.max(abs(abs(K)-abs(gauss(t+1.28))))<1e-9
assert np.max(abs(abs(K)**2-np.exp((np.cos(t[:,None]-t)+np.cos(2*(t[:,None]-t))-2)/4)))<1e-9
# Equal distances, different spectral supports or no pure finite orbit.
test=[]
for N in [8,15,27,41]:
    t=2*pi*np.arange(N)/N
    d=t[:,None]-t
    X=.6+.2*np.cos(d)+.2*np.cos(3*d)
    v=np.linalg.eigvalsh(X/N)
    assert v.min()>-1e-9 and np.linalg.matrix_rank(X,tol=1e-9)==5
    # On the continuum any triangle on frequency support needs two gaps summing to a third.
    assert not any(x+y in (1,3) for x in (1,3) for y in (1,3))
    test.append(dict(N=N,impossible_rank=sum(v>1e-9),min_value=X.min(),max_eigen=max(v),
                     rank_A=np.linalg.matrix_rank(abs(traj(t,'A'))**2,tol=1e-9),
                     oscillator_rank=np.linalg.matrix_rank(abs(gauss(t))**2,tol=1e-9)))
save('clocklift-rank',test)
# Wave vectors on a circle versus the continuously isotropic Bessel limit.
theta=np.linspace(0,2*pi,301)
row=[]
for M in (4,6,8,12,16,24,48):
    phi=2*pi*np.arange(M)/M
    amp=np.exp(1j*4*np.cos(theta[:,None]-phi)).mean(axis=1)
    val=abs(amp)**2
    row.append(dict(modes=M,minimum=min(val),maximum=max(val),span=np.ptp(val),
                    target=j0(4.)**2,max_error=max(abs(val-j0(4.)**2))))
assert row[0]['span']>.1 and row[-1]['max_error']<1e-9
save('clocklift-space',row)
trials=[]
for name,r0 in [('null',.505),('alternative',.5*(1+.8*np.sin(.5)/np.e-.01))]:
    N=6000
    risk=binom.sf(3194,N,r0) if name=='null' else binom.cdf(3194,N,r0)
    assert risk<.001
    x=rng.binomial(N,r0,50000)
    se=sqrt(r0*(1-r0)/N/len(x))
    assert abs(x.mean()/N-r0)<5*se
    trials.append(dict(case=name,N=N,cut=3195,risk=risk,rate=r0,batches=len(x),mean=x.mean()/N,
                       se=se,reject=np.mean(x>=3195)))
save('clocklift-trials',trials)
fig,(a,b)=figure('clocklift','Can the clock start anywhere?',(10.5,4))
for tag,c,label in [('A',blue,'finite A'),('B',green,'finite B'),('oscillator',orange,'oscillator')]:
    group=[z for z in r if z['case']==tag]
    for ax,key in [(a,'pair'),(b,'imag')]:
        ax.plot(grid/pi,[z[key] for z in group],color=c,ls='--' if tag=='B' else '-',label=label)
        ax.set_xlabel('start time in units of π')
a.set(ylabel='match at fixed delay π/2',ylim=(0,.68))
a.legend(loc='lower left',ncol=3,fontsize=9)
b.set(ylabel='imaginary part of the loop product',ylim=(-.25,.26))
b.legend(loc='upper left',ncol=3,fontsize=9)
finish(fig,'clocklift')
