"""Trace the memory or expand the output from two independent endpoint bases."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import schur
from math import pi,sqrt,exp
from functools import reduce
rng=np.random.default_rng(68025)
eps=1e-9
N=380
cut=.86
risk=exp(-2*N*.1**2)
assert risk<.001
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Z=np.diag([1,-1])
H=(X+Z)/sqrt(2)
Y=np.array([[0,-1j],[1j,0]])
gates=np.stack([H,H@Z])
def dag(A):return A.conj().T
def tensor(*v):return reduce(np.kron,v)
def unit(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def run(V,W=None):
    d=len(V[0][0])
    if W is None:W=np.eye(d)/sqrt(d)
    M=W[None,:,:]
    for A,B in V:
        M=np.stack([A@M,B@M],axis=1).reshape(-1,d,d)/sqrt(2)
    L=M.reshape(2**len(V),-1)
    return L@dag(L)
def expval(r,*s):return np.trace(r@tensor(*s)).real
def endpoints(V):
    n=len(V)
    A,B=V[0]
    C,D=V[-1]
    d=len(A)
    S,U=schur(B@dag(A),output='complex')
    T,W=schur(dag(C)@D,output='complex')
    R=np.zeros((2**n,2**n),complex)
    for i,s in enumerate(np.diag(S)):
        for j,t in enumerate(np.diag(T)):
            f,l=np.array([1,s])/sqrt(2),np.array([1,t])/sqrt(2)
            if n==2:
                m=np.vdot(W[:,j],U[:,i])
            else:
                m=np.array([np.vdot(W[:,j],K@U[:,i]) for K in V[1]])/sqrt(2)
            vec=tensor(f,m,l)
            R+=np.outer(vec,vec.conj())/d
    return R
rows=[]
for n in [2,3]:
    for d in [1,2,3,5]:
        errs=[]
        for _ in range(80):
            V=[np.stack([unit(d),unit(d)]) for _ in range(n)]
            R=run(V)
            U=unit(d)
            err=np.linalg.norm(R-endpoints(V))
            basis=np.linalg.norm(R-run([U@v@dag(U) for v in V]))
            assert max(err,basis)<eps
            errs.append([err,basis])
        rows.append(dict(n=n,d=d,tries=len(errs),max_decomposition=max(z[0] for z in errs),
                         max_basis=max(z[1] for z in errs)))
save('firstfour-endpoints',rows)
# An independent cluster chain with end dephasing, then one H on each mode.
def cluster(n):
    vec=np.ones(2**n)/sqrt(2**n)
    for j in range(len(vec)):
        vec[j]*=(-1)**((j&(j>>1)).bit_count())
    rho=np.outer(vec,vec)
    for i in (0,n-1):
        gate=tensor(*[Z if k==i else I for k in range(n)])
        rho=(rho+gate@rho@gate)/2
    U=tensor(*[H]*n)
    return U@rho@dag(U)
def ppt(r,b,n):
    return min(np.linalg.eigvalsh(r.reshape([2]*2*n).swapaxes(b,b+n).reshape(r.shape)))
data=[]
for n in range(2,8):
    r=run([gates]*n)
    err=np.linalg.norm(r-cluster(n))
    assert err<eps
    vals=[expval(r,*([I]*i+[X,Z,X]+[I]*(n-i-3))) for i in range(n-2)]
    assert not vals or min(vals)>1-eps
    data.append(dict(n=n,first=vals[0] if vals else '',second=vals[1] if n>=4 else '',
              min_partial_transpose=ppt(r,1,n),cluster_error=err))
save('firstfour-data',data)
controls=[]
def stats(name,r,n):
    a=expval(r,X,Z,X,*[I]*(n-3))
    b=expval(r,I,X,Z,X) if n==4 else expval(r,Z,X,I)
    controls.append(dict(case=name,n=n,xzx=a,other=b,score=(2+a+b)/4,min_ppt=ppt(r,1,n)))
stats('mixed start',run([gates]*3),3)
plus=H[:,0]
stats('polarized start',run([gates]*3,np.outer(plus,plus)),3)
assert abs(controls[-1]['score']-1)<eps
stats('mixed start',run([gates]*4),4)
biased=(np.eye(16)+tensor(X,Z,X,I))/16
assert np.linalg.norm(biased.reshape(8,2,8,2).trace(axis1=1,axis2=3)-run([gates]*3))<eps
stats('biased middle',biased,4)
corr=np.zeros((16,16),complex)
for _ in range(100):
    phases=np.cumsum(rng.uniform(-1,1,4))
    v=tensor(*[np.array([1,np.exp(1j*x)])/sqrt(2) for x in phases])
    corr+=np.outer(v,v.conj())/100
stats('correlated phases',corr,4)
save('firstfour-controls',controls)
grid=[]
for m in [9,31,107,400]:
    # The two endpoints have X=1. Independently offset angular grids on the middle two.
    angles=np.linspace(0,pi/2,m+1)
    tilted=(np.arange(m)+.5)*pi/(2*m)
    score=(2+np.outer(np.cos(angles),np.sin(tilted))+np.outer(np.sin(angles),np.cos(tilted)))/4
    assert score.max()<=.75+eps
    grid.append(dict(intervals=m,optimum=score.max(),gap=.75-score.max()))
save('firstfour-grid',grid)
trials=[]
for name,p in [('phase',.5),('product optimum',.75),('adverse product',.76),
           ('ideal',1.),('adverse ideal',.96),('biased triple',.75)]:
    L=30000
    freq=rng.binomial(N,p,L)/N
    se=sqrt(p*(1-p)/(N*L))
    assert abs(freq.mean()-p)<5*se+eps
    trials.append(dict(case=name,expected=p,batches=L,N=N,mean=freq.mean(),se=se,
          rejected=sum(freq>cut),cut=cut,risk=risk))
save('firstfour-trials',trials)
fig,(a,b)=figure('firstfour','The third pulse tests phase noise. The fourth tests separability.',(10.4,3.95))
xx=np.arange(3)
a.bar(xx,[.5,.75,1.],color=[gray,orange,blue],width=.64)
a.axhline(cut,color=green,ls='--',label='test threshold')
a.set(xticks=xx,xticklabels=['random\nphases','all product\nmixtures','one mixed\nmemory'],ylim=(0,1.2),
      ylabel='highest mean score')
a.legend(loc="upper left",fontsize=8)
ang=np.linspace(0,pi/2,240)
b.plot(np.cos(ang)**2,np.sin(ang)**2,color=orange,label='product frontier')
b.fill_between(np.cos(ang)**2,0,np.sin(ang)**2,color=orange,alpha=.14)
b.scatter([1,1,0],[1,0,0],c=[blue,orange,gray],s=58,zorder=3)
b.text(.96,1,'four pulses',ha='right',va='center')
b.text(.92,.05,'one triple imitated',ha='right',fontsize=9)
b.set(xlim=(-.06,1.1),ylim=(-.07,1.12),xlabel='mean XZX on pulses 1–3',ylabel='mean XZX on pulses 2–4')
b.legend(fontsize=8,loc='center left')
finish(fig,'firstfour')
