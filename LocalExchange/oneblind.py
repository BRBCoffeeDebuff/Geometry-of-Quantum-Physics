"""Classical predictions before a late choice. All receiver matrices are on the input."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
rng=np.random.default_rng(81008)
name='oneblind'
def adj(a):
    return a.conj().T
def random(n,k):
    return rng.normal(size=(n,k))+1j*rng.normal(size=(n,k))
def fn(a,f):
    l,v=np.linalg.eigh(a)
    return (v*f(l))@adj(v)
def root(a):
    return fn(a,lambda x: np.sqrt(np.maximum(x,0)))
def split(n,num,k):
    mat=np.linalg.qr(random(num*k,n))[0].reshape(num,k,n)
    return np.array([adj(t)@t for t in mat])
def norm(a):
    return np.linalg.norm(a)
def expect(A,r):
    return np.trace(A@r).real
# Independent formula for the largest residual supported in the null space.
def invisible(E,S):
    R=root(E)
    Y=R@S
    u,w,_=np.linalg.svd(Y,full_matrices=False)
    V=u[:,w>1e-7]
    return R@(np.eye(len(E))-V@adj(V))
cases=[]
for n,k in [(2,1),(3,1),(3,2),(4,2),(6,5),(8,3),(8,8)]:
    for rank in sorted(set([max(1,n//2),n])):
        worst=0.
        for rep in range(24):
            U=np.linalg.qr(random(n,n))[0]
            S,K=U[:,:k],U[:,k:]
            rho=S@np.diag(np.arange(1,k+1)*2/(k*k+k))@adj(S)
            A=split(n,6,rank)
            target=np.zeros((3,2,n,n),complex)
            parent=np.zeros_like(target)
            residual=np.zeros_like(target)
            for i,E in enumerate(A):
                R=invisible(E,S)
                T=R@adj(R)
                # Equivalent block elimination. Test a random mixed input and singular effects.
                a,b,d=adj(S)@E@S,adj(S)@E@K,adj(K)@E@K
                B=K@(d-adj(b)@np.linalg.pinv(a,rcond=1e-11)@b)@adj(K)
                worst=max(worst,norm(T-B),norm(T@S),-min(np.linalg.eigvalsh(E-T)))
                # Construct arbitrary refinements on the invisible part.
                for j in range(3):
                    bit=(i>>j)&1
                    pair=np.array([R@x@adj(R) for x in split(n,2,n)])
                    residual[j]+=pair
                    parent[j,bit]+=E-T
                    pair[bit]+=E-T
                    target[j]+=pair
                    worst=max(worst,norm(pair.sum(0)-E),abs(expect(pair[1-bit],rho)),
                              -min(np.linalg.eigvalsh(T-pair[1-bit])))
            worst=max(worst,norm(target-parent-residual),norm(target.sum(1)-np.eye(n)))
            if n-k<=1:
                # Build one parent for all outcomes, including the invisible part.
                L=residual[0].sum(0)
                mass=np.trace(L).real
                joint=np.zeros_like(residual)
                if mass>1e-10:
                    for g in product(range(2),repeat=3):
                        w=np.prod([np.trace(residual[j,b]).real/mass for j,b in enumerate(g)])
                        for j,b in enumerate(g):
                            joint[j,b]+=L*w
                worst=max(worst,norm(joint+parent-target))
        assert worst<1e-9, (n,k,rank,worst)
        cases.append(dict(dim=n,input_rank=k,effect_rank=rank,reps=24,max_error=worst))
I=np.eye(2)
P=np.diag([1.,0.])
Z=2*P-I
X=np.fliplr(I)
c=2**-.5
B=np.array([c*(X-Z),c*(-X-Z)])
guesses=np.array(list(product([1,-1],repeat=2)))
def errors(g,F):
    # F[j] is the signed contrast of the two outcomes for this branch.
    return np.array([-sum(expect(b,f) for b,f in zip(B,F))/8,
                     -sum(t*expect(P,f) for t,f in zip(g,F))/4])
def best(E,g,w):
    # Solve both final binary decisions by unconstrained spectral optimization.
    R=root(E)
    M=np.array([R@(b+2*w*a*P)@R for a,b in zip(g,B)])
    F=np.array([R@fn(H,np.sign)@R for H in M])
    return F
def boundary(w):
    return (1+w-np.sqrt(1+2*c*w+w*w))/2
def curve(d):
    return (1-c)/2+c*(d-np.sqrt(d*(1-d)))
def check(e,d):
    assert e>=-1e-10 and d>=-1e-10
    if d<(1-c)/2:
        assert e>=curve(max(d,0))-1e-9
    return e,d
# Perfect calibration control and two-dimensional kernel counterexample.
assert norm(B[0]@B[1]-B[1]@B[0])>2
for j in range(2):
    assert abs(expect((I+B[j])/2,P)-(1-c)/2)<1e-12
    assert abs(expect((I+B[j])/2,(I+B[j])/2)-1)<1e-12
    proj=np.zeros((3,3))
    proj[1:,1:]=(I+B[j])/2
    assert abs(proj[0,0])<1e-12 and norm(proj@proj-proj)<1e-12
rows=[]
samples=[]
edge=[]
for w in [0.,.01,.05,.25,.5,c,.75,1.,2.,5.,20.,100.]:
    F=best(I,[-1,-1],w)
    e,d=check(*(.5+errors([-1,-1],F)))
    assert abs(e+w*d-boundary(w))<1e-10 and abs(e-curve(d))<1e-9
    edge.append(dict(weight=w,e=e,d=d,loss=e+w*d,lower=boundary(w)))
    for rank in (1,2):
        least=1000
        for rep in range(96):
            m=np.array([.5,.5])
            for A,g in zip(split(2,4,rank),guesses):
                m+=errors(g,best(A,g,w))
            a,b=check(*m)
            least=min(least,a+w*b)
            samples.append((a,b))
        assert least>=boundary(w)-1e-9
        rows.append(dict(weight=w,rank=rank,reps=96,best_random=least,exact=e+w*d))
# Independent early measurement continuum. An arbitrary projective pair after each branch.
weak=[]
for t in np.linspace(0,1,81):
    V=.6*X+.8*Z
    out=[]
    for b in (-1,1):
        E=(I+b*t*V)/2
        R=root(E)
        F=np.array([R@a@R for a in B])
        g=np.array([1 if expect(f,P)>0 else -1 for f in F])
        out.append((E,g,F))
    a,b=check(*(.5+sum(errors(g,F) for E,g,F in out)))
    weak.append(dict(strength=t,e=a,d=b))

# Direct sampling. The receiver can access only the arriving spinor.
N=360000
kind=rng.integers(6,size=N)  # 0,1 target, 2 to 5 four probes
axis=(kind-2)//2
label=np.where(kind%2==0,1,-1)
basis=np.vstack([[1.,0.],[1.,0.]]+[np.linalg.eigh(b*t)[1][:,-1] for b in B for t in [1,-1]])
trials=[]
def trial(tag,ops):
    e,d=check(*(.5+sum(errors(g,F) for E,g,F in ops)))
    # Measure the early record, then and only then draw the setting.
    p=np.array([[np.vdot(x,E@x).real for E,g,F in ops] for x in basis])
    g0=(np.cumsum(p,axis=1)[kind]<rng.random((N,1))).sum(1)
    j=rng.integers(2,size=N)
    cond=np.array([[[np.vdot(x,(E+M)@x).real/2 for M in F] for E,g,F in ops] for x in basis])
    prob=cond[kind,g0,j]/p[kind,g0]
    assert min(prob)>-1e-10 and max(prob)<1+1e-10
    y=np.where(rng.random(N)<prob,1,-1)
    guess=np.array([g for E,g,F in ops])[g0,j]
    fail=((kind<2)&(y!=guess))|((axis==j)&(y!=label))
    a=np.mean(y[axis==j]!=label[axis==j])
    b=np.mean(y[kind<2]!=guess[kind<2])
    assert max(abs(e-a),abs(d-b),abs(fail.mean()-(e+d)/3))<.004
    trials.append(dict(model=tag,n=N,e=e,d=d,matched=a,target=b,mean=fail.mean(),exact=(e+d)/3))
trial('sharp',[(I,[-1,-1],B)])
trial('tilted',[(I,[-1,-1],best(I,[-1,-1],1))])
trial('compatible',[(I,[-1,-1],[-Z,-Z])])
trial('early_reading',out)
# Broken channel. The early register gets the state label and can hard-code both answers.
j=rng.integers(2,size=N)
r=rng.random(N)
g=np.where(np.stack([r,1-r],axis=1)>(1+c)/2,1,-1)
idx=np.flatnonzero(kind>=2)
g[idx,axis[idx]]=label[idx]
y=g[np.arange(N),j]
fail=((kind<2)&(y!=g[np.arange(N),j]))|((axis==j)&(y!=label))
assert not fail.any()
trials.append(dict(model='leaked_label',n=N,e=0.,d=0.,matched=0.,target=0.,mean=fail.mean(),exact=0.))
risk=[]
for N in [10000,20000,50000,100000]:
    threshold=boundary(1)/6
    risk.append(dict(n=N,lower=boundary(1)/3,systematic=.004,cut=threshold,
                     one_sided=np.exp(-2*N*(threshold-.004)**2)))
for key,data in [('data',edge),('checks',cases),('receivers',rows),('weak',weak),('trials',trials),('risk',risk)]:
    save(name+'-'+key,data)
fig,(a,b)=figure(name,'Can the early reading predict the later sign?',(11.25,4.3))
x=np.linspace(0,(1-c)/2,1000)
for ax in [a,b]:
    ax.plot(x,curve(x),color=blue,lw=2,label='Sharp lower boundary')
    ax.scatter([m['d'] for m in edge],[m['e'] for m in edge],color=blue,s=22,zorder=3)
    ax.set(xlabel='Wrong prediction on the target',ylabel='Wrong sign on a matched probe')
a.scatter(*np.array(samples).T[::-1],color=gray,s=4,alpha=.2,label='Random early meters')
a.plot([m['d'] for m in weak],[m['e'] for m in weak],color=green,lw=2,label='Variable early strength')
a.set(xlim=(-.01,.5),ylim=(-.01,.5),title='An arbitrary receiver')
a.legend(fontsize=8)
b.plot(x,boundary(1)-x,color=orange,ls='--',label='Equal weights')
b.scatter([0],[0],color=orange,marker='X',s=60,label='Leaked input label')
b.set(xlim=(-.006,.16),ylim=(-.006,.16),title='The best possible compromise')
b.legend(fontsize=8)
finish(fig,name)
print(edge[7],risk[-1],max(x['max_error'] for x in cases))
