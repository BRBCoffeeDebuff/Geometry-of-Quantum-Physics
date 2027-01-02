"""Independent local number averaging, reference occupancy and thermal coherence."""
from common import np,figure,finish,save,blue,orange,green,gray
from scipy.stats import nbinom
name='occupiedrefs'
eta=.6
rng=np.random.default_rng(8508)
def parts(n,total):
    if n==1:
        yield (total,)
    else:
        for k in range(total+1):
            for y in parts(n-1,total-k):
                yield (k,)+y
def blocks(n,mu,r):
    # Fixed total photon sector of the signal. Invariant blocks indexed by local totals.
    b=1/(1+mu)
    t=1-b
    cut=int(nbinom.ppf(1-1e-11,n+1,b))+1
    tail=eta*b*nbinom.sf(cut-1,n+1,b)
    refs=np.array(list(parts(n,r)))
    lens=len(refs)
    R=rng.normal(size=lens)+1j*rng.normal(size=lens)
    R/=np.linalg.norm(R)
    variants={'random':R,'one site':np.eye(lens)[0]}
    if r==1:
        variants['flat']=np.ones(n)/np.sqrt(n)
    else:
        variants['cat']=np.sqrt((refs==r).any(axis=1)/n)
    # A uniform input with a complex phase pattern.
    u=np.exp(.7j*np.arange(n))/np.sqrt(n)
    totals=np.array([p for k in range(cut+1) for p in parts(n,k+r)])
    occ=totals[:,None,:]-refs[None,:,:]
    ok=(occ>=0).all(axis=2)
    p=t**(totals.sum(axis=1)-r)*b**n
    diff=refs[None,:,:]-refs[:,None,:]
    rows,cols=np.where((abs(diff).sum(axis=2)==2))
    i=diff[rows,cols].argmax(axis=1)
    j=diff[rows,cols].argmin(axis=1)
    # Strike matrix entries kept by projectors onto local total numbers.
    f=np.zeros((len(p),lens,lens),complex)
    x=occ[:,cols,i];y=occ[:,cols,j]
    legal=ok[:,rows]&ok[:,cols]
    f[:,rows,cols]=legal*u[i]*u[j].conj()*np.sqrt(np.maximum(0,(x+1)*y))
    scale=eta/(mu*(1+mu))
    output=[]
    for tag,v in variants.items():
        blank=p[:,None]*ok*abs(v)**2
        direct=f*(p*scale)[:,None,None]*v[:,None]*v[None,:].conj()
        c=abs(np.linalg.eigvalsh(direct)).sum()/2
        # Positive completions via annihilating a signal photon at an occupied reference.
        path=np.zeros((len(p),lens,n),complex)
        for a,rv in enumerate(refs):
            for l in np.flatnonzero(rv):
                path[:,a,l]=ok[:,a]*u[l].conj()*v[a]*np.sqrt(np.maximum(occ[:,a,l]+1,0))
        positive=np.zeros_like(direct)
        for s in parts(n,r-1):
            valid=(refs-np.array(s)>=0).all(axis=1)
            mat=np.zeros((len(p),lens),complex)
            for a in np.flatnonzero(valid):
                mat[:,a]=path[:,a,np.argmax(refs[a]-np.array(s))]
            positive+=mat[:,:,None]*mat[:,None,:].conj()
        positive*=(p*scale)[:,None,None]
        di=np.arange(lens)
        positive[:,di,di]=0.
        err=abs(positive-direct).sum()
        assert err<1e-8
        raw=(totals.sum(axis=1)-r)/n-mu
        direct[:,di,di]+=blank*(scale*raw)[:,None]
        D=abs(np.linalg.eigvalsh(direct)).sum()/2
        base=abs(blank*(scale*raw)[:,None]).sum()/2
        occupied=abs(v)**2@(refs>0).sum(axis=1)
        cap=eta*occupied/(n*mu)
        assert c<=cap+1e-8 and D<=c+base+1e-8
        if tag in ['one site','cat']: assert c<1e-10
        special=0.
        if tag=='flat':
            s=np.sqrt(totals)
            A=s[:,:,None]*s[:,None,:]
            A[:,di,di]=0.
            lam=np.linalg.eigvalsh(A)[:,-1]
            special=abs(c-eta*(p*t@lam)/(mu*n)**2)
            assert special<1e-8
        output.append(dict(n=n,mu=mu,ref=r,kind=tag,occupied=occupied,coherence=c,cap=cap,
                    pulse_blank=D,site_counts=base,cut=cut,tail=tail,completion=err,special=special))
    return output
