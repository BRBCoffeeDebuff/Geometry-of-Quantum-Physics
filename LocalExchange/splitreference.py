"""A single reference coincidence conditioned on a signal label, with all trials counted."""
from common import np, save, figure, finish, blue, green, orange, gray
from scipy.stats import binom,beta
from scipy.linalg import expm
name="splitreference"
rng=np.random.default_rng(8321)
N=75000
x=.25
alpha=.20
ref=.90
strong=.48
z=.14
noise=1e-5
theta=.2
c=.28
lam=1.5
eta=.90
logf=np.log([1+theta*(1-c),1-theta*c,1-theta*lam/eta])
threshold=np.log(100.)
ratios=(.25,.10,.5,2/3)


def predictions(x,z,v=strong,y=ref,f=noise,phase=0.,bg=0.):
    # Independent false clicks, attenuation and optional Poisson light
    # reaching the dark detector with mean bg before detector thinning.
    a=x/(1+x)
    def g(h):
        return (1-x)/(1-x*h)
    def joint(q):
        return g(1-q)-(1-f)*g((1-z)*(1-q))
    u=joint(0)
    single=(1-f)*joint(v)-(1-f)**2*joint(y)
    mean=(1+x)/(1-x)*4*a*(1-a)*np.sin(phase/2)**2
    dark=1-(1-f)*np.exp(-eta*bg)/(1+eta*mean)
    return u,single,dark


def interval(n,p):
    if p<=0:
        return np.array([0])
    if p>=1:
        return np.array([n])
    lo=int(binom.ppf(1e-13,n,p))
    hi=int(binom.isf(1.e-13,n,p))
    return np.arange(lo,hi+1)


def power(n,u,m,h):
    # Condition on the tag count and the number of hits in the other setting.
    if u==0 or m==0:
        return 0.,0.
    tags=interval(n,u)
    hits=interval(n,h)
    lh=binom.pmf(hits,n,h)
    lt=binom.pmf(tags,n,u)
    p=m/u
    passed=0.
    for k,w in zip(hits,lh):
        cutoff=np.ceil((threshold-tags*logf[1]-k*logf[2])/(logf[0]-logf[1]))
        passed+=w*(lt@binom.sf(cutoff-1,tags,p))
    return passed,max(0.,1-lh.sum()*lt.sum())


def simulate(n,u,m,h,count=30000):
    tag=rng.binomial(n,u,count)
    success=rng.binomial(tag,m/u if u else 0.)
    hits=rng.binomial(n,h,count)
    logtest=success*logf[0]+(tag-success)*logf[1]+hits*logf[2]
    return np.mean(logtest>=threshold)


def direct(x,z,last):
    # Two independent binomial routings, followed by noisy thresholding.
    j=np.arange(last+1)
    t=(1-x)*x**j
    tag=1-(1-noise)*(1-z)**j
    alone=[]
    for k in j:
        n=np.arange(k+1)
        q=binom.pmf(n,k,strong)
        # If no photon reaches the strong counter, each can reach
        # the weak counter with probability (y-v)/(1-v).
        weak=binom.pmf(n,k,(ref-strong)/(1-strong))
        quiet=q[0]*(1-noise)*(1-weak[0]*(1-noise))
        alone.append(quiet)
    return t@tag,(t*tag)@alone


def ideal(x,z,y):
    a=x/(1+x)
    v=y/(1+np.sqrt(1-a*y))
    r=x/(1-x)
    l=x*(1-z)/(1-x*(1-z))
    g=lambda t:(1-t)/((1+r*t)*(1+l*t))
    return dict(x=x,signal=z,total=y,strong=v,single=g(v)-g(y),weak_tag_limit=z==0)


def testsector(n,a,v=.479,y=.91,fail=1e-5):
    # R photon number k, input state represented before final splitter.
    k=np.arange(n+1)
    q=(1-v)**k-(1-y)**k+2*fail
    sub=np.diag(np.sqrt(k[1:]*(n+1-k[1:])),-1)
    U=expm(np.arcsin(np.sqrt(a))*(sub-sub.T))
    D=np.outer(U[:,0],U[:,0])
    exact=(1-v*a)**n-(1-y*a)**n+2*fail
    val=q@np.diag(D)
    assert abs(exact-val)<1e-9
    mat=np.diag(q)-(c+lam)*np.eye(n+1)+lam*D
    largest=np.linalg.eigvalsh(mat)[-1]
    if v>=.479 and a<=.205:
        assert largest<=1e-9 and val<=.25002+1.e-10
    return dict(total=n,alpha=a,strong=v,combined=y,compressed=val,exact=exact,
                excess=largest)


def random_branch(d,a):
    # A joint label with arbitrary conditional RB, energy unconstrained.
    u=rng.uniform(.01,1)
    p=h=0
    for n,t in enumerate(rng.dirichlet(np.ones(d))):
        k=np.arange(n+1)
        v=rng.normal(size=n+1)+1j*rng.normal(size=n+1)
        v/=np.linalg.norm(v)
        w=np.sqrt(binom.pmf(k,n,a))
        v=w+rng.uniform(0,1)*v
        v/=np.linalg.norm(v)
        p+=t*(abs(v)**2)@((1-strong)**k-(1-ref)**k)
        h+=t*(1-abs(v@w)**2)
    lhs=u*(p-c)
    rhs=lam*u*h
    assert lhs<=rhs+1.e-10
    return dict(maximum=d-1,alpha=a,u=u,conditional=p,lit=h,slack=rhs-lhs)


