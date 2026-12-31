"""Compare missing and filled coherences at equal spectral intensities."""
from common import np,save,figure,finish,blue,orange,green,gray
import itertools
from functools import lru_cache

def source(bands,m,sign,filled):
    # Integer entries before normalization. All diagonal entries are one.
    a=np.repeat(np.arange(bands),m)
    ψ=np.ones(len(a),int)
    ψ[a==bands-1]=sign
    if filled:return np.outer(ψ,ψ)
    a[a==bands-1]=0
    return np.outer(ψ,ψ)*(a[:,None]==a)

def score(A,step,n,start=0.,broken=0):
    # Direct canonical phase measurement on a frequency ladder. Time period 2 pi m.
    N=len(A)
    modes=np.arange(1,N+1)
    q=np.r_[-step*(n-1)+broken,np.full(n-1,step)]
    t=2*np.pi*np.arange(4*N)/(4*N)
    V=np.exp(1j*t[:,None]*modes)
    h=((V@A)*V.conj()).sum(axis=1).real/(4*N*N)
    assert abs(h.sum()-1)<1.e-11
    return np.prod(np.exp(1j*q[:,None]*(t+start))@h)

def frobenius(A,B,n):
    # Exact integer convolution by frequency difference. No periodic wrapping.
    def inner(M):
        d=len(M)
        v=np.array([int(np.trace(M,i)) for i in range(1-d,d)],object)
        p=np.array([1],object)
        for _ in range(n):p=np.convolve(p,v)
        return p[(d-1)*n]
    return np.sqrt(float(inner(A*A)+inner(B*B)-2*inner(A*B)))/len(A)**n

def brute(A,B,n):
    idx=np.indices([len(A)]*n).reshape(n,-1).T
    total=idx.sum(axis=1)
    v=0.
    for E in np.unique(total):
        a=idx[total==E]
        q=[np.prod(X[a[:,None,:],a[None,:,:]],axis=2) for X in (A,B)]
        v+=((q[0]-q[1])**2).sum()
    return np.sqrt(v)/len(A)**n

def expected(bands,filled,s,n):
    # Integrate the overlap by partition at all band edges, in width units.
    R=source(bands,1,s,filled)
    def factor(q):
        return sum(R[i,j]*max(0.,1-abs(j-i-q)) for i,j in np.ndindex(R.shape))/bands
    q=(bands-1)/n
    return factor(q)**(n-1)*factor(-(n-1)*q)

rows=[]
for bands in (3,4,5):
    for n in range(2,bands+1):
        m=n
        for filled in (False,True):
            A,B=[source(bands,m,s,filled) for s in (1,-1)]
            distance=frobenius(A,B,n)
            if not filled:assert (distance==0)==(n<bands)
            if n<=3 and bands<=4:assert abs(distance-brute(A,B,n))<1.e-8
            for s,R in [(1,A),(-1,B)]:
                goal=expected(bands,filled,s,n)
                calc=score(R,bands-1,n)
                moved=score(R,bands-1,n,start=.71)
                bad=score(R,bands-1,n,broken=1)
                other=score(R,bands-1,n,start=.71,broken=1)
                assert max(abs(calc-goal),abs(moved-goal))<1.e-8
                rows.append(dict(bands=bands,tones_per_band=m,n=n,filled=int(filled),sign=s,
                                 HS_lattice=distance,mean=goal,direct=calc.real,shifted=moved.real,
                                 bad=bad.real,bad_shift=other.real))
save("coherence-data",rows)

@lru_cache(None)
def dim(size,shift,setting):
    x=np.arange(1,size+1)
    # Within fixed arrival-time harmonic, count independent delay responses.
    j,k=np.nonzero(x[:,None]-x[None,:]==shift)
    phi=[0.,np.pi/2] if setting=='both' else [0.]
    t=np.linspace(0,2*np.pi,2*size+1,endpoint=False) if setting!='none' else np.array([0.])
    N=np.vstack([(np.exp(1j*(t[:,None]*x[j]+p))+np.exp(-1j*(t[:,None]*x[k]+p)))/2 for p in phi])
    return np.linalg.matrix_rank(N,tol=1.e-9)
ranks=[]
for size in (2,3,4,5):
    for n in (2,3):
        grids=list(itertools.product(range(1-size,size),repeat=n))
        expected_rank=sum(np.prod([size-abs(q) for q in g]) for g in grids if sum(g)==0)
        for mode in ('both','real','none'):
            rank=sum(np.prod([dim(size,q,mode) for q in g]) for g in grids if sum(g)==0)
            if mode=='both':assert rank==expected_rank
            ranks.append(dict(levels=size,copies=n,setting=mode,rank=rank,full=expected_rank))
save("coherence-rank",ranks)
fig,axes=figure("coherence","Identical frequency power can hide different coherences",size=(9.,4.2))
for ax,filled in zip(axes,[False,True]):
    ax.imshow(source(4,12,-1,filled),origin="lower",cmap="RdBu",vmin=-1.3,vmax=1.3,extent=(0,4,0,4))
    ax.set(xticks=np.arange(.5,4),yticks=np.arange(.5,4),xticklabels=[1,2,3,4],
           yticklabels=[1,2,3,4],xlabel='Frequency band',ylabel='Frequency band')
    ax.set_title('All phases fixed' if filled else 'Interior phases randomized',fontsize=10)
    ax.plot([0,4],[0,4],ls=':',color='white',lw=1.4)
finish(fig,"coherence")
print(rows[:4],ranks[-3:])
