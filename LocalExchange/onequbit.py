"""A local-instrument construction, end-to-end amplitudes and forced-rank examples."""
from math import sqrt,log,prod
from scipy.stats import binom
from common import np,save,figure,finish,blue,orange,green,gray

name="onequbit"
seed=82020
rng=np.random.default_rng(seed)
dag=lambda A:A.conj().T
peak=lambda A:np.max(abs(A))
gram=lambda V:dag(V)@V


def basis(d):
    # Hilbert-Schmidt orthonormal Hermitian directions
    I=np.eye(d,dtype=complex)
    B=[I/sqrt(d)]
    for j in range(1,d):
        B.append(np.diag([1.]*j+[-j]+[0.]*(d-1-j))/sqrt(j*(j+1)))
    for j in range(1,d):
        for i in range(j):
            A=I[i,:,None]*I[j,None,:]
            B.extend([(A+dag(A))/sqrt(2),1j*(A-dag(A))/sqrt(2)])
    return np.asarray(B)


def vec(M):
    return np.r_[M.real.ravel(),M.imag.ravel()]


def move(K,V):
    return np.einsum("ij,jkl->ikl",K,V.reshape(len(K.T),-1,V.shape[1])).reshape(-1,V.shape[1])


def local(V,Z,m,d):
    # V contains code columns before this operation. Z is a target row
    # per final answer, expressed on these same input coordinates.
    parts=[]
    def split(F,c):
        r=F.shape[0]
        active=np.where(c>0)[0]
        if r<d:
            parts.append((F,c))
            return
        if len(active)<=1:
            weights=np.array([np.linalg.norm(move(row[None,:],V))**2 for row in F])
            weights=weights/weights.sum() if weights.sum() else np.ones(r)/r
            parts.extend((row[None,:],c*x) for row,x in zip(F,weights))
            return
        # Find a supported two-sided perturbation. Work with the original
        # d columns even when a previous branch ceased to be injective.
        B=basis(r)
        W=move(F,V)
        cols=[np.r_[vec(dag(W)@move(H,W)),np.trace(dag(F)@H@F).real] for H in B]
        cols.extend(np.r_[-vec(gram(Z[k:k+1])),0.] for k in active)
        M=np.array(cols).T
        _,_,vh=np.linalg.svd(M,full_matrices=True)
        v=vh[-1]
        assert peak(M@v)<1.e-8
        H=np.einsum("k,kij->ij",v[:r*r],B)
        h=np.zeros_like(c)
        h[active]=v[r*r:]
        lam,U=np.linalg.eigh(H)
        x=np.r_[lam,h[active]/c[active]]
        assert x.min()<0<x.max()
        lo,hi=-1/x.max(),-1/x.min()
        for step,prob in ((lo,hi/(hi-lo)),(hi,-lo/(hi-lo))):
            eig=1+step*lam
            keep=eig>1.e-11
            C=c+step*h
            C[C<1.e-11*max(c)]=0.
            K=np.sqrt(prob*eig[keep])[:,None]*(dag(U)[keep]@F)
            assert len(keep)>0 and (len(K)<r or np.count_nonzero(C)<len(active))
            split(K,prob*C)
    split(np.eye(m),np.ones(len(Z)))
    return parts


def leaf(U,Y):
    # Construct a physical meter on the last block and memory. Complete
    # it on the orthogonal complement, treating extra outcomes as report 0.
    A,s,H=np.linalg.svd(U,full_matrices=True)
    k=(s>s[0]*1.e-10).sum() if len(s) and s[0] else 0
    M=(Y@dag(H)[:,:k]/s[:k])@dag(A)[:k]
    return np.vstack([M,dag(A)[k:]])


