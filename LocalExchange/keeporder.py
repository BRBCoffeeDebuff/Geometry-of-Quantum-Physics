"""Success at one common blank, full sequences versus symmetric occupations."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.stats import beta,binom
from itertools import product
from math import comb
name='keeporder'
rng=np.random.default_rng(73003)
rows,tests,trials,thresholds,powers=[],[],[],[],[]
alpha=.0005
def ceiling(m,r):
    return -np.expm1(m*np.log1p(-r))/(m*r)
def robust(m,r,f):
    z=m*r
    e=np.sqrt((1+z)*f+z*np.expm1(.025/2)**2)
    return ceiling(m,r)*(1+2*np.sqrt(z)*e)
def count(m,r,L,kind):
    if L is None:
        if kind=='ordered':
            return min(1.,1/(m*r))
        return ceiling(m,r)
    dims=np.asarray([m**k if kind=='ordered' else comb(k+m-1,k) for k in range(L+1)])
    Z=dims@np.power(r,np.arange(L+1))
    return (1-1/Z)/(m*r)
for m in (2,3):
    for kind in ('ordered','symmetric'):
        for L in range(1,13):
            prob=count(m,.25,L,kind)
            limit=count(m,.25,None,kind)
            rows.append(dict(kind=kind,labels=m,r=.25,cap=L,success=prob,limit=limit,
                             gap=limit-prob,commuting_limit=ceiling(m,.25)))
        for mr in np.linspace(.2,1.8,81):
            r=mr/m
            thresholds.append(dict(kind=kind,labels=m,mr=mr,r=r,s=-np.log(r),
                    cap8=count(m,r,8,kind),cap80=count(m,r,80,kind),
                    limiting_success=count(m,r,None,kind)))

def matrix(kind,m,L,atten=None,phase=0,twist=0,wrong=0,copies=1):
    s=np.log(4.)
    r=.25
    if kind=='ordered':
        states=[k for n in range(L+1) for k in product(range(m),repeat=n)]
        height=lambda k: len(k)
    else:
        states=[k for k in product(range(L+1),repeat=m) if sum(k)<=L]
        height=sum
    d=len(states)
    N=d*copies
    index={z:i for i,z in enumerate(states)}
    basis=np.array([height(k) for k in states])
    E=((s+wrong)*basis[:,None]+np.arange(copies)*np.log(3)).ravel()
    p=np.exp(-E)
    p/=p.sum()
    V=np.eye(N)
    if twist:
        a,b=0,N-1
        V[np.ix_([a,b],[a,b])]=[[np.cos(twist),-np.sin(twist)],
                                  [np.sin(twist),np.cos(twist)]]
    scale=np.ones(m) if atten is None else np.array(atten)
    links=[]
    for j in range(m):
        b=np.zeros((d,d),complex)
        for n,k in enumerate(states):
            if height(k)==L:
                continue
            if kind=='ordered':
                b[index[(j,)+k],n]=1
            else:
                dest=list(k)
                dest[j]+=1
                b[index[tuple(dest)],n]=np.sqrt((k[j]+1)/(sum(k)+1))*np.exp(1j*phase*k[0]*(j==1))
        links.append(scale[j]*np.kron(b,np.eye(copies)))
    C=np.hstack(links)
    # Build a Hamiltonian whose cross block after one unit of time is -i C.
    W,t,Z=np.linalg.svd(C,full_matrices=False)
    assert max(t)<1+1e-10
    vals=np.arcsin(np.clip(t,0,1))
    vals[t>1-1e-13]=np.pi/2
    K=(W*vals)@Z
    G=np.zeros(((m+1)*N,)*2,complex)
    G[:N,N:]=K
    G[N:,:N]=K.conj().T
    U=expm(-1j*G)
    assert np.linalg.norm(U@U.conj().T-np.eye(len(U)))<1e-9
    assert np.linalg.norm(U[:N,N:]+1j*C)<1e-9
    blocks=[V.T@B@V for B in np.hsplit(U[:N,N:],m)]
    T=np.hstack(blocks)
    gap=E[:,None]-E[None,:]-s
    flow=sum(abs(b)**2 for b in blocks)
    a=(flow*p[None,:]).sum()/m
    prob=(flow*(r*p[None,:]+p[:,None])*(abs(gap)>.02)).sum()/(1+m*r)
    energy=np.sqrt((flow*(np.sqrt(p[:,None])-np.sqrt(r*p[None,:]))**2).sum())
    bad=r*(T*np.tile(p,m))@T.conj().T-np.diag(p)
    nu=np.clip(np.linalg.eigvalsh(bad),0,None).sum()
    assert nu<=2*np.sqrt(m*r)*energy+1e-9
    assert energy**2<=(1+m*r)*prob+m*r*np.expm1(.025/2)**2+1e-9
    b0,b1=blocks[:2]
    comm=np.linalg.norm(b0@b1-b1@b0)
    psi=b0@b1*np.sqrt(p)[None,:]
    phi=b1@b0*np.sqrt(p)[None,:]
    fringe=np.vdot(psi,phi)
    pair=(np.vdot(psi,psi).real+np.vdot(phi,phi).real)/2
    if kind=='symmetric' and not phase:
        assert comm<1e-9
        assert a<=ceiling(m,r)*(1+nu)+1e-9
        assert a<=robust(m,r,prob)+1e-9
    if not (wrong or twist or atten):
        assert abs(a-count(m,r,L,kind))<1e-9
        assert prob<1e-10
    tests.append(dict(kind=kind,labels=m,cap=L,d=N,copies=copies,attenuation=' '.join(map(str,scale)),
                      phase=phase,energy_twist=twist,wrong=wrong,success=a,discrepancy=prob,
                      root_error=energy,positive_excess=nu,commutator=comm,
                      conservative_ceiling=robust(m,r,prob),both_success=pair,
                      fringe_real=fringe.real,fringe_imag=fringe.imag,
                      dark_joint=max(0,(pair-fringe.real)/2)))

for mode in ('ordered','symmetric'):
    for L in (2,3,4):
        matrix(mode,2,L)
    matrix(mode,3,2)
    matrix(mode,2,3,copies=2)
matrix('symmetric',2,3,atten=[0,0])
matrix('symmetric',2,3,phase=.18)
matrix('symmetric',2,3,wrong=.4)
matrix('symmetric',2,3,wrong=-.7)
for i in range(32):
    matrix('symmetric',2,3,atten=list(rng.uniform(.5,1,2)),twist=rng.uniform(.01,.45))

def decisions(n,k):
    upper=beta.ppf(1-alpha,k+1,n-k) if k<n else 1.
    high=robust(2,.25,upper+.00002)
    return upper,high,high+np.sqrt(np.log(1/alpha)/(2*n))+.001

for n in (5000,100000):
    for kind in ('ordered','symmetric'):
        prob=count(2,.25,8,kind)
        # Draw a basis state, then an independent incoming label, in the truncated bath.
        if kind=='ordered':
            states=[k for l in range(9) for k in product(range(2),repeat=l)]
            mass=np.array([.25**len(k) for k in states])
            i=rng.choice(len(mass),n,p=mass/mass.sum())
            obs=np.array([len(states[j])<8 for j in i])
        else:
            states=np.array([k for k in product(range(9),repeat=2) if sum(k)<=8])
            mass=.25**states.sum(axis=1)
            x=states[rng.choice(len(mass),n,p=mass/mass.sum())]
            j=rng.integers(0,2,n)
            flips=(x[np.arange(n),j]+1)/(1+x.sum(axis=1))
            obs=(x.sum(axis=1)<8)&(rng.random(n)<flips)
        flags=(abs(rng.uniform(-.005,.005,n))>.02).sum()
        high,limit,required=decisions(n,flags)
        se=np.sqrt(prob*(1-prob)/n)
        assert abs(prob-obs.mean())<5*se+.0001
        trials.append(dict(kind=kind,N=n,success=prob,observed=obs.mean(),se=se,
              flags=flags,upper_flag=high,robust_limit=limit,need_rate_above=required,
              reject=int(obs.mean()>required)))
    # Probability to reject after zero measured flags. Conservative power
    # with binomial instruments, including a range of possible false flags.
    for y in (0,1,3,5,10,20,40):
        upper,limit,required=decisions(n,y)
        worst=count(2,.25,8,'ordered')-.001
        ok=binom.sf(np.floor(n*required),n,worst)
        flag_ok=binom.cdf(y,n,.00002)
        powers.append(dict(N=n,flag_cap=y,ceiling=limit,required=required,
                  success_arm_pass=ok,flag_arm_pass=flag_ok,joint_power_lower=ok*flag_ok))
for tag,tbl in [('data',rows),('controls',tests),('trials',trials),
                  ('threshold',thresholds),('power',powers)]:
    save(name+'-'+tag,tbl)
fig,(ax,bx)=figure(name,'What does a common blank have to remember?',(10.4,4.25))
for key,c,label in [('ordered',blue,'Arrival sequence'),('symmetric',orange,'Occupation counts')]:
    rr=[u for u in rows if u['kind']==key and u['labels']==2]
    ax.plot([u['cap'] for u in rr],[u['success'] for u in rr],'.-',color=c,lw=2,label=label)
    qq=[u for u in thresholds if u['kind']==key and u['labels']==2]
    bx.plot([u['mr'] for u in qq],[u['limiting_success'] for u in qq],color=c,lw=2)
ax.axhline(.875,color=gray,ls=':',lw=1.4)
ax.set_xlabel('Maximum number stored')
ax.set_ylabel('Mean success, two labels at a gap of log 4')
ax.legend(loc='lower right',fontsize=9)
ax.set_xlim(.8,12.2)
ax.set_ylim(.63,1.015)
bx.axvline(1,color=gray,ls=':',lw=1.4)
bx.set_ylabel('Limiting mean success, two labels')
bx.set_xlabel('Two times the Boltzmann factor')
bx.text(1.04,.98,'Heat threshold',fontsize=9,va='top')
bx.set_ylim(.47,1.02)
finish(fig,name)
