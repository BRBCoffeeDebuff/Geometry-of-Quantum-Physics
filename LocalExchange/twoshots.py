"""Raw two-arm reports and a rank bound. No electric transfer law is used for the score."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from math import sqrt,pi,comb
rng=np.random.default_rng(69026)
t=(1+sqrt(5))/2
ico=np.array([np.roll([0.,a,b*t],k) for a in [-1,1] for b in [-1,1] for k in range(3)])/sqrt(1+t*t)
def spin(z,t):
    x=(1-z)/2
    return np.array([sqrt(comb(4,k))*(1-x)**((4-k)/2)*x**(k/2)*np.exp(1j*k*t) for k in range(5)]).T

u=spin(ico[:,2],np.arctan2(ico[:,1],ico[:,0]))
assert np.linalg.norm(u.T@u.conj()/12-np.eye(5)/5)<1e-9
f=sqrt(.8)*u
four=sqrt(.8/4)*np.exp(2j*pi*np.arange(12)[:,None]*np.arange(4)/12)
two=u[:,[0,-1]]
two*=sqrt(.8)/np.linalg.norm(two,axis=1)[:,None]
one=np.full((12,1),sqrt(.8))
def probs(f,g,z):
    z=np.asarray(z)
    a=np.sum(abs(f+z*g)**2,axis=-1)/4
    b=np.sum(abs(f-z*g)**2,axis=-1)/4
    assert min((1-a-b).ravel())>-1e-9
    return np.stack([a,b,1-a-b],axis=-1)
def evaluate(f,g,broken=False):
    D=probs(f,g,1.)@np.array([1.,-1.,0.])
    means=[]
    for z in (1.,1j):
        pos=probs(f[:,None,:],g[None,:,:],z)
        other=probs(f[:,None,:],g[None,:,:],z*(1j if broken else 1))
        y=np.einsum('ija,ijb,a,b->ij',pos,other,[1,-1,0],[1,-1,0])
        means.append(y.mean())
    K=f.conj()@g.T/len(f)
    d=D.mean()
    m=sum(means)
    s=d/6-5*m/12
    if not broken:
        assert abs(d-np.trace(K).real)<1e-9
        assert abs(m-np.sum(np.linalg.svd(K,compute_uv=False)**2))<1e-9
        assert d*d<=np.linalg.matrix_rank(K,tol=1e-9)*m+1e-9
    return dict(first=d,square=m,rank=np.linalg.matrix_rank(K,tol=1e-9),
                lower=d*d/m if m>1e-12 and not broken else 'undefined',score=s)
data=[]
for label,a,b,c in [('five',f,f,False),('four',four,four,False),('two',two,two,False),
                    ('unequal',f,.72*f,False),('rotated',f,np.roll(f,1,axis=1),False),
                    ('one',one,one,False),('phase jump',one,one,True)]:
    data.append(dict(case=label,**evaluate(a,b,c)))
assert abs(data[0]['score']-.08)<1e-9 and abs(data[1]['score']-1/15)<1e-9
assert data[-1]['score']>.08
save('twoshots-data',data)
rand=[]
for dim in (1,2,4,5,10):
    vals=[]
    for _ in range(150):
        def random():
            B=rng.normal(size=(12,dim))+1j*rng.normal(size=(12,dim))
            return B/np.linalg.norm(B,axis=1)[:,None]*rng.random((12,1))
        a,b=random(),random()
        r=evaluate(a,b)
        vals.append(dim*r['square']-r['first']**2)
    rand.append(dict(dim=dim,count=len(vals),minimum_margin=min(vals)))
save('twoshots-checks',rand)
# Individual launches including absence, two independent directions per pair.
def report(p):
    r=rng.random(len(p))
    return np.where(r<p[:,0],1,np.where(r<p[:,0]+p[:,1],-1,0))
def sphere(N):
    return sqrt(.8)*spin(rng.uniform(-1,1,N),rng.uniform(0,2*pi,N))
sim=[]
for key,A,target in [('sphere',None,.08),('icosahedron',f,.08),('four',four,1/15)]:
    draws=[]
    for i in range(50):
        N=10000
        def pick():
            return sphere(N) if A is None else A[rng.integers(len(A),size=N)]
        a,b=pick(),pick()
        direct=rng.random(N)<1/6
        phase=np.where(rng.random((N,1))<.5,1.,1j)
        both=probs(a,b,phase)
        y=np.where(direct,report(probs(a,a,1.)),-report(both)*report(both))
        draws.extend(np.where(y==0,rng.choice([-1,1],N),y))
    se=np.std(draws,ddof=1)/sqrt(len(draws))
    assert abs(np.mean(draws)-target)<5*se
    sim.append(dict(case=key,blocks=len(draws),score=np.mean(draws),se=se,target=target))
save('twoshots-sample',sim)
trials=[]
for name,r in [('null',(1+1/15+.001)/2),('alternative',(1+.08-.001)/2)]:
    N=500000
    risk=binom.sf(268333,N,r) if name=='null' else binom.cdf(268333,N,r)
    assert risk<.001
    x=rng.binomial(N,r,50000)
    se=sqrt(r*(1-r)/N/len(x))
    assert abs(np.mean(x)/N-r)<5*se
    trials.append(dict(case=name,N=N,cut=268334,risk=risk,rate=r,batches=len(x),mean=x.mean()/N,se=se,
                       reject=np.mean(x>=268334)))
save('twoshots-trials',trials)
fig,(a,b)=figure('twoshots','Repeat the fringe to bound the space it occupies',(10.3,3.95))
x=np.linspace(0,1,300)
a.fill_between(x,0,x*x/4,color=orange,alpha=.13)
a.plot(x,x*x/4,color=orange,label='four-mode boundary')
a.plot(x,.4*x-.16,'--',color=gray,label='fixed score test')
a.scatter([.8,.8],[.16,.128],color=[orange,blue],zorder=4)
a.text(.65,.173,'four',fontsize=9)
a.text(.82,.11,'five',fontsize=9)
a.set(xlabel='mean same-direction difference',ylabel='mean squared cross overlap',ylim=(-.005,.28))
a.legend(loc='upper left',fontsize=9)
y=np.linspace(266000,271000,400).astype(int)
for r,c in zip(trials,[orange,blue]):
    b.plot(y/1000,binom.pmf(y,500000,r['rate']),color=c,label='four modes' if c==orange else 'five modes')
b.axvline(268.334,ls='--',color=gray)
b.set(xlabel='positive signs (thousands)',ylabel='probability per count',yticks=[])
b.legend(fontsize=9,loc='upper left')
finish(fig,'twoshots')