def solve(V,Z,dims,broken=False):
    d=V.shape[1]
    assert peak(gram(V)-gram(Z))<1.e-9
    st=dict(maxmemory=0,maxbranch=0,leaves=0,locerr=0.,brancherr=0.,finalerr=0.)
    effects=np.zeros((len(Z),d,d),dtype=complex)
    bad=np.zeros_like(effects)
    gates=[]
    def read(W,Y,dims,mem=1,incoherent=None):
        if len(dims)==1:
            st["leaves"]+=1
            M=leaf(W,Y)
            st["finalerr"]=max(st["finalerr"],peak(gram(M)-np.eye(len(W))))
            for target,paths in [(effects,[W]),(bad,incoherent or [])]:
                for P in paths:
                    A=M@P
                    for i,row in enumerate(A):
                        target[i if i<len(Y) else 0]+=np.outer(row.conj(),row)
            return
        m=mem*dims[0]
        choices=local(W,Y,m,d)
        st["maxbranch"]=max(st["maxbranch"],len(choices))
        st["locerr"]=max(st["locerr"],peak(sum(gram(K) for K,c in choices)-np.eye(m)),
                          peak(sum(c for K,c in choices)-1))
        for l,(K,c) in enumerate(choices):
            st["maxmemory"]=max(st["maxmemory"],len(K))
            U=move(K,W)
            T=np.sqrt(c[:,None])*Y
            st["brancherr"]=max(st["brancherr"],peak(gram(U)-gram(T)))
            noise=None
            if broken:
                assert len(dims)==2
                # Unread basis measurement of memory, propagating all paths.
                noise=[move(np.diag(v),U) for v in np.eye(len(K))]
                M=leaf(U,T)
                for label,A in [("first",K),("last",M)]:
                    for (i,j),z in np.ndenumerate(A):
                        gates.append(dict(flag=l,gate=label,row=i,col=j,re=z.real,im=z.imag))
            read(U,T,dims[1:],len(K),noise)
    read(V,Z,dims)
    target=Z.conj()[:,:,None]*Z[:,None,:]
    st["effecterr"]=peak(effects-target)
    zz=rng.normal(size=(d,100))+1j*rng.normal(size=(d,100))
    psi=zz/np.linalg.norm(V@zz,axis=0)
    st["superposition"]=peak(np.einsum("ik,nij,jk->nk",psi.conj(),effects-target,psi))
    st["masserr"]=peak(effects.sum(axis=0)-gram(V))
    st["ok"]=int(st["maxmemory"]<d and max(st[k] for k in
      ("locerr","brancherr","finalerr","effecterr","superposition","masserr"))<1.e-8)
    return st,np.diagonal(effects,axis1=1,axis2=2).real,np.diagonal(bad,axis1=1,axis2=2).real,gates


def optical(amounts):
    ix=np.arange(3)
    w=np.exp(2j*np.pi/3)
    D=w**np.outer(ix,ix)
    V=np.ones((1,3))
    for t in amounts:
        # Fock recursion, independent from the final overlap formula.
        q=np.zeros(3)
        p=np.exp(-t)
        for k in range(90):
            q[k%3]+=p
            p*=t/(k+1)
        W=np.sqrt(q[:,None])*D
        V=np.einsum("ij,kj->ikj",V,W).reshape(-1,3)
    t=sum(amounts)
    g=np.exp(t*(w-1))
    q=np.real(np.diag(D@gram(V)@dag(D)))/9
    s=max(0.,q[0]-(sqrt(q[1])+sqrt(q[2]))**2) if t<2*log(2)/3 else 0.
    a=sqrt((1-s+sqrt(max(0.,(1-s)**2-4*abs(g-s)**2)))/2) if not s else sqrt((1-s)/2)
    b=(g-s)/a
    Y=np.array([[a,b,0],[0,a,b],[b,0,a]])
    if s:
        Y=np.vstack([[sqrt(s)]*3,Y])
    return V,Y


def score(P):
    return np.sqrt(P*np.roll(P,1,axis=1)).sum()/3


