"""Controlled phase experiment, independent continuous and discrete checks."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from itertools import combinations
rng=np.random.default_rng(69013)
tol=1e-9

def state(m,x,p):
    # Joint pure control and target, one controlled step per index.
    a=np.empty((m,len(p)),complex)
    a[0]=np.sqrt(p/m)
    step=np.diag(np.exp(2j*np.pi*x))
    for i in range(1,m):a[i]=step@a[i-1]
    return a@a.conj().T

def gram(m,x,p):
    k=np.arange(m)
    return sum(t*np.exp(2j*np.pi*z*np.subtract.outer(k,k))/m for z,t in zip(x,p))

def failure(R,d):
    ev=np.linalg.eigvalsh(R)
    assert ev.min()>-tol and abs(ev.sum()-1)<tol
    return max(0.,ev[:-d].sum())

def coverage(x,p,d,w):
    order=np.argsort(x)
    x,p=x[order],p[order]
    n=len(x)
    # Exhaustively try an interval from the leftmost remaining point,
    # or skip it. Compare with all tuples of starts for small controls.
    hi=np.searchsorted(x,x+w,side="right")
    table=np.zeros((d+1,n+1))
    for i in reversed(range(n)):
        table[1:,i]=np.maximum(table[1:,i+1],p[i:hi[i]].sum()+table[:-1,hi[i]])
    if n<10:
        C=(x[:,None]<=x)&(x<=x[:,None]+w)
        best=max(p[C[list(S)].any(0)].sum() for S in combinations(range(n),min(n,d)))
        assert abs(table[-1,0]-best)<tol
    return min(1.,table[-1,0])

def factor(m,w):
    return 1-(1+1/w)/m

def law(m,d,x,p,w):
    A=state(m,x,p)
    assert np.max(np.abs(A-gram(m,x,p)))<tol
    err=failure(A,d)
    miss=1-coverage(x,p,d,w)
    lam=factor(m,w)
    assert x.max()-x.min()<=.5 and lam>0
    assert err+tol>=lam*miss
    return err,miss,lam

checks=[]
for m,d in [(16,1),(32,2),(32,4),(64,2),(64,6)]:
    for name in ['clusters','irregular','two bands']:
        rows=[]
        for _ in range(80):
            n=int(rng.integers(4,22))
            x=rng.random(n)/2
            if name=='clusters':
                x=rng.integers(0,4,n)/8+.01*rng.random(n)
            if name=='two bands':
                x=x*.11+rng.integers(0,2,n)*.4
            rows.append(law(m,d,x,rng.dirichlet(np.full(n,.4)),2/m))
        a,b,L=np.array(rows).T
        checks.append(dict(family=name,M=m,D=d,N=len(rows),worst_slack=min(a-L*b),
                 largest_miss=max(b),largest_ratio=max(b/(a+tol)),allowed=1/L[0]))
save('boundarykicks-checks',checks)
data=[]
grid=np.array([0,4,12,24])/64
for name,x,p in [
    ('grid',grid,[.51,.32,.1,.07]),
    ('off grid',np.array([.015,.087,.248,.292]),[.50,.25,.23,.02]),
    ('almost tied',np.array([.08,.080001,.24,.240001]),[.3,.2,.4,.1]),
    ('degenerate',np.array([.125,.125,.125,.375]),[.11,.13,.36,.40]),
    ('small third',np.array([.1,.25,.43]),[.55,.449,.001])]:
    for d in (1,2,3,4,5):
        r,miss,L=law(64,d,x,np.array(p),1/32)
        if name=='grid': assert abs(r-miss)<tol
        data.append(dict(case=name,D=d,reject=r,missed=miss,upper=min(1,r/L)))
save('boundarykicks-data',data)
# Continuous uniform charge, analytic Fourier integral vs midpoint quadrature.
quad=[]
for m in [16,32,64]:
    k=np.arange(m)
    u=np.subtract.outer(k,k)
    A=np.exp(1j*np.pi*.5*u)*np.sinc(.5*u)/m
    r=failure(A,2)
    last=10
    for n in (128,512,2048):
        t=(np.arange(n)+.5)/(2*n)
        V=np.exp(2j*np.pi*np.outer(k,t))/np.sqrt(m*n)
        err=np.linalg.norm(V@V.conj().T-A,2)
        assert err<last/10
        last=err
        w=2/m
        true=max(0,1-2*w/.5)
        assert r>=factor(m,w)*true-tol
        quad.append(dict(M=m,n=n,matrix_error=err,reject=r,miss=true,limit=min(1,r/factor(m,w))))
save('boundarykicks-uniform',quad)
# Joint charge of high target and reference, or local rotation on target only.
hidden=[]
for a in [.2,.5]:
    p=np.array([(1-a)**2,2*a*(1-a),a*a])
    x=np.arange(3)/8
    for name,y in [('local',x),('compensated',x+(.25-x)),('folded',8*x)]:
        r=failure(state(64,y,p),2)
        expect=a*a if name=='local' else 0.
        assert abs(r-expect)<tol
        hidden.append(dict(case=name,a=a,true_third=a*a,control_reject=r,sign_error=0.))
save('boundarykicks-controls',hidden)
K=40000
trials=[]
for name,r in [('null',.02/(4+1/factor(64,1/32))-.0003),('near ideal',.00075)]:
    n=20000
    bad=binom.cdf(28,n,r) if name=='null' else binom.sf(28,n,r)
    assert bad<.001
    y=rng.binomial(n,r,K)
    se=np.sqrt(r*(1-r)/(K*n))
    assert abs(y.mean()/n-r)<5*se
    trials.append(dict(case=name,N=n,cut=28,error=r,risk=bad,batches=K,
                  simulated=y.mean()/n,se=se,pass_fraction=(y<=28).mean()))
save('boundarykicks-trials',trials)
fig,(a,b)=figure('boundarykicks','What a register of phase rotations can rule out',(10.4,3.9))
for j,(d,co) in enumerate([(1,blue),(2,orange),(3,green)]):
    z=[v for v in data if v["D"]==d]
    a.bar(np.arange(5)+.23*(j-1),[v["reject"] for v in z],.22,color=co,label=f'D = {d}')
a.set(xticks=np.arange(5),xticklabels=['grid','off grid','close','tied','rare'],ylabel='rejection probability',ylim=(0,.7))
a.legend(fontsize=8,ncol=3,loc='upper center')
t=np.linspace(0,.022,301)
for m,col in [(64,blue),(128,orange),(512,green)]:
    y=np.maximum(0,.2-np.sqrt(t/factor(m,1/32)))**2/4
    b.plot(100*t,100*y,label=f'{m} rotations',color=col)
b.set(xlabel='register rejection (%)',ylabel='required sign errors at 80% cap (%)',ylim=(-.025,1.07))
b.legend(fontsize=8)
finish(fig,'boundarykicks')
