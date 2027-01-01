"""Minimum spurious second harmonic under a bounded conservation law."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from itertools import combinations
name='flagbudget'
rng=np.random.default_rng(76016)


def floor_signal(D,k):
    return 0. if k>=D else .5/(D//(D-k))


def schedule(D,k):
    if k>=D:
        return [(i,0,0,i,1.) for i in range(D+1)]
    gap=D-k
    m=D//gap
    out=[]
    for i in range(D+1):
        for j in range(m):
            initial=j*gap
            if m==1:y=i
            else:y=initial+(0 if i<=k else gap)
            final=i+initial-y
            assert 0<=final<=k and 0<=y<=D
            out.append((i,initial,y,final,1/m))
    return out


def channel(D,k):
    C=np.zeros((D+1,D+1))
    for i,start,y,end,p in schedule(D,k):
        C[i,y]+=p
    assert np.max(abs(C.sum(1)-1))<1.e-10
    return C


def optimize(D,k,all_pairs):
    # Independent search. Unknown distribution at every allowed initial charge.
    # The start marginal must be the same on all input levels.
    inp=range(D+1) if all_pairs else [0,D]
    a=np.array([(i,j,y) for i in inp for j in range(k+1)
                for y in range(D+1) if 0<=i+j-y<=k])
    pairs=list(combinations(inp,2))
    n=len(a)+(D+1)*len(pairs)+1
    E=[];F=[];rhs=[]
    v=np.zeros(n)
    v[:len(a)]=a[:,0]==0
    E.append(v)
    rhs.append(1)
    for i in list(inp)[1:]:
        for j in range(k+1):
            v=np.zeros(n)
            v[:len(a)]=((a[:,0]==i)*1.-(a[:,0]==0)*1.)*(a[:,1]==j)
            E.append(v);rhs.append(0.)
    for idx,(i,j) in enumerate(pairs):
        ix=len(a)+idx*(D+1)
        for y in range(D+1):
            for sign in [-1.,1.]:
                v=np.zeros(n)
                v[:len(a)]=sign*((a[:,0]==i)*1.-(a[:,0]==j)*1.)*(a[:,2]==y)
                v[ix+y]=-1
                F.append(v)
        v=np.zeros(n)
        v[ix:ix+D+1]=.5
        v[-1]=-1
        F.append(v)
    z=linprog(np.eye(1,n,n-1)[0],A_eq=E,b_eq=rhs,A_ub=F,b_ub=np.zeros(len(F)))
    assert z.success
    return z.fun/2


def unitary(D,k):
    # Full permutation with orthogonal degenerate labels. Simultaneous
    # disjoint exchanges between used inputs and distinct output slots.
    rows=schedule(D,k)
    h=1+len(rows)
    n=(D+1)*(k+1)*h
    U=np.eye(n)
    H=np.indices((D+1,k+1,h))[:2].sum(0).ravel()
    z=np.zeros((k+1,h))
    for idx,(i,j,y,e,p) in enumerate(rows):
        a=(i*(k+1)+j)*h
        b=(y*(k+1)+e)*h+idx+1
        U[[a,b]]=U[[b,a]]
        z[j,0]=np.sqrt(p)
    assert np.linalg.norm(U.T@U-np.eye(n))<1.e-10
    assert np.linalg.norm((H[:,None]-H[None,:])*U)<1.e-10
    v=U@np.kron(np.eye(D+1),z.ravel()[:,None])
    M=v.reshape(D+1,(k+1)*h,D+1)
    C=channel(D,k)
    for i in range(D+1):
        for j in range(D+1):
            T=M[:,:,i]@M[:,:,j].T
            assert np.linalg.norm(T-(i==j)*np.diag(C[i]))<1.e-10
    return n


data=[]
for D in range(1,14):
    for k in range(D+1):
        C=channel(D,k)
        actual=np.max(abs(C[:,None]-C[None,:]).sum(axis=2))/4
        sol=optimize(D,k,D<=6)
        assert abs(actual-sol)<1.e-9 and abs(sol-floor_signal(D,k))<1.e-9
        data.append(dict(D=D,k=k,all_pairs=int(D<=6),LP=sol,formula=floor_signal(D,k),
                         construction=actual,permutation_size=unitary(D,k) if D<=4 else 0))
save(name+'-data',data)


def P(v):
    return np.outer(v,v.conj())


def score(rho,F,C):
    d=len(C)
    # Apply the stochastic channel to the second register alone.
    out=np.einsum('iaja,ay->yij',rho.reshape(3,d,3,d),C)
    probs=[]
    for theta in np.arange(4)*np.pi/2:
        rot=np.diag(np.exp(-1j*theta*np.arange(3)))
        v=sum(np.trace(f@rot@r@rot.conj().T) for f,r in zip(F,out)).real
        probs.append(np.clip(v,0,1))
    return np.array(probs)


signs=np.array([1,-1,1,-1])
u=np.array([1.,0.,1.])/np.sqrt(2)
v=np.array([1.,0.,-1.])/np.sqrt(2)
w=np.array([2.,-1.,2.])/3
controls=[]
for D in [1,2,3,4,7,10,15]:
    L=np.eye(D+1)
    state=(np.kron(P(u),P(L[0]))+np.kron(P(v),P(L[-1])))/2
    for k in range(D+1):
        C=channel(D,k)
        F=[P(u if x>=y else v) for x,y in zip(C[0],C[-1])]
        signal=score(state,F,C)@signs/4
        assert abs(signal-floor_signal(D,k))<1.e-10
        controls.append(dict(D=D,k=k,signal=signal,first=C[0,0],last=C[-1,-1]))
save(name+'-controls',controls)
# Arbitrary correlated inputs and unknown joint readers, including
# coherences of the old supply that the intervention must destroy.
checks=[]
for D in [2,3,5]:
    for k in range(D+1):
        C=channel(D,k)
        for rep in range(36):
            d=D+1
            Z=rng.normal(size=(3*d,3))+1j*rng.normal(size=(3*d,3))
            rho=Z@Z.conj().T/np.linalg.norm(Z)**2
            T=np.einsum('iaja->ij',rho.reshape((3,d,3,d)))
            E=[]
            for j in range(d):
                z=rng.normal(size=3)+1j*rng.normal(size=3)
                E.append(P(z/np.linalg.norm(z)))
            s=score(rho,E,C)@signs/4
            alpha=2*floor_signal(D,k)
            lim=alpha/2+(1-alpha)*abs(T[0,2])
            assert abs(s)<=lim+1.e-10
            checks.append(dict(D=D,k=k,iteration=rep,actual=abs(s),bound=lim))
save(name+'-scan',checks)
C=channel(2,1)
L=np.eye(3)
state=(np.kron(P(u),P(L[0]))+np.kron(P(v),P(L[-1])))/2
local=np.kron(P(w),P(L[1]))
reader=[P(u),np.eye(3)/2,P(v)]
balanced=score(state,reader,C)
good=score(local,[P(w)]*3,C)
# With access to the hidden flag or controller, the original sign can
# be read perfectly. This is also possible if k=0.
leak=score(state,reader,channel(2,0))
N,n=20000,800
bound=.25+.01+np.sqrt(np.log(1000)/(8*n))
trials=[]
for tag,p in [('best fake',balanced),('ideal memory',good),
              ('wrong width',leak),('leaked flag',leak)]:
    for bias in [0.,.01]:
        y=rng.binomial(n,np.clip(p+signs*bias*(1 if tag=='best fake' else -1),0,1),(N,4))
        s=y@signs/(4*n)
        trials.append(dict(case=tag,bias=bias,target=p@signs/4,n=n,N=N,
                           cutoff=bound,mean=s.mean(),rejections=sum(s>bound)))
save(name+'-trials',trials)
fig,(l,r)=figure(name,'How much of a hidden sign can the supply still reveal?',(11.9,4.4))
for D,col in [(2,orange),(6,blue),(12,green)]:
    x=np.linspace(0,1,1201)
    y=[floor_signal(D,int(np.floor(a*D+1.e-10))) for a in x]
    l.step(x,y,where='post',color=col,lw=2.2,label=str(D+1)+' levels')
l.scatter([1],[0],color=green,s=35)
l.set(ylim=(-.025,.55),xlabel='Auxiliary range / full supply range',
      ylabel='Smallest worst false signal',title='A wider energy range helps in steps')
l.legend(loc='lower left',fontsize=9)
r.bar(np.arange(3)-.16,C[0],width=.32,color=blue,label='Old supply empty')
r.bar(np.arange(3)+.16,C[-1],width=.32,color=orange,label='Old supply full')
r.set(xticks=np.arange(3),xticklabels=['Empty','Middle','Full'],ylim=(0,.75),
      ylabel='Probability',xlabel='Returned supply level',title='Three levels, one gap available')
r.legend(fontsize=9)
finish(fig,name)
