"""29P. Uneven, repeated records, a graph limit and concentration of fringes."""
from fractions import Fraction
from itertools import combinations
from math import ceil,log,sqrt
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from common import save
from independent import links,f
from witness import single
from null_cost import gate

SEED,TOL=2912161,1.e-8
SIZES=(3,4,5,6,7,8,16,32,64,128,256)
KSET=(2,3,4,8,16,32,64,128,256,512,1024,4096,65536)


def g(z,k):
    return np.sqrt(np.maximum(0.,-np.expm1(2*np.log(z)/k))) if z>0 else 1.


def clock_limit(n,C,k):
    if C==0:
        return n,1.,1.,1.
    s=min(n-1,ceil(n*C))
    b=(n-s)/n
    tau=(n*C-(s-1))/(n-s+1)
    return n-s,b,b+s*g(tau,k)/n,tau


def pair_table(n,s,a,k):
    assert 0<=s<=n//2
    p=(1+g(a,k))/2
    A=np.eye(n)
    for i in range(0,2*s,2):
        A[i:i+2,i:i+2]=[[p,1-p],[1-p,p]]
    return A


def grouped(n,s):
    label=np.arange(n)
    label[:s+1]=0
    return np.eye(n)[label]


def stats(A,k):
    # Row i is the probability distribution of one reader on input i.
    rho=np.sqrt(A)
    gram=rho@rho.T
    v=np.minimum(gram[np.arange(len(A)),np.arange(len(A))-1],1.)
    assert abs(np.mean(A.diagonal())-np.trace(A)/len(A))<TOL
    assert np.max(abs(v-np.roll(links(rho),1)))<TOL
    return np.mean(A.diagonal()),np.mean(v**k)


def counter():
    rows=[]
    for n in SIZES:
        X=single(n,(1-n**(-1/3))/2)
        P,C=stats(X**2,3)
        Q,Y=stats(grouped(n,1),3)
        assert abs(P-f(n,n**(-1/3)))<TOL and abs(C-Y)<TOL
        rows.append(dict(n=n,k=3,contrast=C,translation=P,one_pair=Q,gain=Q-P))
    x=Fraction(1,2)
    bound=(x+Fraction(1,4))*(1/x+1/(x+1)+2/(x+Fraction(1,2))
                +2*(2*x+1)/(x*x+x+Fraction(1,8)))/8
    assert bound==Fraction(97,112)<Fraction(7,8)
    save("many-counter",rows)


