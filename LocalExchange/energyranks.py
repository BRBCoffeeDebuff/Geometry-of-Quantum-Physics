"""Can ordinary energy histograms see into a closed memory?"""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import permutations,product
from scipy.optimize import minimize

name='energyranks'
rng=np.random.default_rng(76020)
def shells(h):
    t=np.add.outer(h,h).ravel()
    return [np.flatnonzero(t==i) for i in np.unique(t)]
def exchange(n):
    return np.eye(n*n).reshape(n,n,n,n).transpose(1,0,2,3).reshape(n*n,n*n)
def permutations_of(h):
    groups=shells(h)
    for tup in product(*(list(permutations(group)) for group in groups)):
        a=np.zeros((len(h)**2,len(h)**2))
        for group,order in zip(groups,tup):
            a[list(order),group]=1
        yield a
def random_gate(h):
    a=np.zeros((len(h)**2,len(h)**2),complex)
    for ix in shells(h):
        w=rng.normal(size=(2,len(ix),len(ix)))
        q,r=np.linalg.qr(w[0]+1j*w[1])
        a[np.ix_(ix,ix)]=q*np.sign(r.diagonal().real)
    return a

def populations(h,u,sigma):
    L=len(h)
    H=np.diag(np.add.outer(h,h).ravel())
    assert np.linalg.norm(H@u-u@H)<1e-9
    assert np.linalg.norm(u.conj().T@u-np.eye(L**2))<1e-9
    return np.array([(u@np.kron(np.diag(w),sigma)@u.conj().T).diagonal().real.reshape(L,L)
                     for w in np.eye(L)])

def read(p,h,s):
    L=len(h)
    x=h-h.mean()
    q=p.sum(axis=2)
    g=q@h
    mse=(p.sum(axis=1)*np.subtract.outer(h,h)**2).sum()/L
    cov=2*x@g/L
    rank=np.argsort(np.argsort(-s,kind='stable'),kind='stable')
    width=np.ptp(x*x)
    paid=width*rank@(q.mean(axis=0)-s)
    lip=np.max(abs(np.subtract.outer(rank,rank))/np.maximum(abs(np.subtract.outer(h,h)),1e-15))
    d=width*(rank@(q.mean(axis=0)-q[0])+lip*(g[-1]-g[0]))
    eps=np.max(np.abs(q-q.mean(axis=0)).sum(axis=1))/2
    blind=width*(L-1)*(eps+(g[-1]-g[0])/min(np.diff(h)))
    assert abs(mse-cov)<=paid+1e-9 and paid<=d+1e-9 and paid<=blind+1e-9
    return dict(mse=mse,twice_cov=cov,rank_cost=paid,upper=cov+paid,
                known_order=cov+d,blind=cov+blind,mu0=g[0],mu1=g[1],mu2=g[-1])

k=np.array([-4,1,3])/3
h=np.arange(3)
ex=[]
for i,u in enumerate(permutations_of(h)):
    for j in (1,2,3):
        s=(h<j)/j
        r=read(populations(h,u,np.diag(s)),h,s)
        score=k@[r['mu0'],r['mu1'],r['mu2']]
        assert score>=r['mse']-1e-9
        ex.append(dict(gate=i,occupied=j,score=score,**r))
save(name+'-data',ex)
M=np.array([[r['mu0'],r['mu1'],r['mu2']] for r in ex])
target=np.array([r['mse'] for r in ex])
fit=minimize(lambda a:a@a,k,constraints=[dict(type='eq',fun=lambda a:sum(a)),
    dict(type='ineq',fun=lambda a:M@a-target)])
assert fit.success and np.max(abs(fit.x-k))<1e-8
print('saturating',[(r['gate'],r['occupied'],r['mu0'],r['mu1'],r['mu2'],r['mse'])
   for r in ex if abs(r['score']-r['mse'])<1e-9 and r['mse']>0][:10])