data,records,trials=[],[],[]
for mu in [.25,.5,1.]:
    for sizes in [[.5,.5],[.2,.3,.5]]:
        V,Z=optical([mu*x for x in sizes])
        check=mu==.5 and len(sizes)==2
        st,P,bad,gates=solve(V,Z,[3]*len(sizes),check)
        data.append(dict(mu=mu,blocks=len(sizes),F=score(P),joint=score(abs(Z)**2),**st))
        if check:
            save(name+"-gates",gates)
            for label,R in [("target",abs(Z)**2),("intact",P),("dephased",bad)]:
                assert peak(R.sum(axis=0)-1)<1.e-8
                err=0.
                for j,row in enumerate(R):
                    ex=(j+2)%3
                    err+=row[ex]/3
                    records.append(dict(case=label,outcome=j,excluded=ex,p0=row[0],p1=row[1],p2=row[2]))
                if label=="dephased":
                    assert err>=.002237319
                v=err+(-1 if label=="dephased" else 1)*.00002
                reps=30000
                trials.append(dict(case=label,error=err,F=score(R),seed=seed,N=2992,repeats=reps,
                                   adverse=v,reject_exact=binom.cdf(1,2992,v),
                                   reject_simulated=np.mean(rng.binomial(2992,v,size=reps)<=1)))
save(name+"-data",data)
save(name+"-records",records)
save(name+"-trials",trials)


def isom(m,d):
    return np.linalg.qr(rng.normal(size=(m,d))+1j*rng.normal(size=(m,d)))[0]


tests=[]
for d,dims in [(2,[3,3]),(3,[3,4]),(3,[4,3]),(3,[3,2,3]),(4,[4,4]),(5,[5,6])]:
    for n in (d,d+2):
        V=isom(prod(dims),d)
        Z=isom(n,d)
        st,*_=solve(V,Z,dims)
        tests.append(dict(d=d,parts="x".join(map(str,dims)),answers=n,**st))
save(name+"-checks",tests)


def sharp(d):
    # Use real symmetric first-row off-diagonals as the allowed traceless
    # directions. All other traceless basis elements must vanish.
    B=basis(d)
    keep=np.ones(d*d,dtype=bool)
    keep[0]=False
    for j in range(1,d):
        keep[d+j*(j-1)]=False
    H=B[keep]
    eps=1/(2*d*sqrt(2*d*(d-1)))
    U=np.zeros((d,d,d,d),complex)
    i,j=np.triu_indices(d,1)
    U[i,j]=(H[::2]+1j*H[1::2]).transpose(0,2,1)
    U[j,i]=U[i,j].conj().transpose(0,2,1)
    G=np.eye(d*d)/d+eps*U.transpose(0,2,1,3).reshape(d*d,d*d)
    C=dag(np.linalg.cholesky(G))
    V=C.reshape(d*d,d,d).transpose(2,0,1).reshape(d**3,d)
    assert peak(gram(V)-np.eye(d))<1.e-9
    constraint=np.array([vec((dag(V)@move(A,V))[i,j]) for A in B]).T
    rank=np.linalg.matrix_rank(constraint,tol=1.e-9)
    assert rank==d*d-d
    # Two explicit flags each permit a projective finish on orthogonal columns.
    star=np.zeros((d,d))
    star[0,1]=star[1,0]=1.
    mismatch=0.
    for sign in (1.,-1.):
        A=(np.eye(d)+sign*star)/2
        assert np.linalg.matrix_rank(A)==d-1
        mismatch=max(mismatch,peak(dag(V)@move(A,V)-np.eye(d)/2))
    assert mismatch<1.e-9
    results=[]
    for r in [1,d-2] if d>3 else [1]:
        N=5000
        K=rng.normal(size=(N,r,d))+1j*rng.normal(size=(N,r,d))
        L=K.conj().transpose(0,2,1)@K
        L*=d/np.trace(L,axis1=1,axis2=2)[:,None,None]
        coeff=np.einsum("ijk,nkj->ni",B,L).real
        power=np.sum((coeff@constraint.T)**2,axis=1)
        assert min(power)>=eps**2-1.e-9
        results.append(dict(d=d,lower_rank=r,random=N,physical_min_eigen=np.linalg.eigvalsh(G)[0],
                            constraints=rank,epsilon=eps,smallest_power=min(power),
                            required_power=eps**2,error_bound=eps**2/(2*d*(d-1)),
                            exact_rank=d-1,exact_residual=mismatch))
    return results


