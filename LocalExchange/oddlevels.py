"""Measure a singlet on the emitted pair. All internal states are traced out."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import exp,sqrt,pi,cos
from scipy.linalg import block_diag
rng=np.random.default_rng(68024)
eps=1e-9
N=1700
cut=7/16
risk=exp(-2*N*(cut-.375-.015)**2)
assert risk<.001
def dag(A):return A.conj().T
def unit(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def p2(A):return np.linalg.norm(A)**2
def limit(r):return .5 if r%2==0 else (1+cos(pi/r))/4
def pair(r):
    k=r//2
    return np.stack([np.roll(np.eye(r),1,axis=0),np.diag(np.exp(2j*pi*k*np.arange(r)/r))])
def train(V,W,n,last=None):
    r=len(W)
    psi=W[None,:,:]
    for j in range(n):
        gates=last if j==n-1 and last is not None else V
        psi=np.einsum('xab,sbr->sxar',gates,psi).reshape(-1,r,r)/sqrt(2)
    mat=psi.reshape(2**n,-1)
    return mat@dag(mat)
def detect(rho):
    b=np.array([0,1,-1,0])/sqrt(2)
    return (b@rho@b).real
def audit(V):
    r=V.shape[-1]
    W=np.eye(r)/sqrt(r)
    a=detect(train(V,W,2))
    A,B=V
    S=dag(A@B)@B@A
    assert abs(np.linalg.det(S)-1)<eps
    assert abs((1-np.trace(S).real/r)/4-a)<eps and a<=limit(r)+eps
    return a
rows=[]
for r in range(1,13):
    P=pair(r)
    peak=audit(P)
    assert abs(peak-limit(r))<eps
    U=unit(r)
    assert abs(audit(U@P@dag(U))-peak)<eps
    sample=[audit(np.stack([unit(r),unit(r)])) for _ in range(150)]
    marg=train(P,np.eye(r)/sqrt(r),1)
    final=train(P,np.eye(r)/sqrt(r),7)
    assert p2(final)>=1/r**2-eps
    rows.append(dict(multiplicity=r,limit=limit(r),clock_shift=peak,one_purity=p2(marg),
                    max_random=max(sample),seven_purity=p2(final),floor=1/r**2))
save('oddlevels-data',rows)
search=[]
for n in [17,47,151,512]:
    # Independent three-phase det=1 grid.
    x=np.arange(n)*2*pi/n
    score=(1-(np.cos(x)[:,None]+np.cos(x)[None,:]+np.cos(x[:,None]+x[None,:]))/3)/4
    assert np.max(score)<=.375+eps
    search.append(dict(intervals=n,maximum=np.max(score),gap=.375-np.max(score)))
save('oddlevels-grid',search)
temp=[]
ranks=[1,2,3]
levels=np.array([0.,1.,1.7])
V=np.stack([block_diag(*(pair(r)[i] for r in ranks)) for i in range(2)])
H=np.diag(np.repeat(levels,ranks))
assert max(np.linalg.norm(A@H-H@A) for A in V)<eps
for beta in np.linspace(0,6,61):
    p=ranks*np.exp(-beta*levels)
    p=p/p.sum()
    W=np.diag(np.sqrt(np.repeat(p/ranks,ranks)))
    a=detect(train(V,W,2))
    floor=sum((p/ranks)**2)
    for A in V:
        assert np.linalg.norm(A@W@W@dag(A)-W@W)<eps
    assert abs(a-sum(x*limit(r) for r,x in zip(ranks,p)))<eps
    p7=p2(train(V,W,7))
    assert p7>=floor-eps
    temp.append(dict(beta_gap=beta,single=p[0],double=p[1],triple=p[2],singlet=a,
                     purity_floor=floor,seven_purity=p7))
save('oddlevels-temperature',temp)
# Even a one-dimensional device can switch the sign between contacts.
scalar=pair(1)
flip=scalar.copy()
flip[1]*=-1
fake=detect(train(scalar,np.eye(1),2,flip))
assert abs(fake-.5)<eps
# Fair random opposite phases can also match the marginal states.
fair=(train(scalar,np.eye(1),2,flip)+train(flip,np.eye(1),2,scalar))/2
stationary=train(pair(2),np.eye(2)/sqrt(2),2)
def corr(rho):
    X=np.array([[0,1],[1,0]])
    Z=np.diag([1,-1])
    return dict(singlet=detect(rho),one_purity=p2(np.trace(rho.reshape(2,2,2,2),axis1=1,axis2=3)),
          xx=np.trace(rho@np.kron(X,X)).real,zz=np.trace(rho@np.kron(Z,Z)).real)
controls=[]
for tag,m in [('static',train(scalar,np.eye(1),2)),('drift',fair),('doublet',stationary),
              ('fresh tags',np.eye(4)/4)]:
    controls.append(dict(case=tag,**corr(m)))
save('oddlevels-controls',controls)
trials=[]
for tag,m in [('triplet',.375),('adverse triplet',.39),('doublet',.5),
              ('adverse doublet',.485),('drift',fake),('fresh tags',.25)]:
    L=20000
    samples=rng.binomial(N,m,L)/N
    se=sqrt(m*(1-m)/(L*N))
    assert abs(samples.mean()-m)<5*se+eps
    trials.append(dict(case=tag,expected=m,N=N,batches=L,sim=samples.mean(),se=se,
                       rejected=sum(samples>cut),cut=cut,risk=risk))
save('oddlevels-trials',trials)
fig,(a,b)=figure('oddlevels','What two pulses can reveal about an energy level',(10.1,3.75))
a.bar([v['multiplicity'] for v in rows],[v['limit'] for v in rows],
    color=[blue if v['multiplicity']%2==0 else orange for v in rows])
a.axhline(cut,color=gray,ls='--',label="single/triple test threshold")
a.set(xlabel='states at the same energy',ylabel='maximum antisymmetric fraction',xticks=range(1,13),ylim=(0,.62))
a.legend(fontsize=8)
for name,c,label in [('double',blue,'doublet weight'),('triple',orange,'triplet weight'),('singlet',green,'antisymmetric fraction')]:
    b.plot([v['beta_gap'] for v in temp],[v[name] for v in temp],color=c,label=label)
b.set(xlabel='first gap / thermal energy',ylabel='fraction of launches',xlim=(0,6),ylim=(0,.62))
b.legend(fontsize=8)
finish(fig,'oddlevels')
