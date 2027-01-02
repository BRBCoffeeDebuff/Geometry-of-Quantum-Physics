"""Capacity behind one reading, separate optical and full access, joint event tests."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
from scipy.optimize import brentq

rng=np.random.default_rng(613912)
w=.25
def roots(n,p,d):
    if p<d: raise ValueError("reference violates order")
    if d==0: return 0,n*p
    if d==p: return d,d
    def score(x):
        b=(n-x)/(n-1)
        return n*x*x*b**n-(d/p)**(n+1)*(b+(n-1)*x)
    return p*brentq(score,0,1),p*brentq(score,1,n)

def trial(testL):
    # Use a joint multinomial, retaining both the click rate and its subset.
    n=40000
    f=rng.binomial(n,.5,20000)/n
    l,a,no=rng.multinomial(n,[testL,.125-testL,.875],20000).T/n
    d=w*np.maximum(0,f-.012)
    p=l+a+.012
    # Would the true minimum eigenvalue have to exceed 4 times the leakage?
    x=4*(l+.012)
    b=(4*p-x)/3
    reject=(d>p)|((x<p)&(4*x*x*b**4<d**5*(b+3*x)))
    assert np.allclose(l+a+no,1.)
    for j in range(40):
        assert reject[j]==(d[j]>p[j] or x[j]<roots(4,p[j],d[j])[0])
    return reject.mean()

def unitary(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]

def positive_root(G):
    eig,U=np.linalg.eigh(G)
    assert eig[0]>-1.e-10
    return (U*np.sqrt(np.maximum(eig,0)))@U.conj().T

def realize(K,n):
    # The no-click branch is kept too. Each block can be decoded separately.
    G=K.conj().T@K
    M=positive_root(np.eye(n)-G)
    T=np.vstack([K,M])
    assert np.linalg.norm(T.conj().T@T-np.eye(n))<1.e-8
    psi=unitary(n)[:,0]
    best=0.
    for B in (K,M):
        U,s,Vh=np.linalg.svd(B,full_matrices=False)
        if len(s)<n or s[-1]<1.e-7:
            continue
        C=(Vh.conj().T*(s[-1]/s))@U.conj().T
        assert np.linalg.norm(C,2)<=1.+1.e-9
        recovered=C@(B@psi)
        assert np.linalg.norm(recovered-s[-1]*psi)<1.e-8
        best+=np.linalg.norm(recovered)**2
    eig=np.linalg.eigvalsh(G)
    assert abs(best-1+eig[-1]-eig[0])<1.e-8
    return best

tests,results,table=[],[],[]
for n in (2,3,4,8):
    I=np.eye(n)
    for k in range(n+1):
        # k absorbed modes. The other n-k are in an orthogonal outgoing field.
        K=np.sqrt(.125)*I
        leak=np.linalg.norm(K[k:])**2/n
        rev=realize(K,n)
        assert abs(leak-.125*(1-k/n))<1.e-12 and abs(rev-1)<1.e-9
        table.append(dict(N=n,accepted=k,click=.125,vacuum=.125-leak,leak=leak,reversal=rev))
    worst=0.
    for i in range(160):
        # Start with an ordered diagonal on indices 0..n, then add a small
        # complex perturbation. Check each shift difference from its definition.
        H=unitary(n+1)
        A=np.diag([.5]+[.16]*n)+(H*rng.uniform(-.02,.02,n+1))@H.conj().T
        for lag in range(1,n+1):
            Z=np.eye(n+1,k=-lag)
            assert np.linalg.eigvalsh(A-w*Z@A@Z.T)[0]>0
        G=A[1:,1:]
        p=np.trace(G).real/n
        lo,hi=roots(n,p,w*A[0,0].real)
        K=unitary(n)@positive_root(G)
        assert realize(K,n)>=1+lo-min(1.,hi)-1.e-8
        k=rng.integers(0,n+1)
        leak=(np.linalg.norm(K[k:])**2/n)
        eig=np.linalg.eigvalsh(G)
        exact=eig[:n-k].sum()/n
        assert leak+1.e-8>=exact and exact+1.e-8>=(1.-k/n)*lo
        alt=np.diag(np.sqrt(eig[::-1]))@np.linalg.eigh(G)[1][:,::-1].conj().T
        worst=max(worst,abs(np.linalg.norm(alt[k:])**2/n-exact))
    assert worst<1.e-8
    tests.append(dict(n=n,ordered_examples=160,max_error=worst))

lo,hi=roots(4,.137,.122)
X=np.array(list(product([-1.,1.],repeat=4)))/2
for label,k in [('outside',0),('three',3),('inside',4),('hidden phase',1)]:
    K=np.eye(4)*np.sqrt(.125)
    if label=='hidden phase':
        K=np.array([[1,1,1,-1.]])*np.sqrt(.125)
    Y=K@X.T
    p=np.mean(np.sum(abs(Y)**2,axis=0))
    leakage=np.mean(np.sum(abs(Y[k:])**2,axis=0))
    rev=realize(K,4)
    assert abs(p-.125)<1.e-12
    if label=='hidden phase':
        assert abs(rev-.5)<1.e-8 and abs(np.linalg.norm(K@X[-1])**2-.125)<1.e-12
    hit=trial(round(leakage,10))
    results.append(dict(model=label,k=k,P=p,L=leakage,exact_reversal=rev,nominal_bound=lo/4,reject=hit))
    print(label,p,leakage,rev,hit)

print("roots",lo,hi,"reversal bound",1+lo-hi,"leakage floor",lo/4)
save("after-click-data",table)
save("after-click-probes",results)
save("after-click-tests",tests)
fig,(a,b)=figure("after-click","What survives behind a single click?",size=(9.7,3.9))
r=np.arange(5)
L=(1-r/4)*.125
a.bar(r,.125-L,color=blue,label="Click and vacuum")
a.bar(r,L,bottom=.125-L,color=orange,label="Click and light")
a.set(xticks=r,xlabel="Accepted directions for click and vacuum",ylabel="Probability per launch",
      title="Same reading, different outgoing light",ylim=(0,.18))
a.legend(fontsize=8,ncol=2,loc='upper center')
e=np.linspace(0,.02,101)
y=np.array([roots(4,.125+v,.125-.25*v)[0]/4 for v in e])
b.plot(e,y,label="Leakage floor, at most three directions",color=blue)
b.plot(e,e,label="Leakage ceiling from zero observed",color=orange)
b.axvline(.012,color=gray,ls='--',lw=1)
b.scatter([.012]*2,[.012,lo/4],color=[orange,blue],s=18)
b.set(xlabel="Allowance per measured rate",ylabel="Click and light per launch",
      title="How accurately must we measure?",ylim=(0,.045))
b.legend(fontsize=8)
finish(fig,"after-click")
