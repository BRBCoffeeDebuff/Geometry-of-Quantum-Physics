"""Route records constrained by independent signed exchange readings."""
from itertools import product
from scipy.optimize import minimize_scalar
from common import np,save,figure,finish,blue,green,orange,gray

rng=np.random.default_rng(73014)
name='routecopy'
eps=1e-8
root=lambda x: np.sqrt(np.maximum(x,0))
star=lambda a:a.conj().T
dot=lambda a,b:np.trace(a@b).real
norm1=lambda a:np.linalg.svd(a,compute_uv=False).sum()

def optimize(q,a):
    u,v=q*a,q*(1-a)
    x,y=u-v,2*root(u*v)
    def dual(lam):
        return lam+.5*(q-lam+np.hypot(x-lam,y)).sum()
    ref=min(1.,dual(1.),minimize_scalar(dual,bounds=(0.,1.),method='bounded',
                                       options={'xatol':1e-15}).fun)
    if a.sum()<=1:
        return a.copy(),1.,ref
    def split(lam):
        d=x-lam
        return .5*(1+np.divide(d,np.hypot(d,y),out=-np.ones_like(d),where=(y!=0)|(d!=0)))
    lo,hi=0.,1.
    for _ in range(72):
        mid=.5*(lo+hi)
        if split(mid).sum()>1:
            lo=mid
        else:
            hi=mid
    t=split(hi)
    for i in np.flatnonzero((y==0)&(abs(x-hi)<1e-13)):
        t[i]+=min(1-t[i],max(0.,1-t.sum()))
    assert abs(t.sum()-1)<1e-11
    return t,(root(u*t)+root(v*(1-t)))@(root(u*t)+root(v*(1-t))),ref

def high_tags(q,a,t):
    d=len(q)+1
    I=np.eye(d)
    e=root(np.r_[t,1-t.sum() if a.sum()<1 else 0])
    # Measurement distinguishes coordinate labels, slack is guessed as route 0.
    P=[np.outer(b,b) for b in I[:-1]]
    P[0][-1,-1]=1
    if a.sum()<=1:
        return e,[b[None,:] for b in I[:-1]],P
    B=[(e if z==1 else root(z)*e+root((1-z)/(1-k))*(b-root(k)*e))[None,:]
       for b,k,z in zip(I,t,a)]
    return e,B,P

def low_tags(a):
    return np.array([1.,0.]),[np.diag(root([z,1-z])) for z in a]

def pair(q,e,B):
    # Local state for each sign. All other occupied sites force a local vacuum.
    states=[]
    for sign in (-1,1):
        A=np.vstack([e,sign*root(q)*B])/root(2)
        r=A@star(A)
        r[0,0]+=(1-q)/2
        states.append(r)
    # Tr(SWAP rho tensor sigma) via elementwise contraction
    return np.array([[dot(X,Y) for X in states] for Y in states])
sg=np.array([[1.,-1.],[-1.,1.]])
def record(q,e,B):
    return np.array([.5*np.sum(sg*pair(p,e,b)) for p,b in zip(q,B)])

def two(q,a):
    u,v=q*a,q*(1-a)
    x=root(u.prod())-root(v.prod())
    return (1+root(1-4*max(0.,x)**2))/2

def certificate(q,B,P):
    D=[p*star(b)@b for p,b in zip(q,B)]
    Y=sum(d@r for d,r in zip(D,P))
    # Discrimination dual, checked as matrices for each endpoint.
    err=max(norm1(Y-star(Y)),max(-np.linalg.eigvalsh(.5*(Y+star(Y))-d)[0] for d in D))
    return Y.trace().real,err

