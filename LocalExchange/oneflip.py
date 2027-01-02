"""Unannounced spin flips, exact finite-volume pushforward and wall counts."""
from common import np,figure,finish,save,green,blue,orange,gray
from scipy.special import gammaln,logsumexp
name='oneflip'
alpha=.01
def exact_graph(n,J,side=False):
    ids=np.arange(1<<n)
    spins=1-2*((ids[:,None]>>np.arange(n))&1)
    if side:
        grid=np.arange(n).reshape((side,side))
        neighbors=np.array([np.roll(grid,i,j).ravel() for i in (1,-1) for j in (0,1)]).T
    else:
        neighbors=(np.arange(n)[:,None]+np.array([-1,1]))%n
    H=-.5*J*(spins[:,neighbors]*spins[:,:,None]).sum(axis=(1,2))
    P=np.exp(-H-logsumexp(-H))
    # Signal distribution without a likelihood calculation.
    dest=ids[:,None]^(1<<np.arange(n))
    Q=P[dest].mean(axis=1)
    address=P[dest[:,0]]
    L=np.exp(-2*J*spins*spins[:,neighbors].sum(axis=2))
    ratio=L.mean(axis=1)
    cov=(L.T-1)@((L-1)*P[:,None])
    err=abs(cov[0,~np.isin(np.arange(n),np.r_[neighbors[0],0])]).max()
    assert max(err,np.max(abs(Q/P-ratio)))<1e-9
    return P,Q/P,address/P,err
def lg(n,r):
    return gammaln(n+1)-gammaln(n-r+1)-gammaln(r+1)
def ring(n,J):
    # Domain wall edge variables, even parity, r circular runs of k walls.
    k,r=np.nonzero(np.arange(n//2+1)[None,:]<=np.minimum(np.arange(0,n+1,2),n-np.arange(0,n+1,2))[:,None])
    k=k*2
    use=(r>0)|(k==0)|(k==n)
    k,r=k[use],r[use]
    log=-2*J*k
    a=r>0
    log[a]+=np.log(n/r[a])+lg(k[a]-1,r[a]-1)+lg(n-k[a]-1,r[a]-1)
    P=np.exp(log-logsumexp(log))
    R=((k-r)*np.exp(4*J)+2*r+(n-k-r)*np.exp(-4*J))/n
    A=P@np.column_stack(((k-r)/n,2*r/n,(n-k-r)/n))
    assert abs(P@R-1)<1e-9
    return P,R,A,np.exp([4*J,0.,-4*J])
def score(P,R):
    order=np.argsort(-R)
    cum=np.cumsum(P[order])
    cut=np.searchsorted(cum,alpha)
    v=R[order[cut]]
    top=R>v
    rate=(P[top]@R[top])+(alpha-sum(P[top]))*v
    return np.sum(P*abs(R-1))/2,rate,np.sum(P*(R-1)**2)
def envelope(n,J,d):
    w=2*J*d
    v=(d+1)*4*np.sinh(w/2)**2/n
    return min(1.,np.sqrt(v)/2),min(1.,alpha*np.exp(w),alpha+np.sqrt(v*alpha*(1-alpha)))
rows=[]
controls=[]
samples=[]
for n in [8,12,16,32,64,128,256,512,1024]:
    for J in (0.,.30,.80):
        P,R,A,H=ring(n,J)
        tv,q,v=score(P,R)
        av,aq,_=score(A,H)
        b,e=envelope(n,J,2)
        assert tv<=b+1e-9 and q<=e+1e-9
        rows.append(dict(type='ring',n=n,J=J,max_work=4*J,tv=tv,bound=b,sens=q,cap=e,
                        known_tv=av,known_sens=aq,var=v))
        if n<=16:
            p,q0,q1,err=exact_graph(n,J)
            z=max(abs(np.array([tv,q,v])-score(p,q0)))
            az=max(abs(np.array([av,aq])-score(p,q1)[:2]))
            assert max(z,az)<1e-9
            controls.append(dict(n=n,J=J,type='ring',nonlocal_cov=err,diff=z,address_err=az))
for side in (3,4):
    n=side**2
    J=np.log1p(np.sqrt(2.))/2
    p,r,a,err=exact_graph(n,J,side)
    tv,q,v=score(p,r)
    av,aq,_=score(p,a)
    b,e=envelope(n,J,4)
    assert tv<=b+1e-9 and q<=e+1e-9
    rows.append(dict(type='square',n=n,J=J,max_work=8*J,tv=tv,bound=b,sens=q,cap=e,
                    known_tv=av,known_sens=aq,var=v))
    controls.append(dict(n=n,J=J,type='square',nonlocal_cov=err,diff='',address_err=''))
save(name+'-data',rows)
save(name+'-checks',controls)
rng=np.random.default_rng(8503)
def decision(w,J):
    # Optimal event for total variation. Count local wall pairs.
    k=w.sum(axis=1)
    a=(w&np.roll(w,1,axis=1)).sum(axis=1)
    return a*np.expm1(4*J)+(w.shape[1]-2*k+a)*np.expm1(-4*J)>1e-10
for J in (.30,.80):
    for n in (64,256,1024):
        P,R,_,_=ring(n,J)
        cut=R>1+1e-10
        pred=P[cut].sum(),P[cut]@R[cut]
        S=[]
        for i in range(42):
            # Independent Bernoulli bonds, reject odd parity exactly.
            w=rng.random((2048,n))<1/(1+np.exp(2*J))
            w=w[w.sum(axis=1)%2==0]
            chosen=rng.integers(0,n,len(w))
            hit=w.copy()
            hit[np.arange(len(w)),chosen]^=True
            hit[np.arange(len(w)),chosen-1]^=True
            S.append(np.column_stack([decision(w,J),decision(hit,J),np.any(hit!=w,axis=1)]))
        a=np.concatenate(S)
        for j,target in enumerate((*pred,1.)):
            sd=np.sqrt(target*(1-target)/len(a))
            obs=a[:,j].mean()
            assert abs(obs-target)<=6*sd+1e-12
            samples.append(dict(n=n,J=J,test=['blank','flip','prior copy'][j],N=len(a),
                        observed=obs,predicted=target,se=sd))
# A pure ready array detects every single flip by checking for a broken bond.
x=np.ones((8,8))
x[np.arange(8),np.arange(8)]=-1
assert np.all(np.any(x!=np.roll(x,1,axis=1),axis=1))
save(name+'-trials',samples)
fig,(a,b)=figure(name,'A single unknown change in a warm array',(10.8,4.05))
for J,col in [(.3,blue),(.8,orange)]:
    data=[r for r in rows if r['type']=='ring' and r['J']==J]
    n=[r['n'] for r in data]
    a.loglog(n,[r['tv'] for r in data],'o-',color=col,label=f'Unknown site, J = {J:g}')
    a.loglog(n,[r['known_tv'] for r in data],'--',color=col,label=f'Known site, J = {J:g}')
    b.semilogx(n,[r['sens'] for r in data],'o-',color=col,label=f'Best, J = {J:g}')
    b.semilogx(n,[r['cap'] for r in data],'--',color=col,label=f'Upper bound, J = {J:g}')
a.set(xlabel='Number of sites on a ring',ylabel='Largest event probability difference',title='An address changes the test')
a.legend(fontsize=8)
b.axhline(.01,ls=':',color=gray)
b.set(xlabel='Number of sites on a ring',ylabel='True positive probability',title='At one false alarm per 100 launches')
b.legend(fontsize=8)
finish(fig,name)
print(max(q['nonlocal_cov'] for q in controls))
