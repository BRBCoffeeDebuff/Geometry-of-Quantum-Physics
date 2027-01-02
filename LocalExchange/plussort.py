"""92L. Accepted subspace, private route and one independent monitor."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.optimize import minimize_scalar
from scipy.stats import beta
name='plussort'
rng=np.random.default_rng(92012)


def edge(k,h):
    c=1-(1-h)**k
    t=1-h*(2-h)/c
    return (1-t*t)/(1+t*t)


def cost(s,d,k,h=.1):
    d=np.maximum(0,d)
    b=h*(2-h)
    if k==1:
        return h*s+b*np.maximum(0,1-np.sqrt(np.maximum(0,1-d*d))-s)
    w=np.maximum(0,d-s)
    u=1-s
    if k==0:
        return h*s+b*w
    j=edge(k,h)
    t=np.maximum(0,(w-u*j)/(1-j)) if j<1 else 0.
    r=np.maximum(0,u-t)
    z=np.maximum(0,w-t)
    return h*s+b*t+(1-(1-h)**k)*(r-np.sqrt(np.maximum(0,(r-z)*(r+z))))


def bottom(d,k,h=.1):
    if k==1:
        return 1-np.sqrt(np.maximum(0,1-d*d))
    if k==0:
        return np.maximum(0,d)
    t=1-h/(1-(1-h)**k)
    z=(1-t*t)/(1+t*t)
    return np.clip((d-z)/(1-z),0,1)


def certify(d,c,k,h=.1):
    top=bottom(d,k,h)
    if np.any(c+1e-9<cost(top,d,k,h)):
        raise ValueError("rates incompatible")
    low=0.
    for _ in range(48):
        m=(low+top)/2
        above=cost(m,d,k,h)>c
        low=np.where(above,m,low)
        top=np.where(above,top,m)
    return np.where(cost(0,d,k,h)<=c,0,top)


def direct(n,amplitudes,k):
    z=np.array(n)
    r=len(z)-1
    # Same vacuum, distinct nonempty supports at left and right.
    U=np.exp(2j*np.pi*np.outer(np.arange(k),z)/k)
    v=U*np.array(amplitudes)
    rho=v.T@v.conj()/k
    delta=np.zeros((2*r+1,2*r+1),complex)
    left=list(range(r+1))
    right=[0]+list(range(r+1,2*r+1))
    delta[np.ix_(left,left)]+=rho
    delta[np.ix_(right,right)]-=rho
    return np.linalg.eigvalsh(delta).clip(min=0).sum()


def attain(s,d,k,h):
    # Explicit pure input. Mixture of a vacuum and number k in one residue,
    # plus distinct branches of number one and two.
    if k==1:
        m=1-np.sqrt(1-d*d)
        n=[0,1,2]
        p=[1-max(s,m),s,max(0,m-s)]
    else:
        b=h*(2-h)
        a=1-(1-h)**k
        u=1-s
        w=max(0,d-s)
        def trial(v):
            return h*s+b*v+a*(u-v-np.sqrt(max(0,(u-w)*(u+w-2*v))))
        opt=min(trial(0.),trial(w),minimize_scalar(trial,bounds=(0,w),
                method='bounded',options={'xatol':1e-14}).fun)
        assert abs(opt-cost(s,d,k,h))<1e-8
        j=edge(k,h)
        t=max(0,(w-j*u)/(1-j)) if k>2 else 0.
        t=min(w,t)
        b0=u-t-np.sqrt(max(0,(u-w)*(u+w-2*t)))
        n=[0,1,k] if k==2 else [0,1,k,2]
        p=[u-t-b0,s,b0] if k==2 else [u-t-b0,s,b0,t]
    p=np.clip(p,0,1)
    achieved=direct(n,np.sqrt(p),k)
    C=p@(1-(1-h)**np.array(n))
    assert abs(p.sum()-1)<1e-8 and abs(C-cost(s,d,k,h))<1e-8 and achieved+1e-8>=d
    assert cost(bottom(d,k,h),d,k,h)<=C+1e-8
    return dict(k=k,h=h,s=s,d=d,achieved=achieved,C=C,p_vac=p[0],p_high=p[2])


rows=[attain(s,d,k,h) for k in [1,2,3,4,16] for h in [.1,.35,.8]
      for s in [0,.1,.65,.97,1] for d in [0,.2,.7,.91,.98,1]]
save(name+'-edges',rows)


def random_case(i,k):
    # First component of each basis pair is kept, second is blocked.
    pairs=[(0,0),(1,0),(0,1),(2,0),(1,1),(1,2),(0,4),(3,0),(4,0),(4,1),
           (7,2),(9,0),(16,0),(17,0),(151,0)]
    n,r=np.array(pairs).T
    rank=1+i%3
    B=rng.normal(size=(len(n),rank,2))+1j*rng.normal(size=(len(n),rank,2))
    B[1]*=10**rng.uniform(-1,2)
    B[0]*=10**rng.uniform(-1,2)
    B/=np.linalg.norm(B)
    pop=(abs(B)**2).sum(axis=(1,2))
    # Trace over the blocked modes and purifying registers only. Reader has a qubit.
    keep=sorted(set(n))
    paths=len(keep)-1
    loc=np.array([keep.index(j) for j in n])
    dim=2*(1+2*paths)
    delta=np.zeros((dim,dim),complex)
    for theta in np.arange(k)*2*np.pi/k:
        for side in [0,1]:
            a=np.zeros((1+2*paths,2,rank,r.max()+1),complex)
            a[np.where(loc==0,0,loc+side*paths),:,:,r]=B.transpose(0,2,1)*np.exp(1j*n*theta)[:,None,None]
            a=a.reshape(dim,-1)
            delta+=(-1)**side*(a@a.conj().T)/k
    D=np.linalg.eigvalsh(delta).clip(min=0).sum()
    C=pop@(1-.9**(n+r))
    bound=cost(pop[1],D,k)
    assert abs(np.trace(delta))<1e-8 and bound<=C+1e-8 and D<=1+1e-8
    return dict(k=k,index=i,D=D,F=pop[1],C=C,minimum=bound)


save(name+'-data',[random_case(i,k) for k in (1,2,4,7,16) for i in range(60)])
n=np.arange(3)
prior=np.array([.005,.994,.001])
dark=1e-5
def rates(x):
    P=.5+.5*(1-dark)*(1-prior@((1-x*.98)**n))
    return 2*P-1,1-(1-dark)*prior@(.9**n)
D,C=rates(.97)
table=[dict(k=k,D=D,C=C,F=.994*.97,nominal=certify(D,C,k).item(),
            cost_at_null=cost(min(.75,bottom(D,k)),D,k)) for k in [1,2,3,4,5,8,16,0]]
save(name+'-design',table)
def controls(label,v,c,F):
    return dict(label=label,D=v,C=c,F=F,min_at_true=cost(F,v,4),
                fails=cost(F,v,4)>c+1e-9)
broken=[controls('aligned',D,C,.994*.97),
        controls('wrong_filter',D,C,.994*.03),
        controls('extra_unseen_photon',D,C,0),
        controls('wire_on_vacuum',1,0,0)]
for mu in [.1,1,2,5]:
    broken.append(controls('laser_'+str(mu),(1-dark)*(1-np.exp(-mu*.98*.97)),
                           1-(1-dark)*np.exp(-mu*.1),np.exp(-mu)*.97*mu))
save(name+'-controls',broken)
def test(loss):
    N=2000000
    G=rng.binomial(N,.5*(1+D)*(1-loss),size=10000)
    B=rng.binomial(N,C*(1-loss)+loss,size=10000)
    u=2*(beta.ppf(.0025,G,1+N-G)-.001)-1
    v=beta.ppf(.9975,1+B,N-B)+.001
    f=certify(u,v,4)
    assert np.array_equal(f>.75,cost(np.minimum(.75,bottom(u,4)),u,4)>v)
    return dict(n=N,missing=loss,mean=f.mean(),q05=np.quantile(f,.05),q95=np.quantile(f,.95),
                power=(f>.75).mean(),sd=f.std())
fore=[test(r) for r in [0,.001,.002,.003,.004,.005,.0075,.01,.0125,.015,.02]]
save(name+'-power',fore)
fig,(ax,bx)=figure(name,'What reached the bright port?',(10.5,3.9))
S=np.linspace(0,1,501)
for k,col,lab in [(1,gray,'No turn'),(2,orange,'Two'),(4,blue,'Four'),(0,green,'Continuous')]:
    ax.plot(S,cost(S,D,k),color=col,label=lab)
ax.axhline(C,ls='--',color='k',lw=1,label='Example monitor')
ax.set(xlabel='Weight of one accepted photon and no others',ylabel='Least total click probability')
ax.legend(fontsize=8,ncol=2)
xx=[100*r['missing'] for r in fore]
bx.fill_between(xx,[r['q05'] for r in fore],[r['q95'] for r in fore],color=blue,alpha=.2)
bx.plot(xx,[r['mean'] for r in fore],marker='o',color=blue,label='Four turns')
bx.axhline(.75,ls='--',color=orange,label='Registered level')
bx.set(xlabel='Missing records (%)',ylabel='Lower confidence limit')
bx.legend(fontsize=8)
finish(fig,name)
