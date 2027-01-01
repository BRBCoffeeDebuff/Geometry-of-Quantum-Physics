"""Undoing a signed, randomized binary meter. All counts include failed returns."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import roots_legendre
rng=np.random.default_rng(72010)
name='undo'
a=np.exp(-8)
def gram(j):
    return np.exp(-2.*np.subtract.outer(j,j)**2)
def coordinates(j):
    return np.linalg.cholesky(gram(j)).T
# Closed tail integrals by the normalized Hermite recurrence, with finite
# interval Gauss-Legendre integration of the log-gain variable after tilting.
def coeffs(v,m):
    y=1./np.sqrt(1+v)
    first=np.ones_like(y)
    second=y.copy()
    for n in range(1,2*m):
        if n%2:
            yield (np.sqrt(2/np.pi)*np.exp(-y*y/2)*second/np.sqrt(n+1)
                   *(v/(1+v))**((n+1)//2))
        first,second=second,(y*second-np.sqrt(n)*first)/np.sqrt(n+1)
def make(D,m,k):
    t,w=roots_legendre(k)
    z=t*11
    w=w*11*np.exp(-z*z/2)/np.sqrt(2*np.pi)
    j=np.arange(3)
    R=coordinates(j)
    # Off-diagonal block of D/2 from exchange-even to exchange-odd.
    v=np.exp(-2+4*np.arange(D+3)[:,None]+2*z)
    chunks=[]
    for r,c in enumerate(coeffs(v,m),1):
        powers=np.arange(r,D+1)
        overlaps=np.exp(-2.*(powers[:,None]-j)**2)*(c@w)[powers[:,None]+j]
        Q=coordinates(powers)
        chunks.append(np.linalg.solve(Q.T,overlaps)@np.linalg.inv(R)/np.sqrt(2))
    b=np.vstack(chunks)
    n=3+len(b)
    M=np.zeros((n,n))
    M[3:,:3]=b
    M[:3,3:]=b.T
    inputs=np.zeros((n,3))
    inputs[:3]=R
    return M,inputs

def circuit(M,inputs):
    dim=len(M)
    vals,Q=np.linalg.eigh(M)
    assert np.max(abs(vals))<=1.
    C=(Q*np.sqrt((1+vals)/2))@Q.T
    S=(Q*np.sqrt((1-vals)/2))@Q.T
    U=np.block([[C,S],[S,-C]])
    identity=np.eye(2*dim)
    err=np.linalg.norm(U.T@U-identity)
    assert err<1.e-9
    forward=U[:,:dim]@inputs
    rev=U.T@forward
    assert np.linalg.norm(rev[:dim]-inputs)<1.e-9
    forward[dim:]*=-1
    back=U.T@forward
    keep=back[:dim]
    assert np.linalg.norm(keep-M@inputs)<1.e-9
    assert max(abs(np.sum(back*back,axis=0)-1.))<1.e-9
    plus,minus=[np.sum(((keep[:,0]+s*keep[:,2])/2)**2) for s in (1.,-1.)]
    p1=np.sum(keep[:,1]**2)
    expect=plus-minus-a*p1
    assert min(plus,minus,1.-plus-minus,p1,1.-p1)>=0.
    return dict(dimension=dim,unit_error=err,plus=plus,minus=minus,
                p1=p1,accepted=plus+minus,signal=expect,
                normalized=4*expect/a,phase_lost=-a*p1,
                no_flip=float(rev[:,0]@rev[:,2]-a*(rev[:,1]@rev[:,1])))

runs=[]
for D,m,k in [(6,2,48),(6,2,128),(12,2,128),(12,4,128),(12,4,256),
              (16,4,256),(16,7,256),(21,7,512)]:
    M,prep=make(D,m,k)
    runs.append(dict(degree=D,pairs=m,nodes=k,**circuit(M,prep)))
for row in runs[-3:]:
    assert abs(row['normalized']-.07085983295)<1.e-8
    assert abs(row['no_flip'])<1.e-9
save(name+'-data',runs)
# Remove the scale projection. The contrast must vanish for every occupation
# truncation and any finite positive measure with that measure's normalization.
nulls=[]
for prior,v,w in [('gain3',np.array([.4,1.,2.]),np.array([.2,.5,.3])),
                  ('gain5',np.linspace(.2,1.8,5),np.ones(5)/5)]:
    x=np.sqrt(w)[:,None]*v[:,None]**np.arange(3)
    x=x/np.linalg.norm(x,axis=0)
    scale=x[:,0]@x[:,2]
    for m in (2,7,25):
        X=np.vstack([c[:,None]*x/np.sqrt(2) for c in coeffs(v,m)])
        s=X[:,0]@X[:,2]-scale*(X[:,1]@X[:,1])
        assert abs(s)<1.e-12
        nulls.append(dict(law=prior,pairs=m,overlap=scale,signal=s))
# Same lognormal tilting, keeping the complete gain space.
z,w=roots_legendre(512)
z=z*11
w=11*w*np.exp(-z*z/2)/np.sqrt(2*np.pi)
for m in (2,7,25):
    t=np.exp(-2+2*z)
    probs=sum(c*c/2 for c in coeffs(t,m))
    X=np.sqrt(w*probs)[:,None]*t[:,None]**np.arange(3)/np.exp([0.,2.,12.])
    s=X[:,0]@X[:,2]-a*(X[:,1]@X[:,1])
    assert abs(s)<1.e-12
    nulls.append(dict(law='lognormal',pairs=m,overlap=a,signal=s))
save(name+'-nulls',nulls)

r=runs[-1]
threshold=2.9e-6
bias=.5e-6
cap=.0005
pilot=.0006
# A one-sided Bernstein inequality. All runs are independent within each arm.
def logb(N,x,V,d):
    assert x>0.
    return -N*x*x/(2*(V+d*x/3))
V=pilot+a*a/4
trials=[]
risks=[]
for N in (2_000_000,2_000_000_000):
    A,B,C=rng.multinomial(N,[r['plus'],r['minus'],1-r['accepted']])
    Z=rng.binomial(N,r['p1'])
    observed=(A-B-a*Z)/N
    se=np.sqrt((r['accepted']-(r['plus']-r['minus'])**2+a*a*r['p1']*(1-r['p1']))/N)
    assert abs(observed-r['signal'])<5*se+2./N
    for count,p in zip([A,B,Z],[r['plus'],r['minus'],r['p1']]):
        assert abs(count-N*p)<5*np.sqrt(N*p*(1-p))+2.
    trials.append(dict(n=N,plus=A,minus=B,other=C,arm2=Z,arm2_other=N-Z,signal=r['signal'],
                       observed=observed,se=se,accepted=(A+B)/N))
    # Upper acceptance bound for the specified alternative, calibrated separately.
    alt=.0004
    risk=dict(n=N,log_FalseSmall=logb(N,threshold-bias,V,2+a),
              log_FalseHigh=logb(N,pilot-cap,pilot,1.),
              log_MissSignal=logb(N,r['signal']-bias-threshold,V,2+a),
              log_MissCap=logb(N,cap-alt,alt,1.))
    risks.append(risk)
    if N==2_000_000_000:
        assert r['accepted']<alt and max(list(risk.values())[1:])<np.log(.0005)
        assert observed>threshold and (A+B)/N<=cap
save(name+'-trials',trials)
save(name+'-risks',risks)
phase=[]
for f in np.linspace(0.,1.,101):
    phase.append(dict(visibility=f,contrast=f*(r['plus']-r['minus'])-a*r['p1']))
save(name+'-phase',phase)
fig,(ax,bx)=figure(name,'What the inverse meter has to preserve',(11.,4.1))
ax.bar(['Plus','Minus','No return'],[r['plus'],r['minus'],1.-r['accepted']],color=[blue,orange,gray])
ax.set_yscale('log')
ax.set(title='Keep every trial in the interference arm',ylabel='Probability on a log scale')
bx.plot([s['visibility'] for s in phase],[1e6*s['contrast'] for s in phase],color=blue)
bx.axhline(1.e6*threshold,ls='--',color=orange,label='Decision threshold')
bx.axhline(0,color=gray,lw=.8)
bx.set(title='Phase loss can hide the difference',xlabel='Control fringe visibility',ylabel='Mean contrast per million')
bx.legend(fontsize=8)
finish(fig,name)