def curves():
    rows,sharp=[],[]
    for n in (4,8,16,32):
        for s in range(n+1):
            C=s/n
            for k in KSET:
                groups,b,cap,tau=clock_limit(n,C,k)
                A=grouped(n,n-groups)
                P,V=stats(A,k)
                assert abs(P-b)<TOL and V>=C-TOL
                fixed=f(n,C**(1/k))
                assert fixed<=cap+TOL
                rows.append(dict(n=n,need=C,k=k,groups=groups,threshold=tau,limit=b,
                                 achieved_contrast=V,upper=cap,homogeneous=fixed))
        for s in sorted({1,n//4,n//2}):
            for deficit in (0.,.25):
                a=1-deficit/s
                C=s*a/n
                for k in KSET:
                    P,V=stats(pair_table(n,s,a,k),k)
                    assert abs(V-C)<TOL
                    t=(1-1/(s+1)**2)**(k/2)
                    q=a-(n-s)*t/s
                    refined=1-s/n+s/n*g(q,k) if 1-deficit-(n-s)*t>=.67 and k>=3 else ""
                    base,cap=clock_limit(n,C,k)[1:3]
                    assert P>=base-TOL and P<=cap+TOL
                    if refined!="":
                        assert refined>=P-TOL
                    sharp.append(dict(n=n,need=C,k=k,s=s,a=a,limit=base,construction=P,
                                      upper=cap,refined=refined,scaled=(P-base)*sqrt(k),
                                      predicted=s/n*sqrt(-2*log(a))))
    save("many-data",rows)
    save("many-sharp",sharp)


def partitions(n):
    def extend(prefix):
        if len(prefix)==n:
            yield np.array(prefix)
        else:
            for a in range(max(prefix)+2):
                yield from extend(prefix+[a])
    yield from extend([0])


def graph_tests():
    # Calculate the best inside weights by two independent combinatorial methods.
    rng=np.random.default_rng(SEED)
    rows=[]
    for n in (4,5,6,7):
        for case in ("ring","line","uneven","split"):
            edges=[(i,i+1) for i in range(n-1)]
            if case!="line":
                edges.append((0,n-1))
            if case=="split":
                edges=[(i,j) for i,j in edges if (i<n//2)==(j<n//2)]
            if case=="uneven":
                edges.extend([(0,2),(1,3)])
            A,B=np.array(edges).T
            weights=rng.integers(1,12,len(edges)) if case=="uneven" else np.ones(len(edges),int)
            mass=weights.sum()
            best=np.zeros(n+1,int)
            for p in partitions(n):
                k=1+p.max()
                best[k]=max(best[k],weights@(p[A]==p[B]))
            second=np.zeros_like(best)
            for m in range(1<<len(edges)):
                pick=(m>>np.arange(len(edges)))&1
                adj=np.zeros((n,n),int)
                adj[A,B]=pick
                count=connected_components(csr_matrix(adj),directed=False,return_labels=False)
                second[count]=max(second[count],weights@pick)
            second=np.maximum.accumulate(second[::-1])[::-1]
            assert np.array_equal(second[1:],best[1:])
            for j in range(n,0,-1):
                rows.append(dict(n=n,case=case,groups=j,mass=mass,inside=best[j],check=second[j],
                                 max_contrast=best[j]/mass,success=j/n))
    save("many-graph",rows)


def stress():
    rng=np.random.default_rng(SEED+1)
    rows=[]
    for n in (4,8,16):
        for k in (3,5,9,25,80):
            for run in range(16):
                Y=rng.random((k,n,n))
                Y+=rng.random((1,n,n))*((run+1)/4)
                Y[:,np.arange(n),np.arange(n)]+=run/20
                Y/=np.linalg.norm(Y,axis=2)[:,:,None]
                A=Y**2
                gams=(Y*np.roll(Y,-1,axis=1)).sum(axis=2).prod(axis=0)
                C=gams.mean()
                P=A.diagonal(axis1=1,axis2=2).mean()
                groups,b,cap,tau=clock_limit(n,C,k)
                high=np.sort(gams)[::-1][:n-groups]
                assert high.min()>=tau-TOL
                direct=(groups+sum(g(z,k) for z in high))/n
                assert P<=direct+TOL and direct<=cap+TOL
                rows.append(dict(n=n,k=k,run=run,contrast=C,score=P,upper=cap,measured=direct))
    save("many-random",rows)


def readout():
    n,k=8,8
    A=pair_table(n,2,1.,k)
    X=single(n,(1-.25**(1/k))/2)
    model=[]
    for name,v in (("pairs",np.sqrt(A)),("uniform",X)):
        gram=(v@v.T)**k
        # Directly propagate an input density on every edge, including phase controls.
        r=[]
        for i in range(n):
            j=(i+1)%n
            out=[]
            for z in (1.,-1.,1j,-1j):
                psi=(np.eye(n)[i]+z*np.eye(n)[j])/sqrt(2)
                rho=gram*np.outer(psi,psi.conj())
                out.append((psi.conj()@rho@psi).real)
            r.append(2*np.mean(out)-1)
        r=np.array(r)
        assert abs(r.mean()-.25)<TOL
        model.append((name,r))
    # Random phase channel: the same interference, no slot information in its phase setting.
    tags=np.argmax(A,axis=1)
    tags[[0,1]]=0
    tags[[2,3]]=2
    signs=np.array([[(-1.)**((i>>j)&1) for j in tags] for i in range(2**n)])
    drift=(signs*np.roll(signs,-1,axis=1)).mean(0)
    assert max(abs(drift-model[0][1]))<TOL
    model.append(("random_phases",drift))
    models=[]
    for name,r in model:
        models.append(dict(device=name,mean=r.mean(),min_edge=r.min(),max_edge=r.max(),
                           same_edge=(1+np.mean(r*r))/2,reshuffled=(1+r.mean()**2)/2))
    fixed=.53125
    # Same random phase pattern in both shots, versus a fresh setting on each shot.
    shared=(1+np.mean((signs*np.roll(signs,-1,axis=1))**2))/2
    models.append(dict(device="shared_phase_drift",mean=.25,min_edge=0.,max_edge=1.,
                       same_edge=shared,reshuffled=""))
    save("many-agreement",models)
    test=gate("concentration",fixed+.002,.625-.002,.01,.95,.002)
    save("many-cost",[test])
    rng=np.random.default_rng(SEED+2)
    trials=[]
    for name,r in model[:2]:
        batches=[]
        for _ in range(100):
            edges=rng.integers(n,size=(100,test["launches"]))
            y=rng.random((2,*edges.shape))<(1+r[edges])/2
            batches.extend((y[0]==y[1]).sum(1))
        y=np.array(batches)
        trials.append(dict(model=name,batches=len(y),blocks=test["launches"],
                           rate=y.mean()/test["launches"],reject=np.mean(y>=test["cutoff"])))
    save("many-trials",trials)


if __name__=="__main__":
    counter()
    curves()
    graph_tests()
    stress()
    readout()