def run(q,a,kind,rows):
    q,a=np.asarray(q,float),np.asarray(a,float)
    q,a=q[q>0],a[q>0]
    k=len(q)
    assert abs(q.sum()-1)<eps and np.all((0<=a)&(a<=1))
    u,v=q*a,q*(1-a)
    lo=max(u)+max(v)
    t,hi,ref=optimize(q,a)
    e,B,P=high_tags(q,a,t)
    f,L=low_tags(a)
    R=[np.diag([float(i==u.argmax()),float(i==v.argmax())]) for i in range(k)]
    hit,du=certificate(q,B,P)
    low,dl=certificate(q,L,R)
    err=max(du,dl,abs(hit-hi),abs(low-lo),abs(hi-ref),
            max(abs(record(q,e,B)-u)),max(abs(record(q,f,L)-u)))
    if k==2:
        H=q[0]*star(B[0])@B[0]-q[1]*star(B[1])@B[1]
        err=max(err,abs((1+norm1(H))/2-hi),abs(two(q,a)-hi))
    if np.ptp(q)==0 and np.ptp(a)==0:
        z=a[0]
        prior=1. if z<=1/k else (root((1-z)*(k-1))+root(z))**2/k
        err=max(err,abs(hi-prior))
    assert err<eps and max(q)<=lo+eps and lo<=hi+eps,(kind,err,q,a,t)
    vec=lambda v:' '.join(format(x,'.11g') for x in v)
    rows.append(dict(case=kind,routes=k,q=vec(q),alpha=vec(a),exchange=vec(u/2),lower=lo,
                     best=hi,t=vec(t),reader=hit,dual=ref,error=err))

data,checks,randoms,trials,power=[],[],[],[],[]
q0=np.array([.7,.3])
for z in np.linspace(0,1,101):
    for p in (.5,.7,.9):
        run([p,1-p],[z,z],'binary',data)
    for n in (3,4,8):
        run(np.ones(n)/n,[z]*n,'uniform',data)
for p,z in [(q0,[.98,.98]),([.6,.3,.1],[.95,.70,.40]),([.5,.5,0],[1,1,0]),
            ([.3,.3,.3,.1],[1,1,1,.25]),([.7,.2,.1],[0,0,0]),
            ([.2,.3,.5],[.2,.3,.5]),([.2,.5,.3],[.4,.2,.1])]:
    run(p,z,'held_or_limit',checks)
for n in (2,3,4,8):
    for j in range(60):
        z=rng.random(n)
        if j%3==0:
            z[::2]=1
        if j%5==0:
            z[-1]=0
        run(rng.dirichlet(np.ones(n)),z,'asymmetric',checks)

def unit(d):
    x=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    return np.linalg.qr(x)[0]
for k,d,m in [(2,3,1),(2,6,4),(3,6,3),(4,8,2)]:
    for j in range(35):
        q=rng.dirichlet(np.ones(k))
        e=unit(d)[0]
        B=[rng.normal(size=(m,d))+1j*rng.normal(size=(m,d)) for _ in range(k)]
        B=[unit(m)@b/np.linalg.norm(b) for b in B]
        u=record(q,e,B)
        a=u/q
        D=[p*star(b)@b for p,b in zip(q,B)]
        err=max(abs(u[i]-(e@w@e.conj()).real) for i,w in enumerate(D))
        lo=max(u)+max(q-u)
        _,hi,_=optimize(q,a)
        scores=[]
        for _ in range(12):
            V=unit(d)
            scores.append(sum(dot(v@star(v),w) for v,w in zip(np.array_split(V,k,axis=1),D)))
        test=(1+norm1(D[0]-D[1]))/2 if k==2 else max(max(scores),lo)
        a0,a1=a[:2]
        b,c=root(a0*a1),root((1-a0)*(1-a1))
        coh=norm1(B[0]@star(B[1]))
        assert max(err,lo-test,test-hi,max(scores)-hi,b-c-coh,coh-b-c)<eps
        randoms.append(dict(routes=k,tag_dim=d,internal=m,read_error=err,lower=lo,
                           random=max(scores),certified_or_attained=test,upper=hi,
                           coherence_lo=max(0.,b-c),coherence=coh,coherence_hi=b+c))

def ceiling(p,S,r):
    Q=np.clip(np.array([p,1-p])+r,0.,1.)
    L=np.maximum(0,2*(S-2*r))
    if np.any(L>Q):
        raise ValueError('incompatible occupancy and exchange')
    b=max(0.,root(L.prod())-root((Q-L).prod()))
    return .5*(1+root(1-4*b*b))
