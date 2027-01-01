"""Signed exchange, passive optics, and a decoder without an outgoing flag."""
import itertools
from common import np,save,figure,finish,blue,orange,green,gray
rng=np.random.default_rng(73013)
name='signswap'
data,checks,controls,trial,power=[],[],[],[],[]
I=np.eye(2)
paulis=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1.])]
bell=I.ravel()/np.sqrt(2)
def state(v):
    return np.outer(v,v.conj())
def norm1(A):
    return np.linalg.svd(A,compute_uv=False).sum()
def law(q,c):
    return (1+q+2*c)/4
def optics(r):
    # One photon at most in each arm, r modes in each. Include bunching.
    K=np.kron(np.array([[1.,1.],[1.,-1.]])/np.sqrt(2),np.eye(r))
    slots=[()]+[(j,) for j in range(2*r)]+list(itertools.combinations_with_replacement(range(2*r),2))
    V=np.zeros((len(slots),(r+1)**2))
    for j,k in itertools.product(range(r+1),repeat=2):
        inp=([j-1] if j else [])+([r+k-1] if k else [])
        col=j*(r+1)+k
        for row,s in enumerate(slots):
            if len(s)!=len(inp):
                continue
            if len(s)==0:
                V[row,col]=1.
            elif len(s)==1:
                V[row,col]=K[s[0],inp[0]]
            else:
                a,b=inp
                l,m=s
                V[row,col]=(K[l,a]*K[m,b]+K[m,a]*K[l,b])/np.sqrt(1+int(l==m))
    assert np.linalg.norm(V.T@V-np.eye((r+1)**2))<1e-9
    P=np.array([(-1)**sum(i>=r for i in s) for s in slots])
    D=np.array([sum(1 if i<r else -1 for i in s) for s in slots])
    return V,P,D
BS={r:optics(r) for r in range(1,5)}
def make(q,A,B):
    # Input, A, B, marker. Both occupied spaces have r dimensions.
    r,m=A.shape
    V=np.zeros((2,r+1,r+1,m),complex)
    V[0,0,0,0]=1
    V[1,1:,0,:]=np.sqrt(q)*A
    V[1,0,1:,:]=np.sqrt(1-q)*B
    return V
def project(V):
    Z=V.reshape(2,-1)
    assert np.linalg.norm(Z@Z.conj().T-I)<1e-9
    return V.reshape(2,V.shape[1],-1)
def run(V,rows,tag):
    V=project(V)
    r=V.shape[1]-1
    def ch(A):
        return np.einsum('ab,aim,bjm->ij',A,V,V.conj())
    rho=ch(np.diag([0.,1.]))
    q=np.trace(rho[1:,1:]).real
    v=ch(np.array([[0,0],[1.,0]]))[1:,0]
    c=np.linalg.norm(v)
    w=np.linalg.norm(rho[1:,0])
    upper=.25+sum(norm1(ch(P)) for P in paulis)/8
    # Keep one bright direction coherent. Send every other occupied direction to 1.
    u=v/c if c>1e-13 else np.eye(r)[0]
    L=np.zeros((2,r+1),complex)
    L[0,0]=1.
    L[1,1:]=u.conj()
    dec=[L]
    for z in np.eye(r)-state(u):
        dec.append(np.outer([0.,1.],np.r_[0.,z]))
    assert np.linalg.norm(sum(D.conj().T@D for D in dec)-np.eye(r+1))<1e-9
    mem=V.reshape(2*(r+1),-1)/np.sqrt(2)
    A=mem@mem.conj().T
    out=sum(np.kron(I,D)@A@np.kron(I,D.conj().T) for D in dec)
    F=(bell@out@bell).real
    U,parity,diff=BS[r]
    exchange=par=first=0.
    for s,t in itertools.product([-1,1],repeat=2):
        a,b=[ch(state(np.array([1,x])/np.sqrt(2))) for x in (s,t)]
        pair=np.kron(a,b)
        probs=np.diag(U@pair@U.T).real
        exchange+=s*t*np.trace(a@b).real/4
        par+=s*t*parity@probs/4
        first+=s*t*diff@probs/4
    # Optional signed exchange on the response to 1 and a local sign rotation.
    R=np.diag([1]+[-1]*r)
    residual=np.trace(rho@rho-rho@R@rho@R).real/4
    error=max(abs(exchange-par),abs(first-par),abs(exchange-c*c/2),abs(F-law(q,c)),
              abs(residual-w*w),upper-F-w/4,F-upper)
    if w<1e-12:
        error=max(error,abs(upper-F))
    assert error<1e-9
    rows.append(dict(case=tag,modes=r,q=q,coherence=c,swap=exchange,parity=par,
                     intensity=first,decoder=F,upper=upper,offdiag=w,error=error))
def arr(r,m):
    v=rng.normal(size=(r,m))+1j*rng.normal(size=(r,m))
    return v/np.linalg.norm(v)
for r in range(1,5):
    for j in range(18):
        x=make(rng.random(),arr(r,4),arr(r,4))
        run(x,checks,'first')
        run(x.swapaxes(1,2),checks,'second')
def design(q,z,phase=0.):
    return make(q,np.array([[z,np.sqrt(1-z*z)]])*np.exp(1j*phase),np.array([[1.,0.]]))