# Keep the full output of the diagnostic permutation test for a reversed prior.
inv=[]
for i,u in enumerate(permutations_of(h)):
    for j in range(3):
        s=np.eye(3)[j]
        r=read(populations(h,u,np.diag(s)),h,s)
        score=k@[r['mu0'],r['mu1'],r['mu2']]
        inv.append(dict(gate=i,initial=j,passive_score=score,**r))
save(name+'-inverted',inv)
print('wrong order failures',sum(r['passive_score']<r['mse']-1e-9 for r in inv))
controls=[]
for h in [np.arange(3),np.arange(4),np.array([0,2,3,5,8])]:
    for i in range(100):
        s=rng.dirichlet(np.ones(len(h)))
        if i%2:
            s=-np.sort(-s)
        v=np.sqrt(s)*np.exp(2j*np.pi*rng.random(len(h)))
        u=random_gate(h)
        p=populations(h,u,np.outer(v,v.conj()))
        assert np.max(abs(p-populations(h,u,np.diag(s))))<1e-9
        r=read(p,h,s)
        if i%2 and len(h)==3:
            assert k@[r['mu0'],r['mu1'],r['mu2']]>=r['mse']-1e-9
        controls.append(dict(case=str(h),sample=i,**r))
save(name+'-controls',controls)
# A memory with unoccupied states at exactly the same energies.
h=np.array([0,0,1,1,2])
v=exchange(5)
for i,j in [(2,15),(12,9)]:
    v[[i,j]]=v[[j,i]]
s=np.diag([.5,0,.5,0,0])
broken=[]
for tag,u in [('swap',exchange(5)),('hidden',v)]:
    p=populations(h,u,s)
    for i in range(5):
        ret=p[i].sum(1)@np.eye(3)[h]
        assert np.max(abs(ret-[.5,.5,0]))<1e-9
        wrong=p[i].sum(0)@(h!=h[i])
        broken.append(dict(case=tag,i=i,energy=h[i],low=ret[0],middle=ret[1],high=ret[2],
                           memory_error=wrong))
assert sum(r['memory_error'] for r in broken)==1
save(name+'-hidden',broken)
N=20000
rad=np.sqrt(2*(k@k)*np.log(1000)/N)
cut=.15-.01-rad
rows=[]
for label,probs in [('exchange',np.tile([.5,1/3,1/6],(3,1))),
                    ('identity',np.eye(3))]:
    vals=sum(a*(rng.multinomial(N,pr,size=20000)@np.arange(3))/N for a,pr in zip(k,probs))
    rows.append(dict(device=label,each=N,radius=rad,reject_below=cut,
                     reject_adverse_shift=np.mean(vals+(.01 if label=='exchange' else -.01)<cut),
                     miss_bound_exchange=np.exp(-N*(cut-.01)**2/(2*k@k))))
save(name+'-trials',rows)
fig,(a,b)=figure(name,'What three returned averages reveal',(10,4.05))
for j,c in zip((1,2,3),(blue,green,orange)):
    pts=[r for r in ex if r['occupied']==j]
    a.scatter([r['score'] for r in pts],[r['mse'] for r in pts],
              c=c,s=43,alpha=.7,label=['Cold','First two','All three'][j-1])
a.plot([0,2.5],[0,2.5],':',c=gray)
a.set(title='All 24 permutations at three preparations',xlabel='Bound from the returned averages',
      ylabel='Mean squared memory error')
a.legend(loc='upper left',fontsize=9)
x=np.arange(3)
b.bar(x-.18,[.5,.5,0],width=.36,color=blue,label='Exchange')
b.bar(x+.18,[.5,.5,0],width=.36,color=orange,label='Unused states')
b.set(xticks=x,xticklabels=['Low','Middle','High'],ylim=(0,.69),ylabel='Probability',
      title='Same returned histogram for every input',xlabel='Returned energy with hidden degeneracy')
b.legend(fontsize=9)
finish(fig,name)