def radius(n):
    return np.sqrt(np.log(8/.001)/(2*n))+.002
def experiment(label,e,B,P,shared=False):
    W=np.stack([pair(p,e,b) for p,b in zip(q0,B)])
    if shared:
        # Two launches interact diagonally with the SAME two sign bits.
        # Tracing the bits gives an equal mixture over the four sign pairs.
        W=np.mean([[pair(p,[1.],np.array([[h]])) for p,h in zip(q0,signs)]
                   for signs in product([-1.,1.],repeat=2)],axis=0)
    means=(W*sg).sum((1,2))/4
    G=np.array([[dot(star(b)@b,r) for r in P] for b in B])
    assert max(abs(G.sum(1)-1))<eps
    score=q0@G.diagonal()
    for n in (5000,100000):
        r=radius(n)
        p=rng.binomial(n,q0[0])/n
        S=[]
        for row in W:
            s,t=rng.integers(2,size=(2,n))
            Wdraw=np.where(rng.random(n)<(1+row[s,t])/2,1,-1)
            S.append(np.mean(Wdraw*sg[s,t]))
        S=np.array(S)
        true=rng.choice(2,n,p=q0)
        guess=(rng.random(n)>=G[true,0]).astype(int)
        g=np.mean(true==guess)
        for x,y,var in [(p,.7,.21),(g,score,score*(1-score))]+[
                (s,m,1-m*m) for s,m in zip(S,means)]:
            assert abs(x-y)<=5*root(var/n)+.0001
        lim=ceiling(p,S,r)
        trials.append(dict(case=label,n=n,q=p,S1=S[0],S2=S[1],expected1=means[0],expected2=means[1],
                     reader_true=score,reader=g,lower=g-r,upper=lim,reject=int(g-r>lim)))

a=np.array([.98,.98])
experiment('primary',*high_tags(q0,a,optimize(q0,a)[0]))
experiment('identical',np.ones(1),[np.ones((1,1))]*2,[np.ones((1,1)),np.zeros((1,1))])
signs=np.array(list(product([-1.,1.],repeat=2)))
B=[z[None,:]/2 for z in signs.T]
R=np.outer(B[0],B[0])
for share in (False,True):
    experiment('shared' if share else 'orthogonal',np.ones(4)/2,B,[R,np.eye(4)-R],share)
for n in (500,1000,2000,5000,10000,20000,50000,100000):
    r=radius(n)
    bound=ceiling(.7,q0/2,2*r)
    power.append(dict(n=n,launches=6*n,r=r,limit=bound,perfect_lower=1-2*r,
                      guaranteed_power=.999 if 1-2*r>bound else 0.))
for key,table in zip(('data','checks','random','trials','power'),(data,checks,randoms,trials,power)):
    save(name+'-'+key,table)
fig,(ax,bx)=figure(name,'Can an outside observer tell where the excitation went?',(10.5,4.1))
for p,color in [(.5,green),(.7,blue),(.9,orange)]:
    y=[r['best'] for r in data if r['routes']==2 and float(r['q'].split()[0])==p]
    ax.plot(np.linspace(0,1,len(y)),y,color=color,lw=2.2,label=f'{p:.0%} / {1-p:.0%}')
ax.set(xlabel='Squared overlap with empty tag at each port',ylabel='Largest possible guessing success',ylim=(.45,1.04))
ax.legend(loc='lower left',fontsize=9)
for j,r in enumerate(trials[1::2]):
    bx.scatter(j,r['upper'],s=100,marker='_',color=blue,label='Ceiling from pairs' if j==0 else '')
    bx.scatter(j,r['lower'],s=40,facecolor='none',edgecolor=orange,label='Reader lower limit' if j==0 else '')
bx.set_xticks(range(4),['Primary','Identical','Orthogonal','Shared signs'])
bx.set(ylabel='Success probability',ylim=(.57,1.04),xlim=(-.38,3.45))
bx.legend(ncols=2,loc='lower center',fontsize=8.5)
finish(fig,name)
