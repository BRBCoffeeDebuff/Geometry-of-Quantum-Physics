"""Local optical lifts with fixed and fluctuating additive charges."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from math import sqrt,pi
from itertools import product
from functools import reduce
rng=np.random.default_rng(69011)
tol=1e-9
def norm(x):return np.max(abs(x))
def tensor(arr):return reduce(np.kron,arr)
def joint(a):
    v=[np.arange(len(x)) for x in a]
    return np.array([sum(x[j] for x,j in zip(a,k)) for k in product(*v)])
def site(q,copy='fluctuating'):
    if not q:return (np.eye(2),np.zeros(2,int),np.zeros(2,int),np.zeros(2,int))
    levels=np.arange(q+1)
    if copy=='sharp':p=np.eye(1,q+1,q//2)[0]
    elif copy=='broken' and q==2:p=np.array([.5,0,.5])
    else:p=binom.pmf(levels,q,.5)
    v=np.zeros((q+2,2))
    v[0,0]=1
    v[1:,1]=np.sqrt(p)
    E=np.r_[0,q+2*levels] if copy!='sharp' else np.r_[0,np.full(q+1,2*q)]
    return v,np.array([0,q]),np.r_[0,np.full(q+1,q)],E
def system(labels,copy='fluctuating'):
    V,g,K,E=zip(*(site(q,copy) for q in labels))
    return tensor(V),joint(g),joint(K),joint(E)
def gate(w):
    U=np.zeros((len(w),len(w)),complex)
    for j in np.unique(w):
        loc=np.nonzero(w==j)[0]
        M=rng.normal(size=(len(loc),len(loc)))+1j*rng.normal(size=(len(loc),len(loc)))
        U[np.ix_(loc,loc)]=np.linalg.qr(M)[0]
    return U
def lift(U,V,g,K,E):
    W=np.eye(len(K),dtype=complex)
    for t in np.unique(g):
        loc=np.nonzero(g==t)[0]
        for e in np.unique(E):
            P=(E==e)[:,None]*V[:,loc]
            norms=np.linalg.norm(P,axis=0)
            if max(norms)<1e-14:continue
            assert np.ptp(norms)<tol
            R=P/norms
            W+=R@(U[np.ix_(loc,loc)]-np.eye(len(loc)))@R.T
    return W
def check(U,W,V,g,K,E):
    return max(norm(W@V-V@U),norm(W.conj().T@W-np.eye(len(W))),
        norm((K[:,None]-K)*W),norm((E[:,None]-E)*W))
def act(M,sites,dims,state):
    order=list(sites)+[i for i in range(len(dims)) if i not in sites]
    shape=np.array(dims)[order]
    a=state.reshape(dims).transpose(order).reshape(len(M),-1)
    return (M@a).reshape(shape).transpose(np.argsort(order)).ravel()
# Four modes with energies corresponding to angular labels 2,1,1,1 plus a bypass flag.
labels=[2,1,1,1,0]
choices=[(0,1,2),(2,3),(1,3),(0,2,3),(1,2),(0,3,1)]
cases=[]
for tag in ['sharp','fluctuating']:
    V,g,K,E=system(labels,tag)
    assert norm(V.T@V-np.eye(len(g)))<tol and norm(V.T@(E[:,None]*V)-np.diag(2*g))<tol
    var=np.diag(V.T@((E**2)[:,None]*V))-4*g*g
    assert norm(var-(0 if tag=='sharp' else g))<tol
    dims=[site(q,tag)[0].shape[0] for q in labels]
    for depth in (1,3,9,32,100):
        err=[]
        for repeat in range(4):
            s=rng.normal(size=len(g))+1j*rng.normal(size=len(g))
            s/=np.linalg.norm(s)
            a=V@s
            op=0.
            for i in range(depth):
                pick=choices[(i+repeat)%len(choices)]
                X=system([labels[j] for j in pick],tag)
                U=gate(X[1])
                W=lift(U,*X)
                op=max(op,check(U,W,*X))
                if i%3==0:
                    # Only the second value of an energy-degenerate flag sees the operation.
                    pick=(4,)+pick
                    U=np.kron(np.diag([1,0]),np.eye(len(U)))+np.kron(np.diag([0,1]),U)
                    W=np.kron(np.diag([1,0]),np.eye(len(W)))+np.kron(np.diag([0,1]),W)
                a=act(W,pick,dims,a)
                s=act(U,pick,[2]*5,s)
                err.append(norm(a-V@s))
            assert max(err+[op])<tol
            cases.append(dict(ledger=tag,depth=depth,run=repeat,state_error=max(err),gate_error=op,
                        purity=abs(np.vdot(a,a))**2,max_charge_variance=max(var)))
save('hiddenbill-data',cases)
# Direct local conversion, a phase, then the inverse.
scan=[]
for tag in ['sharp','fluctuating','broken']:
    V,g,K,E=system([2,1,1],tag)
    a=V[:,4]
    b=V[:,3]
    overlap=0
    P=np.eye(len(E))
    for e in np.unique(E):
        u=a*(E==e)
        v=b*(E==e)
        x=np.linalg.norm(u)
        y=np.linalg.norm(v)
        overlap+=x*y
        if x*y:
            u/=x
            v/=y
            P+=(1/sqrt(2)-1)*(np.outer(u,u)+np.outer(v,v))+(np.outer(v,u)-np.outer(u,v))/sqrt(2)
    assert norm(P@P.T-np.eye(len(P)))<tol and norm(P*(E[:,None]-E))<tol
    for t in np.linspace(0,2*pi,81):
        w=P.T@(np.exp(1j*t*(V[:,3]!=0))*(P@a))
        result=np.linalg.norm(w[V[:,4]!=0])**2
        # The high-first scan alone misses an unpaired sector populated only on low input.
        y=P.T@(np.exp(1j*t*(V[:,3]!=0))*(P@b))
        low=np.linalg.norm(y[V[:,3]!=0])**2
        assert abs(low-(.5+.5*np.cos(t/2)**2 if tag=='broken' else np.cos(t/2)**2))<tol
        assert abs(result-np.cos(t/2)**2)<tol
        scan.append(dict(tag=tag,phase=t,return_high=result,return_pair=low,alignment=overlap,ideal=np.cos(t/2)**2))
save('hiddenbill-fringe',scan)
# Compose lifts, compare to a lift after multiplication. Compare a local lift on
# spectator states with an arbitrary global extension of that same local gate.
V,g,K,E=system([2,1,1])
U=gate(g)
W=gate(g)
m=norm(lift(U@W,V,g,K,E)-lift(U,V,g,K,E)@lift(W,V,g,K,E))
V2,g2,K2,E2=system([2,1,1,1])
diff=lift(np.kron(U,np.eye(2)),V2,g2,K2,E2)-np.kron(lift(U,V,g,K,E),np.eye(3))
assert m<tol and norm(diff@V2)<tol and norm(diff)>.01
rho=np.outer(site(1)[0][:,1],site(1)[0][:,1])
save('hiddenbill-checks',[dict(composition=m,encoded=norm(diff@V2),unrestricted=norm(diff),
                   low_purity=np.trace(rho@rho))])
N=96
K=40000
obs=[]
for name,q in [('fixed',.98),('fluctuating',.52)]:
    counts=rng.binomial(N,q,K)
    err=binom.sf(71,N,q) if q<.7 else binom.cdf(71,N,q)
    se=sqrt(q*(1-q)/(N*K))
    assert abs(counts.mean()/N-q)<5*se and err<.001
    obs.append(dict(case=name,N=N,trials=K,threshold=72,adverse=q,mean=counts.mean()/N,se=se,
                     risk=err))
save('hiddenbill-trials',obs)
fig,(a,b)=figure('hiddenbill','The same optical circuit can preserve two different additive quantities',(10.9,3.95))
for tag,c,ls in [('sharp',blue,'-'),('fluctuating',orange,'--'),('broken',gray,':')]:
    r=[u for u in scan if u['tag']==tag]
    a.plot([u['phase']/pi for u in r],[u['return_pair'] for u in r],ls,color=c,label=tag)
a.set(xlabel='phase between two conversions (π units)',ylabel='probability low pair returns')
a.legend(fontsize=8,loc='lower right')
x=np.array([2,4,6])
b.bar(x-.21,[0,1,0],.42,color=blue,label='sharp')
b.bar(x+.21,[.25,.5,.25],.42,color=orange,label='fluctuating')
b.set(xticks=x,xlabel='extra conserved reading at double frequency',ylabel='probability')
b.legend(fontsize=8)
finish(fig,'hiddenbill')
