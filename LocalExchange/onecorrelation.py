"""Classify the visible factor of a stationary binary isometry by matrix words."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import sqrt,cos,sin,pi,exp
from functools import reduce
rng=np.random.default_rng(68026)
eps=1e-9
N=64
cut=.25
risk=exp(-2*N*.24**2)
assert risk<.001
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
H=(X+Z)/sqrt(2)
I=np.eye(2)
def dag(A):return A.conj().T
def power(A):return np.linalg.norm(A)**2
def unit(n,real=False):
    A=rng.normal(size=(n,n))
    if not real:A=A+1j*rng.normal(size=(n,n))
    return np.linalg.qr(A)[0]
def tens(*a):return reduce(np.kron,a)
def emit(schedule,W):
    m=W[None,:,:]
    for K in schedule:
        m=np.stack([L@m for L in K],axis=1).reshape(-1,*W.shape)
    m=m.reshape(2**len(schedule),-1)
    r=m@dag(m)
    assert abs(np.trace(r)-1)<eps
    return r
def expval(r,*s):return np.trace(r@tens(*s)).real
def words(K,W):
    t=0
    for a,b,c in np.ndindex(2,2,2):
        u=K[c]@K[b]@K[a]
        v=K[1-c]@K[b]@K[1-a]
        t+=power((u-(-1)**b*v)@W)
    return t/4
def recover(K):
    A,B=K*sqrt(2)
    R=dag(A)@B
    S=A@R@dag(A)
    v,U=np.linalg.eigh(R)
    F=U[:,v>0]
    L=np.column_stack([F,S@F])
    k=len(A)//2
    assert L.shape==A.shape
    a,b=dag(L)@A@L,dag(L)@B@L
    W=sqrt(2)*a[:k,:k]
    return max(np.linalg.norm(dag(L)@L-np.eye(2*k)),np.linalg.norm(dag(W)@W-np.eye(k)),
               np.linalg.norm(a-np.kron(H,W)),np.linalg.norm(b-np.kron(H@Z,W)),
               np.linalg.norm((S@R)@(S@R)+np.eye(2*k)))
def bulk(n):
    bits=np.arange(2**n)
    sign=np.array([(-1)**int(x&(x>>1)).bit_count() for x in bits])
    proj=np.outer(sign,sign)/2**n
    delta=bits[:,None]^bits[None,:]
    proj=proj*((delta&1)==0)*((delta>>(n-1))==0)
    U=tens(*[H]*n)
    return U@proj@dag(U)
def make(k,real=False):
    W=unit(k,real)
    L=unit(2*k,real)
    K=L@np.stack([np.kron(A,W) for A in (H,H@Z)])@dag(L)/sqrt(2)
    return K,L
data=[]
for real in (True,False):
    for k in [1,2,3,5]:
        err=[]
        for _ in range(30):
            K,L=make(k,real)
            W=np.eye(2*k)/sqrt(2*k)
            f=unit(2*k,real)@np.diag(np.sqrt(rng.dirichlet(np.ones(2*k))))
            g=emit([K]*3,f)
            assert abs(expval(g,X,Z,X)-1)<eps and words(K,f)<eps
            err.append([recover(K),np.linalg.norm(emit([K]*6,W)-bulk(6))])
        assert np.max(err)<eps
        data.append(dict(field='real' if real else 'complex',spectator=k,n=len(err),
              max_recovery=max(x[0] for x in err),max_train_error=max(x[1] for x in err)))
save('onecorrelation-data',data)
checks=[]
for d in (1,2,3,5,8):
    stats=[]
    for _ in range(150):
        K=unit(2*d)[:,:d].reshape(2,d,d)
        W=np.eye(d)/sqrt(d)
        g=expval(emit([K]*3,W),X,Z,X)
        f=words(K,W)
        assert abs(f-(1-g)/2)<eps
        stats.append([g,np.linalg.norm(dag(K[0])@K[0]-.5*np.eye(d))])
    checks.append(dict(d=d,count=len(stats),max_correlation=max(x[0] for x in stats),
                       max_imbalance=max(x[1] for x in stats)))
save('onecorrelation-general',checks)
K=np.stack([H,H@Z])/sqrt(2)
trivial=np.stack([I,I])/sqrt(2)
flip=K[::-1]
cases=[]
def record(name,schedule,W):
    r=emit(schedule,W)
    a=expval(r,X,Z,X,I)
    b=expval(r,I,X,Z,X)
    cases.append(dict(case=name,d=len(W),first=a,shifted=b,
                  second_error=(1-b)/2,bulk_difference=np.linalg.norm(r-bulk(4))))
record('ideal',[K]*4,I/sqrt(2))
record('reverse routes',[flip]*4,I/sqrt(2))
record('fourth changes',[K]*3+[trivial],I/sqrt(2))
record('polarized mixture',[K]*4,np.diag(np.sqrt([.85,.15])))
bad=np.zeros((2,3,3))
bad[:,:2,:2]=K
bad[0,2,2]=1
for p in (0.,.00001,.01,.2):
    W=np.diag(np.sqrt([(1-p)/2,(1-p)/2,p]))
    record('bad weight %g'%p,[bad]*4,W)
    assert abs(cases[-1]['first']-1+p)<eps
assert abs(cases[2]['shifted'])<eps
save('onecorrelation-controls',cases)
def score(t):
    A=cos(t)*Z+sin(t)*X
    V=np.stack([A,A@Z])/sqrt(2)
    return expval(emit([V]*3,I/sqrt(2)),X,Z,X)
sweep=[]
for n in [9,41,151,500]:
    ang=np.linspace(0,pi/2,n+1)
    means=np.array([score(t) for t in ang])
    sweep.append(dict(intervals=n,maximum=max(means),shortfall=1-max(means)))
save('onecorrelation-grid',sweep)
trials=[]
for tag,p in [('exact',0.),('biased null',.01),('fourth changes',.5),('adverse change',.49)]:
    L=30000
    z=rng.binomial(N,p,L)/N
    se=sqrt(p*(1-p)/(N*L))
    assert abs(z.mean()-p)<5*se+eps
    trials.append(dict(case=tag,N=N,blocks=L,expect=p,observed=z.mean(),se=se,
              rejected=sum(z>cut),cut=cut,risk=risk))
save('onecorrelation-trials',trials)
fig,(a,b)=figure('onecorrelation','One perfect triple fixes a two-dimensional part of the memory',(10.4,3.9))
a.plot(ang*180/pi,means,color=blue)
a.scatter([45],[1],color=orange,zorder=3)
a.set(xlabel='angle between the reflection axis and Z (degrees)',ylabel='first XZX mean',xlim=(0,90),ylim=(-1.1,1.12))
choices=[cases[i] for i in (0,2,3,7)]
xs=np.arange(len(choices))
for i,(key,tag,c) in enumerate([('first','first three',blue),('shifted','next three',orange)]):
    b.bar(xs+(i-.5)*.38,[v[key] for v in choices],width=.38,color=c,label=tag)
b.set(xticks=xs,xticklabels=['fixed','last gate\nchanged','biased\nstart','20% bad\nmodes'],
      ylabel='mean sign product',ylim=(0,1.25))
b.legend(ncol=2,fontsize=8,loc='upper center')
finish(fig,'onecorrelation')
