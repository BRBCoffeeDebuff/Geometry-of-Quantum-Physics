"""Separate histograms versus interference of coherent markings."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import null_space
from scipy.stats import binom
from scipy.optimize import linprog
name='samebins'
rng=np.random.default_rng(76010)


def cov(p):
    return np.diag(p)-np.outer(p,p)


def root(C):
    d,V=np.linalg.eigh(C)
    return (V*np.sqrt(np.where(d>1.e-13,d,0.)))@V.T


def bounds(p,q):
    # State-independent range from covariance matrices, in port probabilities.
    s=np.linalg.svd(root(cov(p))@root(cov(q)),compute_uv=False).sum()
    return (1-p@q+np.array([-s,s]))/2


def classical(p,q):
    d=len(p)
    M=np.vstack([np.kron(np.eye(d),np.ones((1,d))),np.tile(np.eye(d),(1,d))])
    c=(1-np.eye(d)).flatten()/2
    z=[linprog(h*c,A_eq=M,b_eq=np.r_[p,q]) for h in [1,-1]]
    assert all(t.success for t in z)
    return np.array([z[0].fun,-z[1].fun])


def frame(p):
    # Rows form a real orthogonal matrix with first row sqrt(p).
    return np.vstack([np.sqrt(p),null_space(np.sqrt(p)[None,:]).T])


def pair(p,q):
    F,G=frame(p),frame(q)
    X=F[1:]*np.sqrt(p)
    Y=G[1:]*np.sqrt(q)
    U,_,V=np.linalg.svd(X@Y.T)
    O=U@V
    return F,G,O


def mark(F):
    # Directly compute projectors and apply them to |0>.
    P=np.einsum('ia,ja->aij',F,F.conj())
    assert np.max(abs(P.sum(0)-np.eye(len(F))))<1.e-10
    assert np.max(abs(P@P-P))<1.e-10
    return P[:,:,0]


def fringe(F,G,O,phase=1):
    R=G.astype(complex)
    R[1:]=O@G[1:]
    # Arm amplitudes, label, system. Apply the output coupler explicitly.
    v=np.stack([mark(F),phase*mark(R)])/np.sqrt(2)
    z=np.einsum('ab,bjk->ajk',np.array([[1,1],[1,-1]])/np.sqrt(2),v)
    return np.sum(abs(z[1])**2)


def inspect(tag,p,q):
    d=len(p)
    lo,hi=bounds(p,q)
    m,M=classical(p,q)
    assert lo<=m+1.e-10 and M<=hi+1.e-10
    F,G,O=pair(p,q)
    a,b=fringe(F,G,O),fringe(F,G,-O)
    assert max(abs(a-lo),abs(b-hi))<1.e-9
    assert lo>=np.sum((p-q)**2)/4-1.e-10 and hi<=1-np.sum((p+q)**2)/4+1.e-10
    vals=[]
    for _ in range(125):
        U,R=np.linalg.qr(rng.normal(size=O.shape)+1j*rng.normal(size=O.shape))
        U=U*(np.diag(R)/abs(np.diag(R)))
        vals.append(fringe(F,G,U))
    assert min(vals)>=lo-1.e-10 and max(vals)<=hi+1.e-10
    return dict(case=tag,d=d,lower=lo,upper=hi,attained_low=a,attained_high=b,
                classic_low=m,classic_high=M,scan_min=min(vals),scan_max=max(vals))


data=[]
for d in [2,3,4,7]:
    u=np.ones(d)/d
    p=u*.27
    p[0]+=.73
    q=np.zeros(d)
    q[0]=1
    for label,x,y in [('uniform',u,u),('peaked',p,p),('disjoint',q,q[::-1]),
                      ('one fixed',q,p),('unequal',p,p[::-1])]:
        data.append(inspect(label,x,y))
    for i in range(20):
        data.append(inspect('random '+str(i),rng.dirichlet(np.ones(d)),rng.dirichlet(np.ones(d))))
save(name+'-data',data)
# Explicit uniform realization, without using the optimizer.
d=3
v=np.ones(d)/np.sqrt(d)
R=2*np.outer(v,v)-np.eye(d)
P=np.array([np.diag(row) for row in np.eye(d)])
Q=R@P@R
p1,p2=P@v,Q@v
table=p1@p2.T
assert np.allclose(table.sum(0),1/3) and np.allclose(table.sum(1),1/3)
save(name+'-matrix',[dict(row=i,column=j,value=table[i,j]) for i,j in np.ndindex(d,d)])
# Compare label-marking unitary to the average of all shared binary phase masks.
masks=2*np.array(list(np.ndindex(2,2,2)))-1
intensity=np.sum(abs(masks@(p1-p2))**2,axis=1)/4
assert abs(intensity.mean()-2/3)<1.e-10
control=[]
for tag,x,y in [('opposite',p1,p2),('identical',p1,p1),('wrong labels',p1,np.roll(p1,1,axis=0)),
                ('hidden unused sector',p1,p1)]:
    for phi in [0.,.1,np.pi/2,np.pi]:
        prob=np.linalg.norm(x-np.exp(1j*phi)*y)**2/4
        control.append(dict(case=tag,phase=phi,port=prob))
# One more dimension with the same visible preparation and conflicting measurements.
A=np.zeros((3,4,4))
A[:,:3,:3]=P
B=A.copy()
A[0,3,3]=B[1,3,3]=1.
assert np.allclose(A@np.r_[v,0.],B@np.r_[v,0.])
assert abs(np.linalg.norm((A-B)@np.eye(4)[3])**2/4-.5)<1.e-10
save(name+'-controls',control)
# Conditioned versus pooled, with known tag reliability.
pool=[]
for p0 in np.linspace(1/3,1,81):
    p=np.array([p0,(1-p0)/2,(1-p0)/2])
    m,M=bounds(p,p)
    assert abs(M-(1-p@p))<1.e-10
    pool.append(dict(tag_accuracy=p0,upper=M,pooled=2/3))
save(name+'-tags',pool)
n=600
crit=int(binom.isf(.001,n,.52))+1
assert binom.sf(crit-1,n,.52)<=.001 and binom.sf(crit-2,n,.52)>.001
trial=[]
for tag,prob in [('aligned',0.),('ordinary different labels',.5),('worst null',.52),
                 ('opposite',2/3),('worst opposed',2/3-.02),('phase failure',1.)]:
    counts=rng.binomial(n,prob,20000)
    trial.append(dict(law=tag,p=prob,n=n,cut=crit,rate=binom.sf(crit-1,n,prob),
                      campaigns=len(counts),rejected=np.sum(counts>=crit)))
save(name+'-trials',trial)
fig,(l,r)=figure(name,'Two meters can agree on every histogram and still act differently',(11.75,4.5))
a=np.arange(3)
l.bar(a-.18,np.sum(abs(p1)**2,axis=1),width=.34,color=blue,label='Clock')
l.bar(a+.18,np.sum(abs(p2)**2,axis=1),width=.34,color=orange,label='Energy')
l.set(xticks=a,xticklabels=['Low','Middle','High'],ylim=(0,.505),
      ylabel='Probability',title='Both instruments give three equally likely answers')
l.legend(ncol=2,loc='upper center',fontsize=9)
r.plot([t['tag_accuracy'] for t in pool],[t['upper'] for t in pool],color=blue,lw=2.4,
       label='Keep the reference')
r.axhline(2/3,color=orange,lw=2,ls='--',label='Ignore the reference')
r.axhline(.5,color=gray,lw=1.6,ls=':',label='Classical label ceiling')
r.set(xlim=(1/3,1),ylim=(-.025,.74),xlabel='Chance that the reference predicts the label',
      xticks=[1/3,.5,.75,1],xticklabels=['1/3','1/2','3/4','1'],
      ylabel='Largest possible dark-port fraction',title='A reliable reference limits hidden disagreement')
r.legend(fontsize=8.5,loc='lower left')
finish(fig,name)
