"""Click probabilities and full optical-space checks for the bypass inequality."""
from itertools import product
from scipy.linalg import expm
from common import np,save,figure,finish,blue,green,orange,gray

name='manyclicks'
rng=np.random.default_rng(73016)
eps=1e-8
def weight(x,L,s,r,d,cap=True):
    assert L>x*s/r
    if cap:
        d=min(d,(1+x)/(1/s+x/r))
    return (1+x)*s/d*L/(L-x*s/r)
def power(A,n):
    X=np.ones((1,1))
    for _ in range(n):
        X=np.kron(X,A)
    return X
def tensor(n,x,L,s,r,d,b,m=1):
    # Ordered particles, m internal modes on each side. Retain all permutation sectors.
    I=np.eye(2*m)
    U=np.linalg.qr(rng.normal(size=(m,m))+1j*rng.normal(size=(m,m)))[0] if m>1 else np.eye(1)
    F=np.hstack([-np.sqrt(x)*U,np.eye(m)])/np.sqrt(1+x)
    R=np.diag(np.repeat([r,0.],m))
    J=np.diag(np.repeat([0.,s],m))
    dark=d*F.conj().T@F
    T=power(I,n)
    M=power(I-R,n)
    G=power(I-R-J,n)
    return L*(T-M)+b*(T-power(I-dark,n))-(M-G)

def fock(n,x,L,s,r,d,b):
    # Independent two-mode boson calculation in the number basis j=0,...,n.
    j=np.arange(n+1)
    f=np.sqrt((j[:-1]+1)*(n-j[:-1]))
    gen=np.diag(f,1)-np.diag(f,-1)
    V=expm(np.arctan(np.sqrt(x))*gen)
    noR=(1-r)**(n-j)
    H=noR*(1-(1-s)**j)
    W=L*np.diag(1-noR)+b*V.T@np.diag(1-(1-d)**j)@V-np.diag(H)
    return W
def check(label,x,L,s,r,d):
    b=weight(x,L,s,r,d)
    raw=weight(x,L,s,r,d,False)
    for n in range(25):
        G=fock(n,x,L,s,r,d,b)
        v=np.linalg.eigvalsh(G)[0]
        w=np.linalg.eigvalsh(fock(n,x,L,s,r,d,raw))[0]
        assert v>=-eps
        row=dict(case=label,n=n,x=x,price=L,signal=s,reference=r,difference=d,b=b,raw_b=raw,
                 gap=v,uncapped=w,weak='',tensor='',restricted_error='',multimode='')
        if n==1 and b==raw:
            weak=np.linalg.eigvalsh(fock(n,x,L,s,r,d,b*.9999))[0]
            assert weak<0 and abs(v)<eps
            row['weak']=weak
        if n<=6:
            T=tensor(n,x,L,s,r,d,b)
            Q=np.eye(n+1)[[a.bit_count() for a in range(2**n)]]
            Q=Q/np.linalg.norm(Q,axis=0)
            row['tensor']=np.linalg.eigvalsh(T)[0]
            row['restricted_error']=np.linalg.norm(G-Q.T@T@Q)
            assert row['restricted_error']<eps and row['tensor']>-eps
        if n<=3:
            row['multimode']=np.linalg.eigvalsh(tensor(n,x,L,s,r,d,b,2))[0]
            assert row['multimode']>-eps
        tables.append(row)

tables,bright,trials,powers,details=[],[],[],[],[]
ratios=np.array([.7,.3])
L=.65
eta=np.array([.85,.65,.65])
d=.60
weights=np.array([weight(x,L,.65,.85,d) for x in ratios])
for label,values in [('binary',[.7,.3]),('three',[.6,.3,.1])]:
    for x in values:
        check(label,x,L,.65,.85,d)
check('broken',.5,.85,.1,.1,1.)
for e in (.1,.33,.83,1.):
    check('uniform',.5,.85,e,e,e)
for i in range(35):
    s,r,d0=rng.uniform(.06,1.,3)
    x=rng.uniform(.12,1.6)
    check('random',x,x*s/r+rng.uniform(.1,1.),s,r,d0)
for n in range(81):
    raw=weight(.5,.85,.1,.1,1.,False)
    good=weight(.5,.85,.1,.1,1.)
    delta=1-(1/3)**n
    bright.append(dict(n=n,success=1-.9**n,difference=delta,uncapped=raw*delta,
                       corrected=good*delta,violation=1-.9**n-raw*delta))
assert bright[-1]['violation']>0
# Direct event probabilities by inclusion-exclusion. On matched trials
# each photon has the same three optical amplitudes, including the bypass.
priors=np.array([.50,.35,.15])
mix=np.array([.15,.75,.10])
alpha=.00001
pg=.25
pc=.75*weights/weights.sum()
scores=np.array([1/pg,-L/pg,-weights[0]/pc[0],-weights[1]/pc[1],0.])
logstep=np.log1p(.012*(scores-.005))
def probability(mask,case,bg):
    # Indices 0,1,2 denote R, A, B. Sum over supersets of silent detectors.
    silent=~mask
    total=0.
    for z in product([False,True],repeat=3):
        z=np.array(z)
        if np.any(z&silent):
            continue
        sel=silent|z
        fac=(1-bg)**sum(sel)
        if case=='early':
            no=sum(priors[i]*sum(mix*(1-eta[i]*sel[i])**np.arange(3)) for i in range(3))
        else:
            x=(priors*eta)[sel].sum()
            no=np.exp(-x) if case=='coherent' else sum(mix*(1-x)**np.arange(3))
        total+=(-1)**sum(z)*fac*no
    return total