def naive(n):
    # Separate binomial endpoints for the original square-root inequality.
    u,M,h=predictions(x,z)
    pzero=(1-noise)**2*((1-x)/(1-x*(1-ref))-
                        (1-noise)*(1-x)/(1-x*(1-ref)*(1-z)))
    count=lambda p,sign: int(np.rint(n*p+sign*3*np.sqrt(n*p*(1-p))))
    k=count(u,1)
    m=count(M+pzero,-1)
    j=count(pzero,1)
    upper=lambda k:beta.isf(.0025,k+1,n-k)
    low=beta.ppf(.0025,m,n-m+1)
    U=upper(k)
    gap=low-np.sqrt(U*upper(j))/(1-noise)-2*np.sqrt(U*upper(3)/eta)
    return dict(n=n,tag=k,strong_quiet=m,both=j,dark=3,gap=gap)


rows=[]
for n,q,v,l,f,phase,bg in [
   (N,z,strong,ref,noise,0,0),(N,.05,strong,ref,noise,0,0),
   (N,.9,strong,ref,noise,0,0),(N,0,strong,ref,noise,0,0),
   (N,z,.49,ref,noise,0,0),(N,z,.50,ref,noise,0,0),
   (N,z,strong,.88,noise,0,0),(N,z,strong,ref,noise,.03,0),
   (N,z,strong,ref,noise,.06,0),(N,z,strong,ref,noise,0,.0005),
   (N,z,strong,ref,noise,0,.002),
   (5000,z,strong,ref,noise,0,0),(15000,z,strong,ref,noise,0,0),
   (30000,z,strong,ref,noise,0,0),(50000,z,strong,ref,noise,0,0)]:
    u,m,h=predictions(x,q,v,l,f,phase,bg)
    prob,tail=power(n,u,m,h)
    mc=simulate(n,u,m,h)
    assert tail<1e-9 and abs(mc-prob)<.015
    rows.append(dict(n=n,z=q,strong=v,total=l,noise=f,phase=phase,background=bg,
                     tag=u,weak_only_and_tag=m,conditional=m/u,dark=h,
                     log_mean=n*(m*logf[0]+(u-m)*logf[1]+h*logf[2]),
                     power=prob,omitted=tail,mc=mc))
save(name+'-trials',rows)
save(name+'-data',[ideal(X,q,Y) for X in ratios for q in [0,.005,.05,.14,.9,1.]
                   for Y in [.10,.50,.90,1.]])
# Direct check of the analytic limit at small signal efficiency.
for X in ratios:
    a=X/(1+X)
    v=.9/(1+np.sqrt(1-.9*a))
    for q in [.005,.14,.9]:
        u,m,_=predictions(X,q,v,.9,0.)
        assert abs(m/u-ideal(X,q,.9)['single'])<1.e-10
numerics=[]
for X in ratios:
    for q in [.05,.14,.9]:
        for n in (12,48,128,256):
            u,m=direct(X,q,n)
            aa,bb,_=predictions(X,q)
            err=max(abs(aa-u),abs(bb-m))
            assert n!=256 or err<1.e-8
            numerics.append(dict(x=X,z=q,last=n,tag=u,M=m,error=err))
save(name+'-sums',numerics)
sector=[testsector(n,a) for a in [.05,.1,.20,.205] for n in (0,1,2,4,5,6,7,8,12,30,64,128)]
for v in (.45,.36):
    sector.append(testsector(7,.2,v,.9,0.))
assert sector[-1]['compressed']>c
save(name+'-sectors',sector)
save(name+'-joint',[random_branch(d,a) for d in (4,16,80) for a in (.1,.20,.205)
                    for _ in range(8)])
save(name+'-naive',[naive(n) for n in (30000,75000,100000)])
save(name+'-controls',[dict(label='separable_one',u=.25,m=.25*.42,eps=.25*.8),
                       dict(label='hidden_phase',u=rows[0]['tag'],m=rows[0]['weak_only_and_tag'],eps=0)])
fig,(a,bx)=figure(name,'One coincidence tests whether the two jobs can coexist',(11,4.1))
zz=np.linspace(0,1,240)
for X,col,l in [(.10,green,'0.10'),(.25,blue,'0.25'),(.50,orange,'0.50'),(2/3,gray,'0.67')]:
    a.plot(zz,[ideal(X,q,.9)['single'] for q in zz],color=col,label=l)
a.axhline(.25,c=gray,ls=':')
a.set(xlabel='Signal detector sensitivity',ylabel='Chance of just the weaker counter firing',
      title='Given a signal tag, ideal matched split')
a.legend(fontsize=8,ncol=2,title='Source ratio')
for q,col in [(.05,orange),(.14,blue),(.9,green)]:
    u,m,h=predictions(x,q)
    nvals=np.unique(np.round(np.geomspace(500,100000,48)).astype(int))
    powers=[power(r,u,m,h)[0] for r in nvals]
    bx.semilogx(nvals,powers,c=col,label=str(round(q*100))+'% sensitivity')
bx.axvline(N,c=gray,ls=':')
bx.set(xlabel='Launches per setting',ylabel='Probability of rejection',
       title='Finite test at the fixed 48% and 42% split',ylim=(-.03,1.04))
bx.legend(fontsize=8)
for ax in a,bx:
    ax.grid(alpha=.17)
finish(fig,name)