checks=[]
for n,mu in [(2,.25),(3,.25),(4,.25),(2,.75)]:
    for r in [1,2]:checks.extend(blocks(n,mu,r))
save(name+'-checks',checks)
def root(d):
    s=d.sum(axis=1)
    lo=np.zeros(len(s));hi=s.astype(float)
    for _ in range(42):
        mid=(lo+hi)/2
        a=(d/(d+np.maximum(1e-24,mid)[:,None])).sum(axis=1)
        hi=np.where(a<=1,mid,hi);lo=np.where(a>1,mid,lo)
    return (lo+hi)/2
trials=[];data=[]
mu=.25
for n in [2,3,4,8,16,32,64,128,256,512,1024,4096]:
    b=1/(1+mu)
    k=int(np.floor(n*mu))
    base=eta*b*(nbinom.sf(k-1,n+1,b)-nbinom.sf(k,n,b))
    cap=eta/(n*mu)
    lower=max(0,cap*(1-(1+2*mu)/(n*mu)))
    vacuum=eta*(n-1)/(2*n)
    data.append(dict(n=n,baseline=base,cap=cap,lower=lower,vacuum=vacuum))
    if n>256:continue
    x=[]
    for rep in range(16):
        d=rng.geometric(b,(1024,n))-1
        val=root(d)
        if rep==0:
            for row,res in zip(d[:3],val[:3]):
                w=np.sqrt(row)
                ev=np.linalg.eigvalsh(np.outer(w,w)-np.diag(row))[-1]
                assert abs(res-ev)<1e-8
        x.extend(eta*val/(mu*n)**2)
    sd=np.std(x,ddof=1)/np.sqrt(len(x))
    c=np.mean(x)
    assert lower-6*sd<c<cap+6*sd
    exact=next((q['coherence'] for q in checks if q['n']==n and q['kind']=='flat' and q['mu']==mu),None)
    if exact is not None:assert abs(c-exact)<6*sd+1e-8
    trials.append(dict(n=n,N=len(x),coherence=c,se=sd,ratio=c/cap,small_exact=exact))
save(name+'-data',data);save(name+'-trials',trials)
fig,(a,b)=figure(name,'One reference photon shared across the array',(10.8,4.05))
n=[v['n'] for v in data]
a.loglog(n,[v['vacuum'] for v in data],'-',color=green,label='No thermal background')
a.loglog(n,[v['cap'] for v in data],'--',color=orange,label='Bound, warm')
a.loglog([v['n'] for v in trials],[v['coherence'] for v in trials],'o-',color=blue,label='Warm, mean 0.25')
a.set(xlabel='Sites',title='Can we tell the wave from a random site?',ylabel='Best invariant contrast')
a.legend(fontsize=8)
b.semilogx(n,[v['lower']/v['cap'] for v in data],'-',color=orange,label='Lower bound')
b.semilogx([v['n'] for v in trials],[v['ratio'] for v in trials],'o-',color=blue,label='Thermal average')
b.axhline(1,color=gray,ls=':')
b.set(xlabel='Sites',ylabel='Fraction of occupancy bound',title='A single shared photon approaches the bound')
b.legend(fontsize=8)
finish(fig,name)
print(checks[14])
