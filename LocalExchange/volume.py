"""Subspace response from random signs, a recent reference, and ordered contrasts."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
from math import sqrt,log,exp
from scipy.optimize import brentq
from scipy.stats import binom
rng=np.random.default_rng(611453)
data,tests,forms=[],[],[]
w=.25
def bound(n,P,d):
    if d>P+1.e-12: return -1.
    if d<=0: return n*P
    if d>=P-1.e-14: return P
    # x is fraction of the trace in the largest eigenvalue.
    def gap(x):
        return log(n*x)+(n-1)*log(n*(1-x)/(n-1))-n*log(d/P)
    if gap(1-1.e-14)>0: return n*P
    return n*P*brentq(gap,1/n,1-1.e-14,xtol=1.e-14)

def pivots(G):
    # Solve the minimization over preceding components separately at each step.
    out=[]
    for i in range(len(G)):
        x=np.zeros(len(G),complex)
        x[i]=1
        if i: x[:i]=-np.linalg.solve(G[:i,:i],G[:i,i])
        out.append(np.vdot(x,G@x).real)
    return np.array(out)

def probe(G):
    n=len(G)
    signs=np.array(list(product([-1,1],repeat=n)),float)/sqrt(n)
    readings=np.einsum('ai,ij,aj->a',signs,G,signs).real
    assert abs(readings.mean()-np.trace(G).real/n)<1.e-9
    return readings.mean(),readings[-1]

for n in [2,3,4,8]:
    for r in np.linspace(.01,1,100):
        data.append(dict(n=n,reference_ratio=r,bound_over_mean=bound(n,1,r)))
    # A rank-one increment of a multiple of the identity, with prescribed prefix determinants.
    for beta in [.04,.15,.39]:
        top=.4
        g=(top*beta**(n-1))**(1/n)
        c=((g/beta)**np.arange(n+1)-1)/(top/beta-1)
        v=np.sqrt(np.diff(c))
        G=beta*np.eye(n)+(top-beta)*np.outer(v,v)
        P,H=probe(G)
        assert max(abs(pivots(G)-g))<1.e-9
        b=bound(n,P,g)
        assert abs(b-top)<1.e-9
        tests.append(dict(n=n,model="equal pivots",d=g,P=P,largest=top,upper=b))
    worst=0.
    for _ in range(150):
        R=np.triu((rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))*.12)
        R[np.diag_indices(n)]=rng.uniform(.35,.85,n)
        G=R.conj().T@R
        G/=np.trace(G)
        p=pivots(G)
        assert abs(np.prod(p)-np.linalg.det(G))<1.e-10
        P,H=probe(G)
        d=min(p)
        b=bound(n,P,d)
        l=np.linalg.eigvalsh(G)[-1]
        assert H<=l+1.e-9 and l<=b+1.e-9
        worst=max(worst,l/b)
    print("random",n,worst)
    # Half-line solution with exact shift order for all integer shifts through m.
    m=3*n
    start=np.arange(2*n,3*n)
    V=np.zeros((m,m),complex)
    shape=rng.normal(size=m)+1j*rng.normal(size=m)
    shape/=np.linalg.norm(shape)
    for j in range(m): V[j:,j]=shape[:m-j]
    full=(V@V.conj().T)*(1-w)/m
    for j in range(1,m+1):
        A=full.copy()
        A[j:,j:]-=w*full[:-j,:-j]
        assert np.linalg.eigvalsh(A)[0]>-1.e-9
    d=w*full[0,0].real
    G=full[np.ix_(start,start)]
    P,H=probe(G)
    b=bound(n,P,d)
    assert min(pivots(G))>=d-1.e-9 and np.linalg.eigvalsh(G)[-1]<=b+1.e-9
    tests.append(dict(n=n,model="shift mixture",d=d,P=P,largest=np.linalg.eigvalsh(G)[-1],upper=b))

n=4
for model,sign in [("aligned",np.ones(4)),("opposite",np.array([1,-1,1,-1])),("power",np.ones(4))]:
    v=np.r_[1.,sqrt(w)*sign]/sqrt(1+w*n)
    Q=np.outer(v,v)
    if model=="power": Q=np.diag(Q.diagonal())
    G=Q[1:,1:]
    F=Q[0,0]
    P,H=probe(G)
    d=w*F
    B=bound(n,P,d)
    z=np.array([1,1,1,-3])/sqrt(12)
    x=H-B
    low=bound(n,P+.012,w*(F-.012))
    print(model,"F,P,H",F,P,H,"upper",B,low,"single contrast",z@G@z,.75*d)
    forms.append(dict(model=model,F=F,P=P,H=H,largest=np.linalg.eigvalsh(G)[-1],
                      bound=B,with_error=low,contrast=z@G@z,delayed=.75*d))
    if model=="aligned":
        assert x>.37 and H-.012>low and abs(z@G@z)<1.e-12
    else: assert x<1.e-10
# Independent draws from rates under nominal assumptions. A fixed threshold
# for the inverse comparison avoids solving thousands of root problems.
N=40000
for row in forms:
    f,p,h=rng.binomial(N,[row['F'],row['P'],row['H']],size=(20000,3)).T/N
    d=w*np.maximum(f-.012,0)
    p+=.012
    h-=.012
    impossible=(d>p)|(h>n*p)|((h>p)&(h*((n*p-h)/(n-1))**(n-1)<d**n))
    row['rejection_fraction']=np.mean(impossible)
    print(row['model'],row['rejection_fraction'])
print("failure bound",6*exp(-2*N*.01**2))
save("volume-data",data)
save("volume-tests",tests)
save("volume-probes",forms)
fig,(a,b)=figure("volume","How much can a coherent combination improve the response?",size=(9.95,3.95))
for n,col in zip([2,3,4,8],[green,orange,blue,gray]):
    z=[r for r in data if r['n']==n]
    a.plot([r["reference_ratio"] for r in z],[r["bound_over_mean"] for r in z],color=col,lw=2,label=f"{n} modes")
a.set(xlabel="Delayed reference / random-sign mean",ylabel="Upper bound / random-sign mean",title="Volume lost by cancellation")
a.legend(fontsize=8,ncol=2)
for j,(field,col,tag) in enumerate([('H',blue,'Tested pulse'),('largest',orange,'Best pulse'),('with_error',green,'Order ceiling with errors')]):
    b.bar(np.arange(3)+(j-1)*.245,[v[field] for v in forms],width=.235,color=col,label=tag)
b.set(xticks=[0,1,2],xticklabels=["Aligned","Hidden phase","Powers"],ylim=(0,.75),
      ylabel="Response probability",title="What a single test pulse misses")
b.legend(fontsize=8,loc='upper center')
finish(fig,"volume")