def run(case,n,bg):
    setting=rng.choice(3,n,p=np.r_[pg,pc])
    direct=setting==0
    counts=rng.poisson(1.,n) if case=='coherent' else rng.choice(3,n,p=mix)
    flags=rng.choice(3,n,p=priors) if case=='early' else np.ones(n,dtype=int)
    # Sample photon routing and inefficient on/off registration explicitly.
    paths=np.zeros((n,3),int)
    for j in range(max(counts)):
        use=np.flatnonzero(counts>j)
        chosen=flags[use] if case=='early' else rng.choice(3,len(use),p=priors)
        paths[use,chosen]+=1
    clicks=(rng.binomial(paths,eta)>0)|(rng.random((n,3))<bg)
    total=clicks.sum(1)
    hit=direct&(total==1)&(flags>0)&clicks[np.arange(n),flags]
    bypass=direct&clicks[:,0]
    # In either comparison arm the source is aligned exactly. Compute the
    # difference port by rotating the incident mode, including in the early control.
    dark=np.zeros(n,bool)
    darkrates=[]
    for j,k in enumerate(np.sqrt(ratios)):
        u=np.array([[-k,1.],[1.,k]])/np.sqrt(1+k*k)
        rate=(u@np.sqrt(priors[[0,j+1]]))[0]**2*d
        assert rate<eps
        fire=(rng.binomial(counts,rate)>0)|(rng.random(n)<bg)
        dark|=(setting==j+1)&fire
        darkrates.append(bg)
    rec=np.select([hit,bypass,dark&(setting==1),dark&(setting==2)],[0,1,2,3],default=4)
    probs=[]
    for z in product([False,True],repeat=3):
        mask=np.array(z)
        p=probability(mask,case,bg)
        probs.append(p)
        obs=np.count_nonzero(direct&np.all(clicks==mask,axis=1))
        assert abs(obs/direct.sum()-p)<=5*np.sqrt(max(0.,p*(1-p))/direct.sum())+.0001
        details.append(dict(case=case,n=n,bg=bg,pattern=''.join(str(int(x)) for x in mask),
                            probability=p,observed=obs,readouts=direct.sum()))
    # Binary code 010 means sole A. In the early case the source reveals
    # its chosen path even if all photons fail to register.
    if case=='early':
        H=sum(priors[i]*(1-sum(mix*(1-eta[i])**np.arange(3))*(1-bg))*(1-bg)**2 for i in [1,2])
    else:
        H=probs[2]
    R=sum(probs[4:])
    P=np.r_[pg*H,pg*R,pc*darkrates]
    P=np.r_[P,1-P.sum()]
    freq=np.bincount(rec,minlength=5)/n
    assert np.all(abs(freq-P)<=5*np.sqrt(P*(1-P)/n)+.0001)
    logprod=np.cumsum(logstep[rec])
    crossed=np.flatnonzero(logprod>=np.log(1000))
    trials.append(dict(case=case,n=n,background=bg,readouts=direct.sum(),
        no_click=np.sum(direct&(total==0)),sole=np.sum(direct&(total==1)),
        coincidence=np.sum(direct&(total>=2)),correct=np.sum(hit),bypass=np.sum(bypass),
        dark1=np.sum(rec==2),dark2=np.sum(rec==3),H=H,R=R,score=freq@scores,expect=P@scores,
        log_e=logprod[-1],reject=int(len(crossed)>0),first=int(crossed[0]+1) if len(crossed) else 0))
    return P
for n in (5000,300000):
    for case in ('mixed','coherent','early'):
        P=run(case,n,alpha)
mu=P@logstep
var=P@(logstep-mu)**2
for n in (5000,10000,20000,50000,100000,200000,300000):
    g=n*mu-np.log(1000.)
    powers.append(dict(n=n,log_mean=n*mu,log_sd=np.sqrt(n*var),threshold=np.log(1000),
                       lower=g*g/(g*g+n*var) if g>0 else 0.))
for tag,rows in zip(('data','bright','trials','power','patterns'),(tables,bright,trials,powers,details)):
    save(name+'-'+tag,rows)
fig,(ax,bx)=figure(name,'What changes when one click can hide several photons?',(10.7,4.2))
for key,color,label in [('success',orange,'Correct sole click'),('uncapped',blue,'One-photon correction')]:
    ax.plot([r['n'] for r in bright],[r[key] for r in bright],color=color,label=label,lw=2.3)
ax.set(xlabel='Incident photons, all in one signal port',ylabel='Probability or proposed ceiling',ylim=(-.02,1.04))
ax.legend(loc='lower right',fontsize=9)
for i,case in enumerate(('mixed','coherent','early')):
    row=trials[3+i]
    bx.bar(i-.17,row['H'],width=.31,color=orange,label='Correct sole click' if i==0 else '')
    bx.bar(i+.17,L*row['R']+alpha*weights.sum(),width=.31,color=blue,label='Calibrated ceiling' if i==0 else '')
bx.set_xticks([0,1,2],['Mixture','Coherent','Early leak'])
bx.set(ylabel='Probability per direct launch or bound',ylim=(0,.38))
bx.legend(ncols=2,loc='upper center',fontsize=8.5)
finish(fig,name)
