"""Check consistency, determinant probabilities and low dimensional failures."""
import itertools
import numpy as np
from common import save
rng=np.random.default_rng(55721)
rows=[]


def unitary(n):
    Z=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n))
    Q,R=np.linalg.qr(Z)
    return Q*(np.diag(R)/abs(np.diag(R)))


def amplitudes(U,d):
    n=len(U)
    terms=[]
    for perm in itertools.permutations(range(d)):
        parity=sum(perm[i]>perm[j] for i in range(d) for j in range(i+1,d))%2
        terms.append((perm,(-1)**parity))
    x=[]
    probs=[]
    for idx in itertools.combinations(range(n),d):
        amp=sum(sign*np.prod(U[list(idx),list(perm)]) for perm,sign in terms)
        probs.append(abs(amp)**2)
        x.append(np.isin(np.arange(n),idx).astype(float))
    return np.array(x),np.array(probs)


def check(U,d,trial):
    n=len(U)
    X,P=amplitudes(U,d)
    V=U[:,:d]
    K=V@V.conj().T
    p=K.diagonal().real
    err=abs(sum(P)-1)
    for k in range(1,d+1):
        for I in itertools.combinations(range(n),k):
            v=np.prod(X[:,list(I)],axis=1)@P
            err=max(err,abs(v-np.linalg.det(K[np.ix_(I,I)])))
    # Remixes only the complement of the first two axes.
    B=U.copy()
    B[2:]=unitary(n-2)@B[2:]
    Y,Q=amplitudes(B,d)
    defects=[]
    for x,y in itertools.product([0,1],repeat=2):
        u=P[(X[:,0]==x)&(X[:,1]==y)].sum()
        t=Q[(Y[:,0]==x)&(Y[:,1]==y)].sum()
        defects.append(abs(u-t))
    assert max(err,max(defects))<1e-9
    for mix in [0,.43,.97,1]:
        # A classical mixture: fixed powers vs discrete Slater receipts.
        A=np.vstack([X,p])
        probs=np.r_[mix*P,1-mix]
        obs=(A-p).T@(probs[:,None]*(A-p))
        ref=mix*(np.diag(p)-abs(K)**2)
        joint=np.max(abs(obs-ref))
        assert joint<1e-9
        rows.append(dict(case="frame",n=n,d=d,trial=trial,fraction=mix,p=p[0],
                         variance=obs[0,0],second=obs[0,1],off=abs(K[0,1])**2,
                         error=err,untouched=max(defects),cov_error=joint))


for n,d in [(4,1),(4,2),(4,3),(5,3),(6,2),(7,4),(8,5)]:
    for j in range(12):
        U=unitary(n)
        if j==0:
            U=np.eye(n,dtype=complex)
            U[np.ix_([0,d],[0,d])]=[[np.sqrt(.7),np.sqrt(.3)],[-np.sqrt(.3),np.sqrt(.7)]]
        if j==1:
            U=U[::-1]
        check(U,d,j)

# Counterexample in dimension three. Use the one ray with squared projection
# .70 as the calibration so that both a perfectly sharp and a fractional ray
# occur within a single rank-one family.
def fractional(p):
    # A multiple of the distance to a tenth. Works at every tenth.
    return np.abs(p-np.rint(10*p)/10)


def three(p,j):
    h=fractional(p)
    X=list(np.eye(3))
    P=list(p-h/2)
    for k in range(3):
        X.append((1-np.eye(3)[k])/2)
        P.append(h.sum()/2-h[k])
    P=np.array(P)
    X=np.array(X)
    assert min(P)>-1e-12 and abs(P.sum()-1)<1e-12
    err=max(np.max(abs(P@X-p)),np.max(abs(P@(X==.5)-h)))
    assert err<1e-9
    if j<100:
        for k in range(3):
            f=p[k]*(1-p[k])
            rows.append(dict(case="three",n=3,d=1,trial=j,fraction=h[k],p=p[k],
                             variance=f-h[k]/4,second="",off="",error=err,
                             untouched="",cov_error=""))


three(np.array([.7,.15,.15]),0)
three(np.array([1.,0.,0.]),1)
for j,p in enumerate(rng.dirichlet(np.ones(3),size=20000),2):
    three(p,j)
for j,p in enumerate(np.linspace(.01,.99,99)):
    for q in np.linspace(0,1,35):
        t=np.array([p,(1-p)*q,(1-p)*(1-q)])
        three(t,j+20100)

save("onecalibration-data",rows)
print(len(rows),"rows. Worst determinant, completion and covariance errors:")
print(*(max(r[k] for r in rows if r["case"]=="frame") for k in ["error","untouched","cov_error"]))
