"""Mixed replacements. Compare the full dynamics to three independent labels."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import null_space
from scipy.stats import beta,binom
rng=np.random.default_rng(73010)
name='threeblanks'
data,checks,cases,trials,power,work=[],[],[],[],[],[]
def unit(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def draw(n,effect=False):
    V=unit(n)
    r=rng.random(n)
    return (V*(r if effect else r/r.sum()))@V.conj().T
def root(A):
    s,V=np.linalg.eigh(A)
    assert min(s)>-1e-10 and max(s)<=1+1e-10
    return (V*np.sqrt(np.maximum(0,s)))@V.conj().T
def apparatus(G,flip):
    r=len(G)
    m=r*r
    U=np.zeros((r*m,r*m),complex)
    v=root(G).ravel()
    Q=np.column_stack([v,null_space(v.conj()[None,:])])
    for i in (0,1):
        dest=[j*m+i*r+k for j in range(r) for k in range(r)]
        cols=[i*m]+[(i^flip)*m+k for k in range(1,m)]
        U[np.ix_(dest,cols)]=Q
    extra=[i*m+j for i in range(r) for j in range(2*r,m)]
    U[np.ix_(extra,range(2*m,r*m))]=np.eye(len(extra))
    return U,np.eye(m)[0]
def run(U,w,E,T,tag,rows,copy=False,target=None):
    r,m=len(E),len(w)
    assert np.linalg.norm(U@U.conj().T-np.eye(r*m))<1e-9
    # Reference, outgoing system, memory, memory purifier
    psi=U.reshape(r,m,r,m)[:,:,:2,:].transpose(2,0,1,3)*np.sqrt(w/2)
    X=psi.transpose(1,0,2,3).reshape(r,-1)
    G=X@X.conj().T
    if target is not None:
        assert np.linalg.norm(G-target)<1e-9
    p=np.trace(E@G).real
    full=np.trace(T@G@E@G).real
    labels=np.dot(np.diag(T)*np.diag(E),np.diag(G)**2).real
    diagonal=max(np.linalg.norm(A-np.diag(np.diag(A))) for A in (E,T))<1e-10
    if diagonal:
        assert full>=labels-1e-9
    # Route 1, retain environments throughout.
    z=np.einsum('ab,rbmh->ramh',root(E),psi)
    if copy:
        lab=np.eye(2)[np.minimum(1,np.arange(m)//r)]
        z=(z[:,:,:,:,None]*lab[None,None,:,None,:]).reshape(2,r,m,-1)
    D=U.conj().T.reshape(r,m,r,m)
    back=np.einsum('kgcm,cf,ramh->rkgfah',D,root(T),z,optimize=True)
    F=np.linalg.norm(back[0,0]+back[1,1])**2/2
    # Route 2, reduced memory and reference, no spectral decompositions.
    post=np.einsum('ramh,tbnh,ba->rmtn',psi,psi.conj(),E,optimize=True)
    if copy:
        post*= (lab@lab.T)[None,:,None,:]
    Z=np.einsum('kgcm,lgbn,cb,rmtn->rktl',D,D.conj(),T,post,optimize=True).reshape(2*r,2*r)
    bell=np.eye(2,r).ravel()/np.sqrt(2)
    err=max(abs(bell@Z@bell-F),abs(np.trace(Z)-p))
    assert err<1e-9
    if not copy:
        assert F>=full-1e-9
    if tag.startswith('tight'):
        assert abs(F-full/(1+int(copy)))<1e-9
    if tag=='save':
        assert abs(F-p)<1e-9
    rows.append(dict(case=tag,r=r,m=m,g0=G[0,0].real,diag=int(diagonal),
                     overlap=full,label_test=labels,p=p,joint=F,copy=int(copy),err=err))
    return F

E=np.diag([.9,1.])
g=np.array([.85,.15])
for a in np.linspace(.5,1,51):
    G=np.diag([a,1-a])
    for tag,flip,detach in [('tight',1,False),('save',0,False),('tight_copy',1,True)]:
        run(*apparatus(G,flip),E,G,tag,data,detach,G)
for r in [2,3]:
    for j in range(12):
        G=draw(r)
        T=draw(r) if j%2 else np.diag(rng.dirichlet(np.ones(r)))
        H=draw(r,True) if j%2 else np.diag(rng.random(r))
        for flip in (0,1):
            run(*apparatus(G,flip),H,T,'tight' if flip else 'save',checks,False,G)
        m=2+j%3
        run(unit(r*m),rng.dirichlet(np.ones(m)),H,T,'mixed',checks)
    for b in (0.,.1,1.,np.log(17/3),5.):
        x=np.exp(-b*np.arange(r))
        G=np.diag(x/x.sum())
        F=run(*apparatus(G,1),np.eye(r),G,'tight_gibbs',checks,False,G)
        assert abs(F-(x**3).sum()/x.sum()**3)<1e-9
    run(*apparatus(G,1),np.zeros((r,r)),G,'tight_off',checks,False,G)
P=np.ones((2,2))/2
M=np.eye(2)-P
for label,H,T in [('coherent_meter',M,np.eye(2)/2),('coherent_blank',np.eye(2),M),
                  ('hidden_phase',E,np.diag(g))]:
    run(*apparatus(P,1),H,T,label,cases,False,P)
for r in (2,3):
    G=np.eye(r)/r
    run(*apparatus(G,1),np.eye(r),G,'merged_'+str(r),cases,False,G)
G=np.diag(g)
F=run(*apparatus(G,1),E,G,'tight_design',cases,False,G)
run(*apparatus(G,0),E,G,'save',cases,False,G)
copy=run(*apparatus(G,1),E,G,'tight_copied',cases,True,G)
assert abs(F-np.dot(g**3,np.diag(E)))<1e-9
for b in (0.,np.log(17/3),3.):
    for flips in (0,1,2,10,100):
        r=np.array([1.,np.exp(-b)])/(1+np.exp(-b))
        extra=flips*np.dot(r,[b,-b])
        assert abs(extra-flips*b*np.tanh(b/2))<1e-9
        work.append(dict(beta_gap=b,cycles=flips,beta_extra_mean_work=extra,joint=F))
alpha=.0005
def low(k,n):
    return beta.ppf(alpha,k,n+1-k) if k else 0.
def high(k,n):
    return beta.ppf(1-alpha,k+1,n-k) if k<n else 1.
for n in (5000,100000):
    i,j,k=(rng.random((3,n))>=.85).astype(int)
    good=(rng.random(n)<np.diag(E)[i])
    count=np.sum((i==j)&(j==k)&good)
    wrong=np.sum(good)
    assert abs(wrong/n-.915)<5*np.sqrt(.915*.085/n)+.0001
    pred=max(0.,low(count,n)-.003)
    for tag,rate in [('intact',F),('copied',copy)]:
        z=rng.binomial(n,rate)
        for q,p in [(count,F),(z,rate)]:
            assert abs(q/n-p)<5*np.sqrt(p*(1-p)/n)+.0001
        up=min(1.,high(z,n)+.003)
        trials.append(dict(groups=n,case=tag,matches=count,wrong_reuse=wrong,
                       lower=pred,true=rate,observed=z,upper=up,reject=int(up<pred)))
for n in [100,200,500,1000,2000,5000,10000,100000]:
    k=int(binom.ppf(.0005,n,F-.003))
    floor=low(k,n)-.003
    top=int(binom.ppf(alpha,n,floor-.003))-1
    assert high(top,n)+.003<floor
    power.append(dict(n=n,minimum_matches=k,floor=floor,max_joint=top,
                      power_bound=.9995*binom.cdf(top,n,copy+.003)))
for tag,r in [('data',data),('checks',checks),('controls',cases),
              ('trials',trials),('power',power),('cost',work)]:
    save(name+'-'+tag,r)
fig,(ax,bx)=figure(name,'Three independent readings of a mixed blank',(10.8,4.15))
for j,label,c in [(1,'Return can equal acceptance',green),(0,'Lowest guaranteed return',blue),
                  (2,'Detached copy',orange)]:
    t=data[j::3]
    ax.plot([u['g0'] for u in t],[u['joint'] for u in t],color=c,label=label,lw=2)
ax.plot([u['g0'] for u in t],[u['p']/2 for u in t],ls='--',color=gray,label='Classical memory ceiling')
ax.scatter([.85],[F],color=blue,zorder=4)
ax.set(xlabel='Population of the first state',ylabel='Joint probability per launch',ylim=(0,1.05))
ax.legend(loc='upper left',fontsize=8.5,bbox_to_anchor=(0,.87))
bx.bar(np.arange(3),[F,.915,copy],.56,color=[blue,green,orange])
bx.axhline(trials[-1]['lower'],color=blue,ls='--',label='Calibrated minimum')
bx.set_xticks(np.arange(3),['At the bound','Full return\non acceptance','Copied label'])
bx.set(xlabel='Same observed blank populations (85% and 15%)',ylabel='Joint probability per launch',ylim=(0,1.1))
bx.legend(loc='upper left',fontsize=9)
finish(fig,name)
