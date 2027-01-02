"""One coherent rereading versus copying a route. NO shared physics code."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import pi,log,sin,exp
rng=np.random.default_rng(68021)
tol=1e-9
N=2000
target=.5*sin(pi/12)**2
cut=target/2
def risk(p):return exp(-N*(cut*log(cut/p)+(1-cut)*log((1-cut)/(1-p))))
assert max(risk(.001),risk(target-.001))<.001
def dag(A):return A.conj().T
def norm2(A):return np.linalg.norm(A)**2
def iso(n,d):return np.linalg.qr(rng.normal(size=(n,d))+1j*rng.normal(size=(n,d)))[0]
def herm(A):return (A+dag(A))/2
def labeled(F,W):
    return np.array([K@W for K in F])
def test(F,W):
    first=labeled(F,W)
    real=np.array([labeled(F,v) for v in first])
    copy=np.zeros_like(real)
    copy[0,0]=first[0]
    copy[1,1]=first[1]
    signal=(real-copy)/2
    bright=(real+copy)/2
    lost=norm2(real[0,1])+norm2(real[1,0])
    assert abs(norm2(signal)+norm2(bright)-1)<tol
    return norm2(signal),lost
def pair(P):return np.array([P,np.eye(len(P))-P])
def best(F,r=None):
    val,U=np.linalg.eigh(herm(F[0]-F[1]))
    Q=U[:,val>0] if r is None else U[:,len(val)-r:]
    return pair(Q@dag(Q))
def defect(F):
    I=np.eye(len(F[0]),dtype=complex)
    V=0*I
    for K in F:
        E=dag(K)@K
        V+=dag(K-E)@(K-E)+E-E@E
    return herm(V)
def audit(F):
    n=len(F[0])
    I=np.eye(n)
    W=I/np.sqrt(n)
    P=best(F)
    p,err=test(F,W)
    E=dag(F[0])@F[0]
    d=norm2(F-P)/n
    X=defect(F)
    assert abs(np.trace(X)/n-4*p)<tol and 4*p/9-tol<=d<=4*p+tol
    vals,U=np.linalg.eigh(E)
    A=U[:,vals>=.5]
    Q=pair(A@dag(A))
    S=sum(dag(K-L)@(K-L) for K,L in zip(F,Q))
    assert np.linalg.eigvalsh(herm(2*X-S)).min()>-tol
    v=iso(n,1)
    dark=test(F,v)[0]
    assert abs((dag(v)@X@v)[0,0]-4*dark)<tol
    # Minimal change required in trace to get the nominated rank.
    shift=abs(np.trace(E).real/n-.5)
    dh=norm2(F-best(F,n//2))/n
    assert dh<=4*p+4*shift+tol
    # Propagate each string at once. Compare an entire held-out length-five readout.
    L=M=W[None,:,:]
    for k in range(5):
        L=np.concatenate([K@L for K in F])
        M=np.concatenate([K@M for K in P])
    seq=norm2(L-M)
    tv=sum(abs((abs(L)**2).sum((1,2))-(abs(M)**2).sum((1,2))))/2
    assert seq<=25*d+tol and tv<=np.sqrt(seq)+tol
    return dict(p=p,repeat_error=err,d2=d,half_d2=dh,trace_shift=shift,
                seq2=seq,tv=tv,cert=4*p)
def phase(t):
    F=pair(np.diag([1.,1.,0.,0.])).astype(complex)
    F[0]*=np.exp(1j*t)
    return F
ref=phase(0)
turn=ref.copy()
turn[0,:2,:2]=np.array([[0,-1],[1,0]])
A=phase(pi/6)
impostor=ref*np.exp(2j*np.arcsin(np.sqrt(target)))
rows=[]
for name,F in [('perfect',ref),('phase',A),('internal turn',turn),
        ('common phase',impostor),('balanced constant',np.array([np.eye(4)]*2)/np.sqrt(2)),
        ('one port',pair(np.eye(4)))]:
    r=audit(F)
    if name in ('phase','common phase'):assert abs(r['p']-target)<tol
    if name in ('phase','balanced constant'):assert abs(r['cert']-r['d2'])<tol
    rows.append(dict(case=name,**r,restricted_dark=test(F,np.eye(4)[:,3:])[0]))
save('readtwice-data',rows)
sweep=[]
for n in [2,4,8,12]:
    F=pair(np.diag([1.]*(n//2)+[0.]*(n//2))).reshape(2*n,n)
    for t in (0.,.002,.03,.2,1.):
        values=[]
        for _ in range(90):
            M=np.linalg.qr((1-t)*F+t*iso(2*n,n))[0]
            # Undo arbitrary phases chosen by complex QR relative to the desired frame.
            c=np.diag(dag(M)@F)
            M=M*(c/abs(c))[None,:]
            V=M.reshape(2,n,n)
            R=iso(n,n)
            q=audit(V)
            v=audit(R@V@dag(R))
            assert max(abs(q[k]-v[k]) for k in ['p','d2','cert','half_d2'])<tol
            values.append(q)
        sweep.append(dict(dimension=n,perturbation=t,tries=len(values),
              max_power=max(q['p'] for q in values),worst_slack=min(q['cert']-q['d2'] for q in values),
              max_sequence_tv=max(q['tv'] for q in values)))
save('readtwice-random',sweep)
mesh=[]
V=iso(4,2).reshape(2,2,2)
opt=norm2(V-best(V,1))/2
for n in (8,32,128,512):
    a=np.arange(n+1)*pi/(2*n)
    b=np.exp(1j*np.arange(2*n)*pi/n)
    val=np.inf
    for z in a:
        vec=np.stack([np.full(len(b),np.cos(z)),np.sin(z)*b],axis=1)
        H=vec[:,:,None]*vec.conj()[:,None,:]
        dist=(abs(V[0]-H)**2+abs(V[1]-np.eye(2)+H)**2).sum((1,2))/2
        val=min(val,min(dist))
    assert val>=opt-tol
    mesh.append(dict(intervals=n,grid=val,opt=opt,excess=val-opt))
save('readtwice-grid',mesh)
samples=[]
for case,p in [('exact',0.),('systematic',.001),('phase',target),
                ('adverse',target-.001),('untracked reference',target)]:
    L=30000
    frac=rng.binomial(N,p,L)/N
    se=np.sqrt(p*(1-p)/(N*L))
    assert abs(frac.mean()-p)<5*se+tol
    samples.append(dict(case=case,trials=N,blocks=L,p=p,sim=frac.mean(),se=se,
                   rejected=sum(frac>cut),cut=cut,risk=max(risk(.001),risk(target-.001))))
save('readtwice-trials',samples)
fig,(a,b)=figure('readtwice','The label can repeat while the wave changes',(10,3.8))
ang=np.linspace(0,pi,161)
raw=np.array([test(phase(t),np.eye(4)/2) for t in ang])
a.plot(ang*180/pi,raw[:,0],color=blue,label='difference port')
a.plot(ang*180/pi,raw[:,1],color=orange,label='wrong repeated label')
a.scatter(30,target,color=green,zorder=5)
a.set(xlim=(0,180),ylim=(-.03,.54),xlabel='extra phase on one route (degrees)',ylabel='fraction of launches')
a.legend(fontsize=8)
zz=np.array([norm2(phase(t)-best(phase(t)))/4 for t in ang])
b.fill_between(ang*180/pi,raw[:,0]*4/9,raw[:,0]*4,color=blue,alpha=.18,label='allowed range')
b.plot(ang*180/pi,zz,color=blue,label='nearest projection pair')
b.set(xlim=(0,180),ylim=(-.07,2.2),xlabel='extra phase on one route (degrees)',ylabel='mean squared amplitude error')
b.legend(fontsize=8)
finish(fig,'readtwice')
