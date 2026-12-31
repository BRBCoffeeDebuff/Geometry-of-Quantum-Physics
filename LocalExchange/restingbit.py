"""65V. Infer hidden preparation from equilibrium triples and a written bit."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import rel_entr
from scipy.optimize import linprog, minimize_scalar
rng=np.random.default_rng(65022)
a=1/8
theta=8*np.log(6)/7
M=12/7
A=(5-theta*(1-a))/(1-a)**2


def kl(f,g):
    return rel_entr(f,g)+rel_entr(1-f,1-g)


def lower(mu,s2,m):
    if abs(m-mu)<1.e-13:
        return 0.
    v=s2-mu**2
    if v<=1.e-14:
        return np.inf
    if m<mu:
        mu,m=1-mu,1-m
    x=mu-v/(1-mu)
    return kl((m-x)/(1-x),(mu-x)/(1-x))


def triples(pi,P,bits):
    paths=np.einsum('i,ij,jk->ijk',pi,P,P)
    out=np.zeros((2,2,2))
    for i,j,k in np.ndindex(paths.shape):
        out[int(bits[i]!=bits[j]),bits[j],int(bits[k]!=bits[j])]+=paths[i,j,k]
    h=P@bits
    cond=pi[bits==0]/pi[bits==0].sum()
    g=h[bits==0]
    assert abs(paths-paths.transpose(2,1,0)).max()<1.e-10
    f=out[:,0,:]/out[:,0,:].sum()
    assert abs(f[1].sum()-cond@g)<1.e-10
    assert abs(f[1,1]-cond@(g*g))<1.e-10
    return out,f[1].sum(),f[1,1]


P=np.array([[.875,0,.125],[0,0,1.],[3/28,1/7,.75]])
pi=np.array([3/7,1/14,1/2])
bits=np.array([0,0,1])
out,mu,s2=triples(pi,P,bits)
assert abs(mu-.25)<1.e-12 and abs(s2-5/32)<1.e-12
assert np.linalg.eigvals(P).real.min()<0
assert lower(.25,.25**2,.25)==0 and np.isinf(lower(.25,.25**2,.5))
assert abs(lower(.25,.25,.75)-kl(.75,.25))<1.e-12
rows=[]
for m in np.linspace(0,1,161):
    # Build a full reversible three-state chain attaining the prediction.
    lo,hi=(.125,1.) if m>=.25 else (0.,s2/mu)
    t=(mu-lo)/(hi-lo)
    w=(m-lo)/(hi-lo)
    p=np.array([(1-t)/2,t/2,.5])
    R=np.array([[1-lo,0.,lo],[0.,1-hi,hi],[(1-t)*lo,t*hi,1-mu]])
    other,u,z=triples(p,R,bits)
    assert abs(out-other).max()<1.e-10
    mean=np.array([1-w,w,0])@R@bits
    d=lower(u,z,mean)
    assert abs(mean-m)<1.e-10 and abs(d-kl(w,t))<1.e-10
    rows.append(dict(change=m,hidden=d,visible=kl(m,mu),support_low=lo,support_high=hi,
                     rest_high=t,written_high=w))
save('restingbit-data',rows)
# Separate linear optimization on successively finer sets of unknown hazards.
grid=[]
for n in (11,31,101,301,1001):
    h=np.linspace(0,1,n)
    def neg(lam):
        res=linprog(-np.exp(lam*h),A_eq=np.array([np.ones(n),h,h*h]),b_eq=[1,mu,s2],
                    options={'primal_feasibility_tolerance':1.e-10,'dual_feasibility_tolerance':1.e-10})
        assert res.success
        return np.log(-res.fun)-lam*9/16
    res=minimize_scalar(neg,bounds=(0,4),method='bounded',options={'xatol':1.e-9})
    assert res.success
    grid.append(dict(points=n,lambda_opt=res.x,lower_in_grid=-res.fun,
                     true=kl(.5,1/7),error=-res.fun-kl(.5,1/7)))
assert abs(grid[-1]['error'])<1.e-6
save('restingbit-grid',grid)
checks=[]
for i in range(250):
    d=int(rng.integers(4,12))
    W=rng.exponential(size=(d,d))
    W=W+W.T
    W=W/W.sum()
    p=W.sum(axis=1)
    T=W/p[:,None]
    y=np.arange(d)%2
    table,u,z=triples(p,T,y)
    c=p[y==0]/p[y==0].sum()
    w=rng.dirichlet(np.ones(len(c)))
    change=w@T[y==0]@y
    direct=rel_entr(w,c).sum()
    bound=lower(u,z,change)
    assert direct>=bound-1.e-10 and bound>=kl(change,u)-1.e-10
    checks.append(dict(i=i,states=d,mean=u,square=z,change=change,
                       visible=kl(change,u),bound=bound,actual=direct))
save('restingbit-check',checks)

trials=[]
N=2000000
for name,pre,post in [('designed',.5,.5),('thermal',1/7,1/7),
                      ('moderate',.35,.35),('disruptive read',1/7,.5)]:
    m=np.array([1-post,post,0.])@P@bits
    prob,stat=[],[]
    for l,k,r,y in np.ndindex(2,2,2,2):
        q=1+theta*((l+r)/2-a)+A*(l*r-a*(l+r)+a*a)
        stat.append((1-k)*(theta*(y-a)-np.log(M)+1-.25-q/M))
        prob.append(out[l,k,r]*(m if y else 1-m))
    obs=rng.multinomial(N,prob)@stat/N
    trials.append(dict(case=name,before=kl(pre,1/7),after=kl(post,1/7),change=m,
                       expectation=np.dot(prob,stat),observed=obs,reject=int(obs>.026)))
assert [r['reject'] for r in trials]==[1,0,0,1]
save('restingbit-trials',trials)
fig,(ax,bx)=figure('restingbit','What a delayed bit reveals about the state behind it')
for key,col,label in [('hidden',blue,'With three resting reads'),('visible',orange,'With a resting pair')]:
    ax.plot([r['change'] for r in rows],[r[key] for r in rows],color=col,lw=2,label=label)
ax.axvline(.25,c=gray,ls=':',lw=1)
ax.scatter([9/16],[kl(.5,1/7)],c=blue,zorder=4)
ax.set(xlabel='Probability of changing after writing',ylabel='Minimum hidden cost in units of kBT')
ax.legend(fontsize=8)
for key,col,label in [('bound',blue,'With three resting reads'),('visible',orange,'With a resting pair')]:
    bx.scatter([r['actual'] for r in checks],[r[key] for r in checks],s=9,c=col,alpha=.6,label=label)
bx.plot([0,1],[0,1],ls=':',c=gray,label='Equality')
bx.set(xlabel='Actual hidden cost in units of kBT',ylabel='Certified lower bound',xlim=(-.03,1.5),ylim=(-.02,.85))
bx.legend(fontsize=8)
finish(fig,'restingbit')
