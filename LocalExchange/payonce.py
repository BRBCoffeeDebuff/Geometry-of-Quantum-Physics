"""91W. Collapse a payment schedule after its first positive record."""
from common import np, save, figure, finish, blue, green, orange, gray
from scipy.stats import beta
name='payonce'
rng=np.random.default_rng(91023)


def unitary(d):
    return np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]


def schedule(m,n,zero):
    # Absorb a random portion of the one-excitation memory at each date.
    # Conditional on the first hit, the remaining optical input is vacuum.
    inputs=rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
    inputs/=np.linalg.norm(inputs,axis=0)
    labels=rng.uniform(0,1,m)
    prior=rng.dirichlet(np.ones(m))
    weights=rng.uniform(.1,1,n)
    if zero: weights[1::2]=0
    weights/=weights.sum()
    memory=np.empty((0,m))
    total=np.zeros(m)
    before=after=variance=post=pred=0.
    for i in range(n):
        early=np.vstack([memory,inputs[i]])
        tap=unitary(2*len(early))[:,:len(early)]
        if i==n-1:
            hit=early
        else:
            split=tap@early
            hit,memory=split[:len(early)],split[len(early):]
        # Arbitrary refinement on the captured signal and remaining
        # vacuum modes versus an immediate emulation with local blanks.
        V=unitary(len(hit)+n-i-1)
        late=V@np.vstack([hit,np.zeros((n-i-1,m))])
        now=V[:,:len(hit)]@hit
        assert np.max(abs(late-now))<1e-8
        total+=np.sum(abs(late)**2,axis=0)
        law=abs(late)**2*prior
        prob=law.sum(axis=1)
        amounts=np.zeros((len(late),n))
        amounts[:,i:]=np.sort(rng.random((len(late),n-i)),axis=1)
        w=weights[i:].sum()
        if w:
            mean=amounts@weights/w
        else:
            mean=np.zeros(len(late))
        one=np.zeros_like(amounts)
        one[:,i:]=mean[:,None]
        best=np.zeros_like(amounts)
        conditional=(law@labels)/np.maximum(prob,1e-25)
        best[:,i:]=conditional[:,None]
        def err(x):
            return np.sum(law[:,:,None]*(x[:,None,:]-labels[None,:,None])**2*weights)
        before+=err(amounts)
        after+=err(one)
        post+=err(best)
        variance+=prob@((amounts-one)**2@weights)
        pred+=w*prob@((mean-conditional)**2)
    assert np.max(abs(total-1))<1e-8
    assert max(abs(before-after-variance),abs(after-post-pred))<1e-8
    return dict(m=m,n=n,zero_weight=int(zero),original=before,one=after,
                posterior=post,variance=variance,posterior_improvement=pred,
                residual=before-after-variance)


rows=[dict(sample=j,**schedule(m,n,j%4==0)) for m,n in [(2,2),(2,5),(4,7),(6,11)]
      for j in range(60)]
save(name+'-data',rows)


def ports(q,d):
    # First effect is diag(q,d) in the two possible time slots.
    # A subsequent arbitrary threshold effect can instead realize
    # the two eigenspaces of the output difference.
    X=np.array([[1,1],[1,-1.]])/np.sqrt(2)
    kept=np.diag(np.sqrt([q,d]))@X
    delta=kept@np.diag([1,-1])@kept.T
    optimum=sum(np.maximum(0,np.linalg.eigvalsh(delta)))
    assert abs(optimum-np.sqrt(q*d))<1e-8
    p=abs(X@kept)**2
    assert abs(p[0,0]-p[0,1]-optimum)<1e-8
    return dict(early_hit=q,blank=d,total_plus=sum(p[:,0]),total_minus=sum(p[:,1]),
                top_plus=p[0,0],top_minus=p[0,1],best_extra=optimum,
                gain_at_10pct=.9*optimum,upper=.95*np.sqrt(d))


scan=[ports(q,d) for q in [.25,.75,1] for d in np.linspace(0,1,101)]
save(name+'-dark',scan)
N=50000
rad=np.sqrt(np.log(600)/(2*N))+.002


def experiment(lab,d,loss):
    size=15000
    if lab=='one':
        # Early .1 on a flagged branch, final one or .1.
        r=ports(1.,d)
        pair=[(r[key],r['total_plus']-r[key]) for key in ['top_plus','top_minus']]
        low=.1
    else:
        # A common first excitation, plus an independent later tag.
        pair=[(1.,0.),(0.,1.)]
        low=1/3
    scores=[]
    for index,(full,part) in enumerate(pair):
        p=np.maximum([full,part,1-full-part],0)
        counts=rng.multinomial(N,np.r_[p*(1-loss),loss],size=size)
        scores.append((counts[:,0]+low*counts[:,1]+index*counts[:,-1])/N)
    count=rng.binomial(N,d+(1-d)*loss,size)
    vals,inv=np.unique(count,return_inverse=True)
    b=np.ones(len(vals))
    ok=vals<N
    b[ok]=beta.ppf(1-1/600,vals[ok]+1,N-vals[ok])
    upper=.95*np.sqrt(np.minimum(1,b[inv]+.0001))
    lower=scores[0]-scores[1]-2*rad
    hit=lower>upper
    return dict(case=lab,d=d,loss=loss,N=N,mean_lower=lower.mean(),mean_limit=upper.mean(),
                power=hit.mean(),mc_se=hit.std()/np.sqrt(size))


power=[experiment(lab,d,q) for lab in ['one','two'] for d in [0,.0001,.01,.1]
       for q in [0,.01,.05,.1,.15,.2]]
save(name+'-power',power)
fig,(ax,bx)=figure(name,'Once a payment starts, what can the rest of the wave add?',(11,4.1))
values=np.array([a['original'] for a in rows])
new=np.array([a['one'] for a in rows])
ax.scatter(values,new,color=blue,s=10,alpha=.6)
ax.plot([0,max(values)],[0,max(values)],ls='--',color=gray)
ax.set(xlabel='Original squared error',ylabel='Error with one payment',
       title='A single excitation and a silent blank')
d=np.linspace(0,.6,501)
bx.plot(100*d,.95*np.sqrt(d),color=blue,label='One excitation bound')
bx.plot(100*d,.9*np.sqrt(d),color=green,ls=':',label='Early payment of 0.1')
bx.axhline(2/3,color=orange,ls='--',label='Two-excitation example')
bx.set(xlabel='Blank trials with early payment above 0.05 (%)',
       ylabel='Late contrast across all trials',title='Two time slots, opposite signs')
bx.legend(fontsize=8,loc='lower right')
finish(fig,name)
