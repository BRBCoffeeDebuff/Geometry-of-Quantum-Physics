"""Propagate a closed pulse train and compare the two sides of its purification."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import sqrt,exp
rng=np.random.default_rng(68023)
eps=1e-9
N=3600
cut=(3/8+.01+15/32-.02)/2
risk=exp(-2*N*(cut-3/8-.01)**2)
assert risk<.001
def dag(A):return A.conj().T
def purity(A):return np.linalg.norm(A)**2
def random(n):return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
def unit(n):return np.linalg.qr(random(n))[0]
def mixed(n):
    G=random(n)
    return G/np.linalg.norm(G)
def pulse(k):
    d=2**k
    H=np.array([[1,1],[1,-1]])/sqrt(2)
    Z=np.diag([1,-1])
    perm=np.zeros((d,d))
    for j in range(d):perm[(2*j)%d+j//(d//2),j]=1
    M=perm@np.kron(H,np.eye(d//2))
    V=M@np.kron(Z,np.eye(d//2))
    return np.stack([M,V])/sqrt(2)
def run(V,W,n):
    d=len(W)
    assert abs(purity(W)-1)<eps
    state=W[None,:,:]
    # The old routes have left and never visit again.
    for _ in range(n):
        state=np.einsum('xab,sbr->sxar',V,state).reshape(-1,d,d)
    mat=state.reshape(2**n,-1)
    assert abs(purity(mat)-1)<eps
    sig=mat@dag(mat)
    M=mat.T@mat.conj()
    R=W.T@W.conj()
    reset=np.kron(np.eye(d)/d,R)
    lower=purity(R)/d
    gap=purity(M-reset)
    assert abs(purity(sig)-purity(M))<eps and abs(purity(M)-lower-gap)<eps
    return sig,lower,gap
def one(rho,j,n):
    A=rho.reshape([2]*(2*n))
    C=np.moveaxis(A,[j,n+j],[0,n]).reshape(2,2**(n-1),2,2**(n-1))
    return np.einsum('aibi->ab',C)
def swap(rho):
    m=len(rho)
    n=m.bit_length()-1
    indices=np.arange(m*m)
    for j in range(n):
        f=((indices>>j)^(indices>>(n+j)))&1
        indices=indices^(f<<j)^(f<<(n+j))
    return np.kron(rho,rho)[np.arange(m*m),indices].sum().real
rows=[]
for k in range(1,4):
    V=pulse(k)
    d=2**k
    for tag,W in [('hot',np.eye(d)/sqrt(d)),('pure',np.diag([1]+[0]*(d-1))),
                  ('mixed',mixed(d))]:
        for n in range(1,9):
            rho,lo,gap=run(V,W,n)
            p=purity(rho)
            if tag=='hot':
                assert abs(p-max(2.**(-n),lo))<eps
                assert max(abs(purity(one(rho,j,n))-.5) for j in range(n))<eps
            if n>=2*k:assert gap<eps
            if n<=4:assert abs(swap(rho)-p)<eps
            rows.append(dict(bits=k,start=tag,n=n,purity=p,memory_term=lo,
                             residual=gap,fresh=2.**(-n),antisymmetric=(1-p)/2))
save('trainpurity-data',rows)
controls=[]
for d in [2,3,4]:
    errs=[]
    for _ in range(80):
        # General isometries need not even preserve a route.
        V=unit(2*d)[:,:d].reshape(2,d,d)
        W=mixed(d)
        U=unit(d)
        a,l,h=run(V,W,4)
        b,m,g=run(U@V@dag(U),U@W,4)
        assert np.linalg.norm(a-b)<eps
        errs.append([purity(a)-l,abs(swap(a)-purity(a)),abs(h-g)])
    controls.append(dict(d=d,n=4,count=len(errs),min_residual=min(q[0] for q in errs),
                         max_swap_error=max(q[1] for q in errs),basis=max(q[2] for q in errs)))
save('trainpurity-controls',controls)
I=np.eye(2)
mem=I/sqrt(2)
closed=run(pulse(1),mem,4)[0]
silent=run(np.stack([I,I])/sqrt(2),mem,4)[0]
# Irreversibly discard a private orthogonal marker after each pulse.
cell=run(np.stack([I,np.array([[0,1],[1,0]])])/sqrt(2),np.diag([1,0]),1)[0]
fresh=np.kron(np.kron(cell,cell),np.kron(cell,cell))
assert abs(swap(silent)-1)<eps and abs(swap(fresh)-1/16)<eps
# Orthogonal blocks prepared in opposite pairs versus independent pairs.
a=np.zeros(16);a[0]=1
b=a[::-1]
opposite=(np.vdot(a,b)*np.vdot(b,a)).real
assert opposite==0
trials=[]
L=30000
for case,q in [('closed',(1-swap(closed))/2),('closed with bias',.385),
              ('fresh',(1-swap(fresh))/2),('fresh adverse',15/32-.02),('no coupling',0.),
              ('opposite pair',(1-opposite)/2),('independent fair extremes',.25)]:
    score=rng.binomial(N,q,L)/N
    se=sqrt(q*(1-q)/(N*L))
    assert abs(score.mean()-q)<5*se+eps
    trials.append(dict(case=case,N=N,blocks=L,expected=q,observed=score.mean(),se=se,
                       rejected=sum(score>cut),cut=cut,risk=risk))
save('trainpurity-trials',trials)
fig,(a,b)=figure('trainpurity','One memory can hide correlations for a while',(10.4,3.8))
def plot(ax,k,tag,c,name):
    data=[v for v in rows if v['bits']==k and v['start']==tag]
    ax.plot([r['n'] for r in data],[r['purity'] for r in data],'o-',ms=4,color=c,label=name)
for ax in (a,b):
    ns=np.arange(1,9)
    ax.plot(ns,2.**(-ns),'--',color=gray,label='fresh tags',zorder=4)
    ax.set(xticks=ns,xlabel='pulses in one train',ylabel='joint purity',ylim=(-.03,1.07))
plot(a,1,'hot',blue,'one mixed bit')
plot(a,2,'hot',orange,'two mixed bits')
plot(a,3,'hot',green,'three mixed bits')
plot(b,1,'hot',blue,'fully mixed')
plot(b,1,'mixed',orange,'partly mixed')
plot(b,1,'pure',green,'pure')
for ax in (a,b):ax.legend(fontsize=8,loc='upper right')
finish(fig,'trainpurity')
