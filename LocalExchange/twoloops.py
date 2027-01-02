"""Coherent path reversal. Only the separate prediction reads the Gram matrix."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import pi,sqrt,cos,sin,log,exp
rng=np.random.default_rng(68019)
eps=1e-9
peak=1/256
cut=peak/2
bias=.0003
N=20000
def kl(q,p):return q*log(q/p)+(1-q)*log((1-q)/(1-p))
risk=max(exp(-N*kl(cut,p)) for p in [bias,peak-bias])
assert risk<.001
x=np.array([[0,1],[1,0]])
y=np.array([[0,-1j],[1j,0]])
z=np.diag([1,-1])
g=np.array([np.kron(x,np.eye(2)),np.kron(y,np.eye(2))]+[np.kron(z,t) for t in (x,y,z)])
def unit(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def dag(W):return W.conj().T
def power(W):return np.linalg.norm(W)**2
def prep(P):
    W=np.linalg.eigh(P)[1][:,len(P)//2:]
    return W/sqrt(W.shape[1])
def projectors(V,copies=False):
    F=(np.eye(4)+np.einsum('ij,jkl->ikl',V,g[:V.shape[1]]))/2
    if copies:F=np.array([np.kron(np.diag([1,0]),P)+np.kron(np.diag([0,1]),P.conj()) for P in F])
    return F
def gram(F):
    W=np.stack([prep(P) for P in F])
    return np.array([[2*power(Q@w)-1 for Q in F] for w in W])
def prop(F,word,W):
    for i in word:W=F[i]@W
    return W
def ports(F,W,phase=0.):
    a=prop(F,[2,1,0,3,1,0],W)
    b=prop(F,[3,1,0,2,1,0],W)*np.exp(1j*phase)
    dark=power((a-b)/2)
    bright=power((a+b)/2)
    assert abs(bright+dark-(power(a)+power(b))/2)<eps
    return dark,bright
def pathcheck(F,word):
    G=gram(F)
    W=prep(F[0])[None,:,:]
    p=np.array([1.])
    signs=np.array([1.])
    j=0
    for i in word:
        Q=F[i]@W
        W=np.stack([Q,W-Q],axis=1).reshape(-1,*W.shape[1:])
        factors=(1+G[i,j]*signs[:,None]*np.array([1,-1]))/2
        p=(p[:,None]*factors).reshape(-1)
        signs=np.tile([1,-1],len(signs))
        j=i
    obs=(abs(W)**2).sum((1,2))
    assert max(abs(obs-p))<eps and abs(obs.sum()-1)<eps
    return max(abs(obs-p))
def check(F):
    G=gram(F)
    det=np.linalg.det(G)
    pred=(1-G[0,1]**2)*det/256
    W=prep(F[0])
    a,b=ports(F,W)
    u=W@unit(W.shape[1])[:,[0]]*sqrt(W.shape[1])
    h,k=ports(F,u)
    assert -eps<=pred<=peak+eps
    assert max(abs(h-a),abs(k-b),abs(pred-a))<eps
    return a,b,det,pred
def record(name,V):
    F=projectors(V)
    a,b,det,pred=check(F)
    D=projectors(V,True)
    R=unit(8)
    Q=R@D@dag(R)
    assert np.max(abs(np.array(check(Q))-[a,b,det,pred]))<eps
    e=max(pathcheck(Q,w) for w in [[2,1,0,3,1,0],[3,1,0,2,1,0],[1,2,3,3,1,0,2,3,0]])
    return dict(case=name,det=det,dark=a,bright=b,total=a+b,proportion=a/(a+b) if a+b>eps else '',
                predicted=pred,max_path_error=e)
orth=np.eye(4)
flip=np.linalg.cholesky([[1,-1/3,-1/3,-1/3],[-1/3,1,-1/3,-1/3],
                          [-1/3,-1/3,1,1/3],[-1/3,-1/3,1/3,1]])
def tilt(t):
    V=np.eye(4)
    V[3]=[0,0,cos(t),sin(t)]
    return V
def random(d):
    V=rng.normal(size=(4,d))
    return V/np.linalg.norm(V,axis=1)[:,None]
data=[record('orthogonal',orth),record('complete reversal',flip),record('rank three',tilt(0)),
      record('opposite',np.stack([orth[0],-orth[0],orth[2],orth[3]])),
      record('tilted',tilt(pi/6)),record('generic',random(5))]
assert abs(data[1]['dark']-1/729)<eps and abs(data[1]['bright'])<eps
save('twoloops-data',data)
bulk=[]
for d in (2,3,4,5):
    tests=np.array([check(projectors(random(d))) for _ in range(350)])
    bulk.append(dict(d=d,count=len(tests),max_dark=max(tests[:,0]),err=max(abs(tests[:,0]-tests[:,3]))))
save('twoloops-axes',bulk)
grid=[]
for n in (15,51,159,500):
    angles=np.linspace(0,pi,n+1)
    vals=np.array([check(projectors(tilt(t)))[0] for t in angles])
    grid.append(dict(intervals=n,max_dark=vals.max(),deficit=peak-vals.max()))
save('twoloops-grid',grid)
# Absence of a recorded click along a path is distinct from coherent transport.
controls=[]
for case,V,phase,vis in [('rank three',tilt(0),0,1),('arm phase',tilt(0),pi/3,1),
                         ('orthogonal',orth,0,1),('dephased',orth,0,0),
                         ('dephased rank three',tilt(0),0,0)]:
    F=projectors(V)
    a,b=ports(F,prep(F[0]),phase)
    out=vis*a+(1-vis)*(a+b)/2
    controls.append(dict(case=case,relative_phase=phase,coherence=vis,dark=out,total=a+b))
assert abs(controls[1]['dark']-peak)<eps
save('twoloops-controls',controls)
trials=[]
for case,p in [('commuting',0.),('adverse null',bias),('orthogonal',peak),
               ('adverse alternative',peak-bias),('phase systematic',controls[1]['dark'])]:
    L=20000
    freq=rng.binomial(N,p,L)/N
    se=sqrt(p*(1-p)/(N*L))
    assert abs(freq.mean()-p)<5*se+eps
    trials.append(dict(case=case,N=N,blocks=L,expected=p,mean=freq.mean(),se=se,
                       rejected=(freq>cut).sum(),cut=cut,risk=risk))
save('twoloops-trials',trials)
fig,(a,b)=figure('twoloops','Two closed paths, two orders, one interference test',(10.3,3.85))
a.plot(angles*180/pi,vals*1000,color=blue,label="difference port")
a.plot(angles*180/pi,(1/64-vals)*1000,color=orange,label="sum port")
a.set(xlim=(0,180),xlabel="angle between C and D (degrees)",ylabel="power per 1,000 launched",ylim=(-.5,17))
a.legend(loc="center",fontsize=9)
loc=np.arange(3)
rows=[data[i] for i in (2,0,1)]
dark=1000*np.array([r['dark'] for r in rows])
bright=1000*np.array([r['bright'] for r in rows])
b.bar(loc,dark,color=blue,width=.58)
b.bar(loc,bright,bottom=dark,color=orange,width=.58)
b.set(xticks=loc,xticklabels=["same loops","orthogonal\naxes","full\nreversal"],ylim=(0,19),
      ylabel="power per 1,000 launched")
for i in loc:
    b.text(i,dark[i]+bright[i]+.4,f"{dark[i]:.2f} in blue",ha="center",fontsize=9)
finish(fig,'twoloops')
