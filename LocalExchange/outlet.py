"""A stationary source with an extra outlet, and a test with no source model."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from math import sqrt
from functools import reduce
rng=np.random.default_rng(69001)
eps=1e-9
N=18000
cut=8
cap=.0015
bias=.0001
risk=binom.cdf(cut,N,cap-bias)
miss=binom.sf(cut,N,bias)
assert max(risk,miss)<.001
I=np.eye(2)
X=I[::-1]
Z=np.diag([1,-1])
H=(X+Z)/sqrt(2)
def tensor(*L):return reduce(np.kron,L)
def dag(A):return A.conj().T
def power(A):return np.linalg.norm(A)**2
def unit(n,d):return np.linalg.qr(rng.normal(size=(n,d))+1j*rng.normal(size=(n,d)))[0]
def distance(P,Q):return sum(abs(np.linalg.eigvalsh(P-Q)))/2
def pull(V,op,C):
    return np.einsum('agmi,ab,mn,bgnj->ij',V.conj(),op,C,V,optimize=True)
def output(r,V,n):
    d=len(r)
    state=r.reshape(1,d,1,d)
    for t in range(n):
        state=np.einsum('agmi,xiyj,bgnj->xamybn',V,state,V.conj(),optimize=True)
        state=state.reshape(2**(t+1),d,2**(t+1),d)
    return np.trace(state,axis1=1,axis2=3)
def cluster(n):
    mask=np.arange(2**n)
    s=np.array([(-1)**int(j&(j>>1)).bit_count() for j in mask])
    D=mask[:,None]^mask[None,:]
    U=tensor(*[H]*n)
    return U@(np.outer(s,s)*((D&1)==0)*((D>>(n-1))==0)/2**n)@U
def stationary(T):
    k=T.shape[-1]
    channel=np.einsum('gmi,gnj->mnij',T,T.conj()).reshape(k*k,k*k)
    val,L=np.linalg.eig(channel)
    r=L[:,np.argmin(abs(val-1))].reshape(k,k)
    r=r/np.trace(r)
    r=(r+dag(r))/2
    assert min(np.linalg.eigvalsh(r))>0
    return r
def audit(k,g):
    T=unit(k*g,k).reshape(g,k,k)
    sigma=stationary(T)
    L=unit(2*k,2*k)
    V=L@np.stack([np.kron(U,T) for U in [H,H@Z]])@dag(L)/sqrt(2)
    r=L@np.kron(I/2,sigma)@dag(L)
    residual=V@r@V.conj().swapaxes(-1,-2)
    assert np.linalg.norm(residual.sum((0,1))-r)<eps
    S=pull(V,X,np.eye(2*k))
    R=pull(V,Z,S)
    assert np.linalg.norm(pull(V,X,R)-np.eye(2*k))<eps
    v,F=np.linalg.eigh(S)
    F=F[:,v>0]
    B=np.column_stack([F,R@F])
    K=dag(B)@V@B
    W=2*K[0,:,:k,:k]
    rec=max(np.linalg.norm(K[q]-np.kron(U,W)/sqrt(2)) for q,U in enumerate([H,H@Z]))
    err=distance(output(r,V,5),cluster(5))
    assert max(rec,err)<eps
    return rec,err,min(np.linalg.eigvalsh(r))
sources=[]
for k,g in [(1,2),(2,2),(3,2),(2,4)]:
    tests=np.array([audit(k,g) for _ in range(25)])
    sources.append(dict(spectator=k,hidden=g,count=len(tests),max_recovery=max(tests[:,0]),
                   max_train_distance=max(tests[:,1]),smallest_weight=min(tests[:,2])))
save('outlet-data',sources)
# A three-dimensional memory with a transient initial direction.
T=np.zeros((2,2,3,3))
for q,U in enumerate([H,H@Z]):
    T[q,0,:2,:2]=U/sqrt(2)
    T[q,1,:2,2]=U[:,0]/sqrt(2)
assert np.linalg.norm(pull(T,I,np.eye(3))-np.eye(3))<eps
assert np.linalg.norm(pull(T,X,pull(T,Z,pull(T,X,np.eye(3))))-np.eye(3))<eps
def write_route(t):
    V=np.zeros((2,2,2,2))
    for q,U in enumerate([H,H@Z]):
        V[q,0]=U*np.cos(t)/sqrt(2)
        V[q,1]=(-1)**q*U*np.sin(t)/sqrt(2)
    return V
marks=[]
for t in np.linspace(0,np.pi/4,61):
    r=output(I/2,write_route(t),3)
    g=np.trace(r@tensor(X,Z,X)).real
    assert abs(g-np.cos(2*t)**2)<eps
    marks.append(dict(angle=t,mean=g,negative=(1-g)/2))
save('outlet-marks',marks)
# Independent eight-system check with a remote three-dimensional register.
m=8
slots=np.arange(2**m)
U=tensor(*[H]*m)
CZ=np.array([(-1)**int(x&(x>>1)).bit_count() for x in slots])
def good(ends):
    a=ends.reshape(2,2,3)[:,None,:,:]*np.ones((1,64,1,1))/8
    return U@(CZ[:,None]*a.reshape(256,3))
def reduce_to(w,start,size):
    v=w.reshape(2**start,2**size,2**(m-start-size),3)
    v=v.transpose(1,3,0,2).reshape(3*2**size,-1)
    return v@dag(v)
def stabilizer(w,i):
    flip=slots^(1<<(m-1-i))^(1<<(m-3-i))
    sign=1-2*((slots>>(m-2-i))&1)
    return sign[:,None]*w[flip]
def check(w):
    u=w.copy()
    delta=0.
    for j in range(6):
        delta+=power(w-stabilizer(w,j))/4
        u=(u+stabilizer(u,j))/2
    q=power(u)
    assert 1-q<=delta+eps
    u=u/sqrt(q)
    e=dag(u.conj())@u.conj()
    target=np.kron(cluster(4),e)
    assert distance(reduce_to(u,2,4),target)<eps
    d=distance(reduce_to(w,2,4),target)
    assert d<=sqrt(max(0.,1-q))+1e-7
    return delta,1-q,d
checks=[]
for h in (0.,.0003,.005,.02,.2,.9):
    block=[]
    for _ in range(40):
        v=good(unit(12,1))
        # Project a random error into a single negative-sign sector or leave it generic.
        e=unit(768,1).reshape(256,3)
        if _%2==0:e=stabilizer(e,0)-e
        e-=v*np.vdot(v,e)
        w=sqrt(1-h)*v+sqrt(h)*e/np.linalg.norm(e)
        block.append(check(w))
    checks.append(dict(error_power=h,cases=len(block),max_sum=max(x[0] for x in block),
               max_outside=max(x[1] for x in block),max_distance=max(x[2] for x in block)))
save('outlet-checks',checks)
guards=[]
for g in (1,2):
    low=np.zeros((4,3))
    low[0,0]=1
    high=np.zeros((4,3))
    high[2,0]=1
    D=distance(reduce_to(good(low),g,4),reduce_to(good(high),g,4))
    assert abs(D-(2-g))<eps
    guards.append(dict(left_guard=g,trace_distance=D))
save('outlet-guards',guards)
trials=[]
for name,p in [('exact',0.),('false counts',bias),('false certificate boundary',cap-bias),
               ('noisy',.001),('clear leak',.03)]:
    L=30000
    x=rng.binomial(N,p,L)
    se=sqrt(p*(1-p)/(N*L))
    assert abs(x.mean()/N-p)<5*se+eps
    trials.append(dict(case=name,N=N,blocks=L,expected=p,sim=x.mean()/N,se=se,certified=sum(x<=cut),
                   chance=binom.cdf(cut,N,p),false_bound=risk,miss=miss))
save('outlet-trials',trials)
fig,(a,b)=figure('outlet','A hidden record must disturb the interior signs',(10,3.9))
a.plot([r['angle']*180/np.pi for r in marks],[r['negative'] for r in marks],color=orange)
a.set(xlabel="half-angle between private records (degrees)",ylabel="fraction of negative XZX triples",
      xlim=(0,45),ylim=(-.015,.53))
noise=np.linspace(0,.005,200)
for k,c in [(1,green),(4,blue),(12,orange)]:
    b.plot(100*noise,np.sqrt((k+2)*noise),color=c,label=str(k)+' interior')
b.scatter([100*cap],[sqrt(6*cap)],color=blue,s=56,zorder=3)
b.set(xlim=(0,.5),ylim=(0,.32),xlabel="average negative triples (%)",ylabel="trace distance bound")
b.legend(fontsize=8,ncol=3,loc='upper center',columnspacing=.7,handlelength=1.3)
finish(fig,'outlet')
