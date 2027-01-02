"""Sharp estimates from mean energies. Direct amplitudes and independent LP."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import permutations,product
from scipy.optimize import linprog

name='firstgap'
rng=np.random.default_rng(76021)
def exchange(n):
    return np.eye(n*n).reshape(n,n,n,n).transpose(1,0,2,3).reshape(n*n,n*n)
def shells(h):
    total=np.add.outer(h,h).ravel()
    return [np.where(total==i)[0] for i in np.unique(total)]
def unit(n):
    v=rng.normal(size=(2,n,n))
    q,r=np.linalg.qr(v[0]+1j*v[1])
    return q*np.sign(r.diagonal().real)
def circuit(h):
    u=np.zeros((len(h)**2,len(h)**2),complex)
    for group in shells(h):
        u[np.ix_(group,group)]=unit(len(group))
    return u
def weights(h):
    e,d=np.unique(h,return_counts=True)
    a=min(h.mean(),(e[0]+e[1])/2)
    k=2*d*(e-a)/len(h)
    k[0]=-sum(k[1:])
    return k
def probe(h,u,sigma):
    n=len(h)
    e=np.unique(h)
    # Sharp preparations, without an initial memory energy measurement
    p=np.empty((n,n,n))
    for i in range(n):
        a=u@np.kron(np.diag(np.eye(n)[i]),sigma)@u.conj().T
        p[i]=a.diagonal().real.reshape(n,n)
    py=p.sum(axis=2)
    pz=p.sum(axis=1)
    mu=np.array([np.mean((py@h)[h==j]) for j in e])
    cost=(pz*np.subtract.outer(h,h)**2).sum()/n
    tails=np.array([pz[:,h>=j].sum()/n-np.mean(h>=j) for j in e[1:]])
    return cost,mu,py,tails

def optimize(h):
    # Enumerate all shell permutations, including every ordered vertex
    n=len(h)
    e=np.unique(h)
    groups=shells(h)
    A,B=[],[]
    for moves in product(*[list(permutations(group)) for group in groups]):
        dest=np.empty(n*n,dtype=int)
        for ix,to in zip(groups,moves):
            dest[ix]=to
        y,z=np.divmod(dest.reshape(n,n),n)
        err=(h[z]-h[:,None])**2
        for j in range(1,n+1):
            mu=np.array([h[y[h==k,:j]].mean() for k in e])
            A.append(mu[1:]-mu[0])
            B.append(err[:,:j].mean())
    k=weights(h)
    for i,objective in enumerate(np.vstack([np.eye(len(k)-1),np.ones(len(k)-1)])):
        lp=linprog(objective,A_ub=-np.array(A),b_ub=-np.array(B),bounds=(None,None))
        assert lp.success and abs(lp.fun-objective@k[1:])<1e-7,(h,k,i,lp.message,lp.fun)
        opt.append(dict(levels=h.tolist(),level=str(e[i+1]) if i<len(k)-1 else "total",constraints=len(B),
                        lp_min=lp.fun,theory=objective@k[1:],max_violation=max(B-np.array(A)@k[1:])))

opt=[]
for spec in [[0,1],[0,1,2],[0,1,3],[0,1,2,3],[1,1,4],[0,2,2],[0,1,3,7]]:
    optimize(np.array(spec))
save(name+'-optimum',opt)
data=[]
for spec in [[0,0,0,10,11],[0,1],[0,1,2],[1,1,2,4],[0,1,1,2],[2,2,5,5,7,9],[0,2,3,5,8],[0,1,2,3,4,5,6]]:
    h=np.array(spec)
    n=len(h)
    for i in range(65):
        s=np.sort(rng.dirichlet(np.ones(n)))[::-1]
        if i%3==1:
            s=np.zeros(n)
            s[0]=1
        if i%3==2:
            s=np.ones(n)/n
        # Random complex mixing inside equal-energy eigenspaces
        v=np.zeros((n,n),complex)
        for j in np.unique(h):
            ix=np.flatnonzero(h==j)
            v[np.ix_(ix,ix)]=unit(len(ix))
        sigma=v@np.diag(s)@v.conj().T
        # Add cross-energy coherence without changing the diagonal blocks
        r=np.sqrt(s)
        idx=[np.flatnonzero(h==j)[0] for j in np.unique(h)]
        b=np.diag(s).astype(complex)
        b[np.ix_(idx,idx)]=np.outer(r[idx],r[idx])
        b=v@b@v.conj().T
        u=circuit(h)
        err,mu,q,t=probe(h,u,b)
        score=weights(h)@mu
        assert np.max(abs(q-probe(h,u,sigma)[2]))<1e-9
        assert max(t)<1e-9 and err<=score+1e-9
        assert abs(weights(3*h+7)@(3*mu+7)-9*score)<1e-9
        data.append(dict(levels=h.tolist(),sample=i,error=err,bound=score,max_tail_change=max(t)))
save(name+'-data',data)

checks=[]
for spec in [[0,1,2],[1,1,2,4],[0,1,1,2],[2,2,5,5,7,9],[0,2,3,5,8],[0,1,2,3,4,5,6]]:
    h=np.array(spec)
    e,idx=np.unique(h,return_index=True)
    n=len(h)
    for j in range(1,len(e)):
        u=exchange(n)
        a,b=idx[j-1:j+1]
        u[[a*n+b,b*n+a]]=u[[b*n+a,a*n+b]]
        s=np.eye(n)/n if j>1 else np.diag(np.eye(n)[0])
        err,mu,q,t=probe(h,u,s)
        assert abs(weights(h)@mu-err)<1e-9 and err>0
        checks.append(dict(levels=h.tolist(),kind=f'sharp {j}',error=err,
                           score=weights(h)@mu,max_tail_change=max(t)))
# Failure of the first proposed formula. The identity already suffices.
h=np.array([1,1,4])
err,mu,_,_=probe(h,np.eye(9),np.eye(3)/3)
assert abs(err-4)<1e-9 and abs(weights(h)@mu-err)<1e-9
for tag,score in [('discarded midpoint rule',mu[1]-mu[0]),('corrected',weights(h)@mu)]:
    checks.append(dict(levels=h.tolist(),kind=tag,error=err,score=score,max_tail_change=0))
# More than one excited level with a low average from ground degeneracy
h=np.array([0,0,0,10,11])
err,mu,_,_=probe(h,np.eye(5*5),np.eye(5)/5)
assert abs(weights(h)@mu-err)<1e-9
checks.append(dict(levels=h.tolist(),kind='low mean',error=err,score=weights(h)@mu,
                   max_tail_change=0))
h=np.arange(3)
u=exchange(3)
u[[5,7]]=u[[7,5]]
for tag,v,s in [('inversion',u,np.diag([0,0,1])),
                ('hidden work',np.kron(np.eye(3),np.eye(3)[::-1])@exchange(3),np.eye(3)/3)]:
    err,mu,q,t=probe(h,v,s)
    assert err>weights(h)@mu+1e-9
    checks.append(dict(levels=h.tolist(),kind=tag,error=err,score=weights(h)@mu,
                       max_tail_change=max(t)))
save(name+'-controls',checks)
h=np.array([0,1,2,4])
n=len(h)
p=np.array([.4,.3,.2,.1])
k=weights(h)
N=50000
rad=np.ptp(h)*np.sqrt((k@k)*np.log(1000)/(2*N))
cut=.30-.01-rad
rows=[]
for r in [.005,.05,1]:
    u=np.sqrt(1-r)*exchange(n)+1j*np.sqrt(r)*np.eye(n*n)
    err,mu,q,t=probe(h,u,np.diag(p))
    assert np.max(abs(q-((1-r)*p+r*np.eye(n))))<1e-9
    draws=sum(w*(rng.multinomial(N,v,size=20000)@h)/N for w,v in zip(k,q))
    sep=cut-.01-k@mu
    miss=np.exp(-2*N*max(0,sep)**2/(np.ptp(h)**2*(k@k)))
    rows.append(dict(unmoved=r,per_level=N,hidden_error=err,score=k@mu,
                     radius=rad,reject_below=cut,miss_bound=miss,
                     simulated_reject=np.mean(draws+(.01 if r==.005 else -.01)<cut)))
assert rows[0]['miss_bound']<.05
save(name+'-trials',rows)
fig,(a,b)=figure(name,'How much does each returned average tell us?',(10.4,4.05))
a.bar(range(4),k,color=[gray,blue,blue,blue])
a.axhline(0,c=gray,lw=.8)
a.set(xticks=range(4),xticklabels=h,xlabel='Prepared energy',
      ylabel='Weight of the returned average',title='A four-level example')
for x,y in enumerate(k):
    a.text(x,y+(.07 if y>0 else -.12),str(y),ha='center',va='bottom' if y>0 else 'top')
a.set_ylim(-3.42,2.34)
pts=[r for r in data if r['levels']==str([0,1,1,2])]
b.scatter([r['bound'] for r in pts],[r['error'] for r in pts],s=17,c=blue,label='Complex gates')
pts=[r for r in checks if r['levels']==str([0,1,1,2])]
b.scatter([r['score'] for r in pts],[r['error'] for r in pts],s=55,c=orange,label='Sharp examples')
b.plot([0,1.3],[0,1.3],':',c=gray)
b.set(xlabel='Bound from the return',ylabel='Hidden mean squared error',
      title='Two states share the middle energy')
b.legend(loc='upper left',fontsize=9)
finish(fig,name)
