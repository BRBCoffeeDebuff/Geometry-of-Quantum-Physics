"""One-dimensional and coarse blanks in a thermal memory. All probabilities per launch."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import beta,binom
from itertools import product
name='blankspace'
rng=np.random.default_rng(73005)
matrix,checks,limits,powers,trials=[],[],[],[],[]
X=np.array([[0,1],[1,0]],complex)
Z=np.diag([1.,-1.])
alpha=.0005

def reference(d):
    return np.eye(d).ravel()/np.sqrt(d)
def test(U,p,d,b,key,rows,meta):
    # Output probe has b blank directions, followed by d code directions.
    n=len(p)
    assert np.linalg.norm(U.conj().T@U-np.eye((b+d)*n))<1e-9
    T=U[:b*n,b*n:].reshape(b,n,d,n)
    # Amplitudes for a reference entangled with the input, plus an untouched
    # purification of p. Indices are reference, memory, blank, purification.
    amp=T.transpose(2,1,0,3)*np.sqrt(p/d)
    f=amp.reshape(d*n,b*n)
    choi=f@f.conj().T
    blank=amp.transpose(2,0,1,3).reshape(b,-1)
    blank=blank@blank.conj().T
    prob=np.trace(choi).real
    pure=np.trace(choi@choi).real
    # Bell projector after inverse, with a fresh uniformly mixed blank.
    result=np.zeros((d*d,d*d),complex)
    for a in range(b):
        for k in range(n):
            K=T[a,:,:,k].conj().T
            L=np.kron(np.eye(d),K)
            result+=L@choi@L.conj().T/b
    v=reference(d)
    bell=(v@result@v).real
    # Independent direct propagation of each initial mixture component.
    direct=0.
    for k in range(n):
        if not p[k]:
            continue
        psi=U[:,b*n+k::n].T/np.sqrt(d)
        for j in range(b):
            kept=psi[:,j*n:(j+1)*n]
            for fresh in range(b):
                x=np.zeros_like(psi)
                x[:,fresh*n:(fresh+1)*n]=kept
                out=(x@U.conj())[:,b*n:].reshape(d,d,n)
                direct+=p[k]/b*np.linalg.norm(np.einsum('iik->k',out)/np.sqrt(d))**2
    assert abs(direct-bell)<1e-9
    diagonal=(np.diag(blank).real**2).sum()/b
    assert bell>=diagonal-1e-9 and diagonal>=prob**2/b**2-1e-9
    trans=choi.reshape(d,n,d,n).transpose(2,1,0,3).reshape(d*n,d*n)
    negativity=-np.minimum(np.linalg.eigvalsh(trans),0).sum()
    pop=choi.reshape(d,n,d,n)
    trace_distance=d*np.linalg.norm(pop[0,:,0,:]-pop[1,:,1,:],ord='nuc')/2
    rows.append(dict(case=key,d=d,b=b,memory=n,initial_rank=np.count_nonzero(p>0),
                p=prob,bell=bell,inverse_error=abs(direct-bell),predicted=prob**2/b**2,
                choi_purity_raw=pure,negativity_raw=negativity,
                distinction_01_raw=trace_distance,blank_from_uniform=np.linalg.norm(blank-prob*np.eye(b)/b),
                **meta))
    return choi,blank

def thermal(d,b,L,kind,initial='thermal',accept=None):
    s=np.log(8.)
    words=[w for a in range(L+1) for w in product(range(d),repeat=a)]
    index={w:i for i,w in enumerate(words)}
    n=b*len(words)
    E=s*np.repeat([len(w) for w in words],b)
    p=np.exp(-E)
    if initial=='pure_key':
        p[np.arange(n)%b!=0]=0
    p/=p.sum()
    full=E[None,:]+s*np.r_[np.zeros(b),np.ones(d)][:,None]
    U=np.eye((b+d)*n,dtype=complex)
    sets=[np.eye(b)]*d
    if kind=='copy':
        assert b==2
        sets=[np.eye(2),X,Z,X@Z][:d]
    if accept is None:
        accept=d
    for i in range(accept):
        for j,w in enumerate(words):
            if len(w)==L:
                continue
            a=(b+i)*n+j*b+np.arange(b)
            out=np.arange(b)*n+b*index[(i,)+w]
            U[a,a]=U[out,out]=0
            U[np.ix_(out,a)]=sets[i]
            U[np.ix_(a,out)]=np.conj(sets[i]).T
    cost=np.linalg.norm((full.ravel()[:,None]-full.ravel()[None,:])*U)
    assert cost<1e-9
    choi,blank=test(U,p,d,b,kind,matrix,dict(initial=initial,accepted=accept,levels=L,energy_error=cost))
    success=(1-(d/8)**L/sum((d/8)**j for j in range(L+1)))*accept/d
    assert abs(matrix[-1]['p']-success)<1e-9
    if kind=='copy' and initial=='thermal':
        assert matrix[-1]['negativity_raw']<1e-9
    if initial=='thermal':
        assert matrix[-1]['blank_from_uniform']<1e-9
    return choi,blank
for d in (2,4):
    for L in (1,2):
        thermal(d,1,L,'record')
        thermal(d,1,L,'one_label',accept=1)
        c,a=thermal(d,2,L,'record')
        x,b=thermal(d,2,L,'copy')
        assert np.linalg.norm(a-b)<1e-10
        y,_=thermal(d,2,L,'copy','pure_key')
for _ in range(24):
    d,b,n=rng.choice([2,4]),rng.choice([1,2]),rng.integers(2,7)
    k=(b+d)*n
    U,_=np.linalg.qr(rng.normal(size=(k,k))+1j*rng.normal(size=(k,k)))
    p=rng.uniform(size=n)
    p[rng.integers(1,n+1):]=0
    test(U,p/p.sum(),d,b,'haar',checks,{})
for d in (2,4):
    for L in range(1,13):
        z=d/8
        good=1-z**L/sum(z**j for j in range(L+1))
        limits.append(dict(d=d,cap=L,success=good,one_label=good/d,clean_bell=good,
                   mixed_key_classical_limit=good/d,retained_order=good))
def high(obs,n):
    return 1. if obs==n else beta.ppf(1-alpha,obs+1,n-obs)
# d=2 code consisting of the two alternative orders 12 and 21.
mass=.5**np.arange(9)
mass=mass/mass.sum()
flag=mass[-1]
p=mass[:-2].sum()
k=4*np.exp(.025)
cost=1+k+np.hypot(1,k)
def floor(f,n):
    return max(0.,1-cost*(high(f,n)+.00002))**2
for n in (5000,100000):
    flags=rng.binomial(n,flag)
    assert abs(flags/n-flag)<5*np.sqrt(flag*(1-flag)/n)+.0001
    predicted=floor(flags,n)
    cap=int(binom.ppf(.999,n,flag+.00002))
    pred=floor(cap,n)
    cutoff=int(binom.ppf(alpha,n,max(0.,pred-.002)))-1
    assert cutoff<0 or high(cutoff,n)+.002<pred
    for z in (1.,.98,.9,.8,.5,0.):
        # An external tag has branch overlap z. Recover the label only,
        # retaining every unsuccessful trial as zero.
        ideal=p*(1+z)/2
        good=rng.choice(9,n,p=mass)<7
        hits=np.count_nonzero(good & (rng.random(n)<(1+z)/2))
        se=np.sqrt(ideal*(1-ideal)/n)
        assert abs(hits/n-ideal)<5*se+.0001
        hi=min(1.,high(hits,n)+.002)
        trials.append(dict(N=n,tag_overlap=z,flags=flags,prediction=predicted,write=good.mean(),
                ideal_bell=ideal,bell=hits,observed=hits/n,se=se,upper=hi,
                reject_closed=int(hi<predicted),tag_dist=np.sqrt(1-z*z)))
        powers.append(dict(N=n,calibration_cap=cap,floor=pred,max_bell=cutoff,overlap=z,
                    lower_power=binom.cdf(cap,n,flag+.00002)*binom.cdf(cutoff,n,min(1.,ideal+.002))))
for tag,items in [('data',matrix),('checks',checks),('depth',limits),('power',powers),('trials',trials)]:
    save(name+'-'+tag,items)

fig,(ax,bx)=figure(name,'A blank can conceal a second output',(10.6,4.1))
for b,label,c in [(1,'One blank state',blue),(2,'Two blank states',orange)]:
    ds=np.arange(2,17)
    ax.plot(ds,np.minimum(1.,b*b/ds),'.-',color=c,lw=2,label=label)
ax.set_xticks([2,4,6,8,10,12,14,16])
ax.set_xlabel('Number of possible inputs')
ax.set_ylabel('Maximum success with classical storage')
ax.set_ylim(0,1.06)
ax.legend(fontsize=9)
z=np.linspace(0,1,201)
bx.plot(z,p*(1+np.sqrt(1-z*z))/2,color=blue,lw=2,label='Accessible Bell return')
bx.axhline(p,color=green,ls='--',label='Two blanks')
bx.axhline(trials[-1]['prediction'],color=orange,ls=':',label='Closed reversal minimum')
bx.set_xlabel('Distinguishability of the escaped record')
bx.set_ylabel('Probability per launch')
bx.set_ylim(.45,1.04)
bx.legend(loc='lower left',fontsize=9)
finish(fig,name)