examples=sum([sharp(d) for d in range(3,8)],[])
save(name+"-sharp",examples)
assert all(row["ok"] for row in data+tests)

# Consume the exported decimal matrices, without the design tree. The
# external gate and pulse order are fixed by the note.
from pathlib import Path
import csv
with Path(__file__).with_name("onequbit-gates.csv").open() as f:
    stored=list(csv.DictReader(f))
def gate(label,kind):
    cells=[x for x in stored if x["gate"]==kind and int(x["flag"])==label]
    M=np.zeros(tuple(1+max(int(x[key]) for x in cells) for key in ["row","col"]),complex)
    for x in cells:
        M[int(x["row"]),int(x["col"])]=complex(float(x["re"]),float(x["im"]))
    return M

def external():
    k=np.arange(3)
    z=np.exp(2j*np.pi*k/3)
    q=(np.exp(.25*(z-1))[:,None]*z[:,None]**(-k)).sum(axis=0).real/3
    A=np.sqrt(q[:,None])*z[:,None]**k
    V=np.stack([np.kron(col,col) for col in A.T],axis=1)
    X=np.zeros((3,9,9),complex)
    Y=np.zeros_like(X)
    for flag in range(2):
        K,M=gate(flag,"first"),gate(flag,"last")
        T=np.kron(K,np.eye(3))
        for j,m in enumerate(M):
            i=j if j<3 else 0
            R=np.outer(m.conj(),m)
            X[i]+=dag(T)@R@T
            keep=np.kron(np.eye(2),np.ones((3,3)))
            Y[i]+=dag(T)@(R*keep)@T
    return X,Y,V

X,Y,V=external()
replay=[]
for label,W in [("intact",X),("dephased",Y)]:
    N=np.array([dag(V)@A@V for A in W])
    P=np.diagonal(N,axis1=1,axis2=2).real
    expected=np.array([[r[k] for k in ("p0","p1","p2")] for r in records if r["case"]==label])
    residual=peak(P-expected)
    full=peak(W.sum(axis=0)-np.eye(9))
    assert full<1.e-8 and residual<1.e-8
    replay.append(dict(case=label,full_identity_error=full,probability_error=residual,
                       wrong_exclusion=sum(P[j,(j+2)%3] for j in range(3))/3))
save(name+"-replay",replay)

# A deliberate boundary case. All remaining information lies on the
# first factor. The later measurement has to be encoded before sending.
singles=[]
for d in [2,3,4]:
    V=np.kron(np.eye(d),np.array([[1.],[0.]]))
    Z=np.eye(d)
    st,P,*_=solve(V,Z,[d,2])
    singles.append(dict(d=d,**st))
    assert st["ok"]
save(name+"-boundary",singles)

fig,(a,b)=figure(name,"What one qubit can carry between two readings",(11.2,4.5))
for ax,label,title in [(a,"intact","Memory intact"),(b,"dephased","Memory dephased")]:
    P=np.array([[z[k] for k in ("p0","p1","p2")] for z in records if z["case"]==label])
    for j in range(3):
        pos=np.arange(3)+(j-1)*.255
        y=P[(np.arange(3)+j)%3,np.arange(3)]
        bars=ax.bar(pos,y,width=.232,color=[blue,orange,green][j])
        ax.bar_label(bars,labels=[f"{v:.3f}" for v in y],fontsize=9,padding=3)
    ax.set(ylim=(0,.83),xticks=np.arange(3),xticklabels=["Phase 0","Phase 1","Phase 2"],
           ylabel="Probability per launch",title=title)
    ax.legend(["First valid exclusion","Wrong exclusion","Second valid exclusion"],
              fontsize=8,ncol=3,loc="upper center",columnspacing=.75,handlelength=1.)
finish(fig,name)