for q in (0.,.3,.7,1.):
    for z in np.linspace(0,1,21):
        run(design(q,z,.35),data,'vary_tag')
for q in (.25,.7):
    X=np.zeros((2,2,2),complex)
    X[0,0,0]=1
    X[1,:,1]=np.sqrt([1-q,q])
    run(X,controls,'offblock')
    # Optimal discrimination followed by preparing the guessed label.
    H=np.diag([1.,0.])-state(X[1,:,1])
    P=state(np.linalg.eigh(H)[1][:,-1])
    achieved=(P[0,0]+X[1,:,1]@(I-P)@X[1,:,1]).real/4
    assert abs(achieved-controls[-1]['upper'])<1e-9
for phase in (0.,1.,np.pi):
    run(design(.7,.8,phase),controls,'phase')
for loss in (0.,.1,.5,1.):
    run(design(.7*(1-loss),.8),controls,'passive_loss')
# Pair statistics of matched and correlated independent-phase controls.
q=.7
z=.8
def overlap(s,t,correlated):
    # +/- global signs averaged individually or using one sign for both.
    total=0.
    for h,k in itertools.product([-1,1],repeat=2):
        if correlated and h!=k:
            continue
        A=[]
        for i in [s*h,t*k]:
            V=project(design(q,z))
            a=(V[0]+i*V[1])/np.sqrt(2)
            A.append(a@a.T.conj())
        total+=np.trace(A[0]@A[1]).real/(2 if correlated else 4)
    return total
vals=[]
for correlated in [False,True]:
    z2=sum(s*t*overlap(s,t,correlated)/4 for s,t in itertools.product([-1,1],repeat=2))
    assert abs(z2-(q*z*z/2 if correlated else 0.))<1e-9
    vals.append(dict(case='shared' if correlated else 'independent',pair=z2,
                     inferred=law(q,np.sqrt(2*z2)),single_actual=law(q,0.)))
def radii(n):
    e=np.sqrt(np.log(6/.001)/(2*n))
    return e+.002,2*e+.004,e+.003
def predicted(a,s):
    return law(np.clip(a,0,1),np.sqrt(2*np.clip(s,0,.5)))
for n in (5000,100000):
    occ=rng.binomial(n,q)/n
    dq,ds,df=radii(n)
    for label,amplitude,shared in [('intact',z,False),('orthogonal',0.,False),('shared',z,True)]:
        s,t=2*rng.integers(0,2,size=(2,n))-1
        x=project(design(q,amplitude))
        states=[(x[0]+sign*x[1])/np.sqrt(2) for sign in (-1,1)]
        matrices=[a@a.conj().T for a in states]
        means=np.zeros(n)
        for j,k in itertools.product([0,1],repeat=2):
            a,b=2*j-1,2*k-1
            val=overlap(a,b,True) if shared else np.trace(matrices[j]@matrices[k]).real
            means[(s==a)&(t==b)]=val
        W=np.where(rng.random(n)<(1+means)/2,1,-1)
        measured=np.mean(s*t*W)
        F=law(q,0. if shared else amplitude*np.sqrt(q))
        obs=rng.binomial(n,F)/n
        m=q*amplitude**2/2
        assert abs(measured-m)<5*np.sqrt((1-m**2)/n)+.0001
        for u,v in [(occ,q),(obs,F)]:
            assert abs(u-v)<5*np.sqrt(v*(1-v)/n)+.0001
        lo,hi=predicted(occ-dq,measured-ds),predicted(occ+dq,measured+ds)
        trial.append(dict(n=n,case=label,occupation=occ,signed=measured,lower=lo,upper=hi,
                     bell=obs,bell_low=obs-df,bell_high=obs+df,reject=int(obs+df<lo or obs-df>hi)))
for n in (500,1000,2000,5000,10000,20000,50000,100000):
    dq,ds,df=radii(n)
    lo=predicted(q-2*dq,q*z*z/2-2*ds)
    hi=law(q,0.)+2*df
    power.append(dict(n=n,channel_uses=4*n,floor=lo,shared_max=hi,power=.999 if lo>hi else 0.))
for tag,rows in [('data',data),('checks',checks),('controls',controls),('shared',vals),
                 ('trials',trial),('power',power)]:
    save(name+'-'+tag,rows)
fig,(ax,bx)=figure(name,'How much phase can one port return?',(10.4,4.1))
for p,c in [(.3,orange),(.7,blue),(1.,green)]:
    r=[a for a in data if abs(a['q']-p)<1e-9]
    ax.plot([a['swap'] for a in r],[a['decoder'] for a in r],color=c,label=f'Occupied {p:.0%}',lw=2)
ax.set(xlabel='Average signed exchange',ylabel='Best Bell return',ylim=(.22,1.04))
ax.legend(fontsize=9)
for j,r in enumerate(trial[-3:]):
    bx.vlines(j-.065,r['lower'],r['upper'],color=blue,lw=10,label='Pair prediction' if not j else '')
    bx.vlines(j+.065,r['bell_low'],r['bell_high'],color=orange,lw=10,label='Single return' if not j else '')
bx.set_xticks([0,1,2],['Stable phase','Orthogonal tag','Shared sign'])
bx.set(xlim=(-.36,2.36),ylim=(.3,.92),ylabel='Return interval')
bx.legend(ncols=2,loc='upper center',fontsize=9)
finish(fig,name)
