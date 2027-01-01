"""Whole-field vacuum from one randomly selected recording interval per launch."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import beta,binom
from scipy.special import ndtr
from itertools import combinations_with_replacement,permutations
from functools import reduce
import mpmath as mp
name='movinggate'
rng=np.random.default_rng(73007)
alpha=.001/3
mp.mp.dps=78
scan,steps,checks,cases,trial,power=[],[],[],[],[],[]
# Period-one basis exp(2 pi i j t). Center the first window at zero.
for d in list(range(1,13))+[16,20,24]:
    H=mp.matrix(d)
    for i in range(d):
        for j in range(d):
            u=i-j
            H[i,j]=mp.mpf('.8')*(mp.sin(mp.pi*u/4)/(mp.pi*u) if u else mp.mpf('.25'))
    smallest=float(mp.eigsy(H,eigvals_only=True)[0])
    assert smallest>0
    D=np.subtract.outer(np.arange(d),np.arange(d))
    exact=.2*np.sinc(D/4)
    avg=sum(exact*np.exp(2j*np.pi*D*r/4) for r in range(4))/4
    worst=np.linalg.eigvalsh(avg)[0]
    assert np.linalg.norm(avg-.2*np.eye(d))<1e-9
    scan.append(dict(tones=d,fixed=smallest,fixed_double=np.linalg.eigvalsh(exact)[0],
                     random=worst,one_tone=.2))
    for n in (16,64,256,1024,4096):
        t=((np.arange(n)+.5)/n-.5)/4
        U=np.exp(2j*np.pi*np.outer(t,np.arange(d)))
        h=.2*U.conj().T@U/n
        steps.append(dict(tones=d,points=n,operator_error=np.linalg.norm(h-exact,2),
                          fixed_double=np.linalg.eigvalsh(h)[0],
                          error_min=abs(np.linalg.eigvalsh(h)[0]-smallest)))
# Exact symmetric-power cross-check by propagating the photons into four
# physical output modes (first two observed) before photon counting.
def root(A):
    s,v=np.linalg.eigh(A)
    return (v*np.sqrt(np.maximum(0,s)))@v.conj().T
def sym(n):
    cols=[]
    for occ in combinations_with_replacement([0,1],n):
        v=np.zeros(2**n)
        for word in set(permutations(occ)):
            v[np.ravel_multi_index(word,(2,)*n)]=1.
        cols.append(v/np.linalg.norm(v))
    return np.column_stack(cols)
def lift(A,n):
    return reduce(np.kron,[A]*n)
x=np.array([1,0])
y=np.array([1,1j])/np.sqrt(2)
def proj(v):
    return np.outer(v,v.conj())
for label,Es in [('noncommute',[.8*proj(x),.8*proj(y)]),
                  ('complement',[.8*proj(x),.8*(np.eye(2)-proj(x))]),
                  ('blind',[.8*proj(x)]),('off',[np.zeros((2,2))])]:
    E=sum(Es)/len(Es)
    gap=np.linalg.eigvalsh(E)[0]
    for n in (1,2,3,4):
        S=sym(n)
        det=np.zeros((n+1,n+1),complex)
        silent=np.zeros_like(det)
        for L in Es:
            W=np.vstack([root(L),root(np.eye(2)-L)])
            out=lift(W,n)@S
            hits=np.any(np.indices((4,)*n).reshape(n,-1)<2,axis=0)
            det+=out[hits].conj().T@out[hits]/len(Es)
            silent+=S.T@lift(np.eye(2)-L,n)@S/len(Es)
        err=np.linalg.norm(det+silent-np.eye(n+1))
        m=np.linalg.eigvalsh(det)[0]
        assert err<1e-9 and m>=gap-1e-9
        if n==1:
            assert abs(m-gap)<1e-9
        checks.append(dict(case=label,n=n,min_one=gap,min_n=m,err=err,
                       wrong_independent_min=1-(1-gap)**n))
# Bin occupation comparison. One gate for the whole launch.
def bins(label,occ,weights=None):
    if weights is None:
        weights=[.25]*4
    n=sum(occ)
    click=sum(w*(1-.2**k) for w,k in zip(weights,occ))
    cases.append(dict(case=label,n=n,click=click,
                   classical=sum(w*(1-np.exp(-.8*k)) for w,k in zip(weights,occ)),
                   independent=1-.8**n,valid=int(weights==[.25]*4)))
    if n and weights==[.25]*4:
        assert click>=.2-1e-9
for n in (0,1,2,3,4,8,20):
    bins('one_bin',[n,0,0,0])
    bins('spread',[n//4+int(i<n%4) for i in range(4)])
bins('fixed_blind',[0,1,0,0],[1.,0.,0.,0.])
bins('informed_source',[0,0,1,0],[0.,1.,0.,0.])
bins('outside_or_hidden',[0,0,0,0,1],[.25,.25,.25,.25,0.])
# A Gaussian envelope, sigma=1, arriving late relative to [-1,1].
for t in (0,2,4,6,8,10):
    u=ndtr(1-t)-ndtr(-1-t)
    cases.append(dict(case='delay_'+str(t),n=1,click=.8*u,
                      classical=-np.expm1(-.8*u),independent=.2,valid=0))
def lo(k,n):
    return beta.ppf(alpha,k,n+1-k) if k else 0.
def hi(k,n):
    return beta.ppf(1-alpha,k+1,n-k) if k<n else 1.
def lower(c,k,n,f):
    a=max(0.,1-(hi(c,n)+.0005)/(.78*f))
    return a,a*max(0.,a+max(0.,lo(k,n)-.002)-1.)
# Both cases have the same calibration. The inverse in 73F gives .747 and .3735.
for n in (5000,100000):
    nonempty=rng.random(n)>.90
    bins_in=rng.integers(4,size=n)
    watched=rng.integers(4,size=n)
    c=np.count_nonzero(nonempty&(bins_in==watched)&(rng.random(n)<.8))
    k=rng.binomial(n,.93)
    a,pred=lower(c,k,n,.25)
    for label,true in [('intact',.747),('copy',.3735)]:
        j=rng.binomial(n,true)
        for u,q in [(c,.02),(k,.93),(j,true)]:
            assert abs(u/n-q)<5*np.sqrt(q*(1-q)/n)+.0001
        high=min(1.,hi(j,n)+.003)
        trial.append(dict(n=n,case=label,clicks=c,acceptances=k,
                     vacuum_min=a,return_min=pred,returns=j,
                     upper=high,reject=int(high<pred)))
for f in (1.,.5,.25,.125,.0625):
    for n in (500,1000,2000,5000,10000,20000,50000,100000,200000):
        c=int(binom.ppf(.9995,n,.08*f+.0005))
        k=int(binom.ppf(.0005,n,.928))
        a,b=lower(c,k,n,f)
        top=int(binom.ppf(alpha,n,b-.003))-1 if b>.003 else -1
        if top>=0:
            assert hi(top,n)+.003<b
        power.append(dict(coverage=f,n=n,max_click=c,min_accept=k,
                      vacuum=a,return_min=b,max_return=top,
                      lower_power=.999*binom.cdf(top,n,.3765)))
for tag,r in [('data',scan),('steps',steps),('checks',checks),('cases',cases),
              ('trials',trial),('power',power)]:
    save(name+'-'+tag,r)
fig,(ax,bx)=figure(name,'Can a short time gate test the entire field?',(10.5,4.1))
for k,c,label in [('fixed',orange,'Fixed quarter'),('random',blue,'Random quarter')]:
    ax.semilogy([w['tones'] for w in scan],[w[k] for w in scan],'.-',color=c,label=label)
ax.set_xlabel('Number of consecutive frequencies')
ax.set_ylabel('Least one-photon click probability')
ax.legend(loc='lower left')
for f,c,l in [(1.,green,'Full period'),(.25,blue,'Random quarter'),(.0625,orange,'Random sixteenth')]:
    e=[w for w in power if w['coverage']==f]
    bx.semilogx([w['n'] for w in e],[w['return_min'] for w in e],'.-',color=c,label=l)
bx.axhline(.3735,color=gray,ls='--',label='Detached copy')
bx.set_xlabel('Trials per arm')
bx.set_ylabel('Conservative joint return floor')
bx.set_ylim(0,.8)
bx.legend(fontsize=9,loc='lower right')
finish(fig,name)
