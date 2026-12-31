"""The physical accepted subspace excludes an untouched purifier."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import brentq
from functools import lru_cache
rng=np.random.default_rng(613964)
rows,tests,probes=[],[],[]

def realizable(C,pr,n):
    k,cols=C.shape
    r=len(pr)
    assert cols==n*r
    vals,J=np.linalg.eigh(np.eye(cols)-C.conj().T@C)
    assert vals[0]>=-1.e-10
    U=np.vstack([C,(J*np.sqrt(np.maximum(vals,0)))@J.conj().T])
    assert np.linalg.norm(U.conj().T@U-np.eye(cols))<1.e-8
    amps=rng.normal(size=n)+1j*rng.normal(size=n)
    amps/=np.linalg.norm(amps)
    # Mixed density propagation followed by global projection.
    rho=np.kron(np.diag(pr),np.outer(amps,amps.conj()))
    final=U@rho@U.conj().T
    p=np.trace(final[:k,:k]).real
    # Purify the ready state with an untouched r-component system.
    state=np.kron(np.diag(np.sqrt(pr)),amps[:,None])
    final_pure=U@state
    assert np.linalg.norm(final-final_pure@final_pure.conj().T)<1.e-8
    # Effect on the optical input. Vector form after stacking the accepted maps.
    H=np.vstack([np.sqrt(a)*C[:,i*n:(i+1)*n] for i,a in enumerate(pr)])
    assert abs(np.linalg.norm(H@amps)**2-p)<1.e-8
    E=H.conj().T@H
    v=np.linalg.svd(H,compute_uv=False)
    assert v.sum()<=k+1.e-8
    assert np.linalg.matrix_rank(E,tol=1.e-8)<=k*np.count_nonzero(pr)
    return E,v.sum(),p

def flat(n,k,P):
    r=(n+k-1)//k
    C=np.zeros((k,n*r))
    for j in range(n):
        i,a=divmod(j,k)
        C[a,n*i+j]=np.sqrt(P*r)
    return C,np.ones(r)/r

for n in [2,3,4,8,5,6]:
    for k in range(1,n+1):
        r=(n+k-1)//k
        P=1./r**2
        C,pr=flat(n,k,P)
        E,s,p=realizable(C,pr,n)
        assert np.linalg.norm(E-P*np.eye(n))<1.e-8 and abs(P-p)<1.e-8
        if n%k==0: assert abs(s-k)<1.e-8
        rows.append(dict(N=n,physical=k,mixed_rank=r,constructed=P,cap=(k/n)**2,
                         trace_sqrt=s,divisible=int(n%k==0)))
    worst=0.
    for i in range(100):
        r=rng.integers(1,6)
        k=rng.integers(1,n+1)
        pr=rng.dirichlet(np.ones(r))
        if r>1 and i%4==0: pr[0]=0
        pr/=pr.sum()
        H=rng.normal(size=(k,n*r))+1j*rng.normal(size=(k,n*r))
        C=np.linalg.qr(H.conj().T)[0].conj().T
        E,s,p=realizable(C,pr,n)
        worst=max(worst,s/k)
        # Contraction for a single accepting row from a prescribed effect.
        D=np.linalg.qr(H[:1,:n].T@np.ones((1,n))+np.eye(n))[0]
        vals=rng.dirichlet(np.ones(n))*rng.uniform(.1,1)
        R=np.concatenate([np.sqrt(sum(vals)*a)*D[:,j].conj() for j,a in enumerate(vals)])
        e,s,p=realizable(R[None,:],vals/sum(vals),n)
        assert np.linalg.norm(e-(D*vals**2)@D.conj().T)<1.e-8
    # Each ready state can succeed with unit amplitude for one pulse, but
    # mapping them all to the same final state at unit amplitude is invalid.
    B,_=flat(n,1,1./n)
    assert np.linalg.norm(B@B.T-np.eye(1))>.5
    tests.append(dict(N=n,random_trials=100,largest_ratio=worst,
                      impossible_squared_norm=np.linalg.norm(B)**2))
C,pr=flat(4,2,.125)
E,s,p=realizable(C,pr,4)
assert abs(s-4*np.sqrt(.125))<1.e-10

@lru_cache(None)
def witness(f,p):
    d=max(0,f-.012)/4
    t=p+.012
    if not d: return 0.,0.
    if d>t: return np.inf,np.inf
    def boundary(x):
        b=(4*t-x)/3
        return 4*x*x*b**4-d**5*(b+3*x)
    lo=brentq(boundary,0,t) if d<t-1.e-12 else t
    return np.sqrt(d),np.sqrt(lo)

def inference(f,p,L):
    d,s=witness(f,p)
    return max(0,4*(d-(L+.012)/s)) if s else 0.

for label,F,P,L,k in [('pure',.5,.125,0.,4),('mixed',.5,.125,0.,2),
                      ('single',.25,.0625,0.,1),('outside',.5,.125,.125,0),
                      ('fails order',.5,.125,0.,1)]:
    n=40000
    f=rng.binomial(n,F,20000)/n
    l,a,z=rng.multinomial(n,[L,P-L,1-P],20000).T/n
    results=np.array([inference(b,h+c,h) for b,h,c in zip(f,l,a)])
    hit=np.mean(results>1)
    probes.append(dict(model=label,directions=k,F=F,P=P,L=L,lower=inference(F,P,L),reject=hit))
    print(label,inference(F,P,L),hit)

save("mixed-ready-data",rows)
save("mixed-ready-tests",tests)
save("mixed-ready-probes",probes)
fig,(a,b)=figure("mixed-ready","How many states can hide behind the same mark?",size=(10,3.95))
N=np.arange(1,10)
a.plot(N,1/N**2,'o-',color=blue,label="One accepted direction")
a.axhline(.125,color=orange,ls='--',label="One chance in eight")
a.set(xlabel="Independent incident waveforms",ylabel="Largest flat acceptance",xticks=N,
      title="A mixed preparation can help",yscale="log")
a.legend(fontsize=8)
r=[x for x in rows if x['N']==8]
ks=np.arange(1,9)
b.plot(ks,[x['cap'] for x in r],'o-',color=blue,label="Upper bound")
b.plot(ks,[x['constructed'] for x in r],'x--',color=orange,label="Explicit construction",ms=7)
b.fill_between(ks,[x['constructed'] for x in r],[x['cap'] for x in r],color=gray,alpha=.12)
b.set(xlabel="Physical directions for one accepted record",ylabel="Flat acceptance",xticks=ks,
      title="Eight inputs, some gaps remain",ylim=(-.04,1.06))
b.legend(fontsize=8)
finish(fig,"mixed-ready")
