"""Worst-case bin error from stationary cost and known calibration labels."""
from common import np,save,figure,finish,blue,green,orange,gray
rng=np.random.default_rng(71025)
name='binerror'
tol=1e-10

def top(M):
    return np.linalg.eigvalsh(M)[-1]

def unitary(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]

def gaps(a):
    x=np.unique(a)
    return np.array([min(abs(x[x!=v]-v))/2 for v in a])

def evaluate(a,b,W,weights):
    # b are reported exponential readings. Split the dilation rows into bins.
    d=len(a)
    assert np.linalg.norm(W.conj().T@W-np.eye(d))<tol
    labels=np.unique(a)
    idx=np.argmin(abs(b[:,None]-labels),axis=1)
    P=[np.diag((a==x).astype(float)) for x in labels]
    N=[W[idx==j].conj().T@W[idx==j] for j in range(len(P))]
    J=np.eye(d)
    L=sum((J-p)@m@(J-p) for p,m in zip(P,N))
    K=np.trace(L).real
    misses=sum(p@(J-m)@p for p,m in zip(P,N))
    assert abs(K-np.trace(misses).real)<tol
    square=(weights[None,:]*abs(W)**2*(a[None,:]-b[:,None])**2).sum()
    small=min(weights*gaps(a)**2)
    assert square>=K*small-tol
    qprob,score=[],[]
    for q,prob in enumerate((.25,.5,.25)):
        passed=abs(W)**2@(weights*a**q)
        qprob.extend(prob*np.r_[max(0.,1-passed.sum()),passed])
        score.extend((-1)**q*(np.r_[0.,b**(2-q)]-.5))
    qprob=np.array(qprob)
    score=np.array(score)
    assert abs(qprob@score-square/4)<tol
    data=dict(square=square,weight_min=small,total=K,leak=top(L),
              label_bound=min(1.,np.sqrt(max(0.,K))),score_bound=min(1.,np.sqrt(square/small)))
    return P,N,L,data,qprob/qprob.sum(),score

def reference(P,N,L,count):
    d=len(L)
    m=3
    best=0.
    highest=0.
    for _ in range(count):
        U=[unitary(m)[:,:rng.integers(1,m)] for _ in P]
        tests=[u@u.conj().T for u in U]
        F=sum(np.kron(p,t) for p,t in zip(P,tests))
        E=sum(np.kron(n,t) for n,t in zip(N,tests))
        J=np.eye(m*d)
        H=J-F
        residual=(F-E)@(F-E)+E-E@E
        assert np.linalg.norm(residual-(F@(J-E)@F+H@E@H))<tol
        assert top(residual)<=top(L)+tol
        upper=max(abs(np.linalg.eigvalsh(F-E)))
        highest=max(highest,upper)
        # Purification with arbitrary Schmidt coefficients. Optimize the binary
        # reference decision in each label by its positive spectral subspace.
        x=rng.normal(size=(d,m))+1j*rng.normal(size=(d,m))
        x/=np.linalg.norm(x)
        effects=[x.T@(p-n).T@x.conj() for p,n in zip(P,N)]
        dist=sum(abs(np.linalg.eigvalsh(delta)).sum()/2 for delta in effects)
        assert dist**2<=top(L)+tol
        best=max(best,dist)
    return dict(best_input=best,best_test=highest)

def binary(r,kind):
    c=np.sqrt(1-r*r)
    W=np.array([[c,r],[-r,c]])
    a=np.array([1.,.25])
    b=a.copy()
    if kind=='stochastic':
        W=np.vstack([c*np.eye(2),r*np.fliplr(np.eye(2))])
        b=np.tile(a,2)
    P,N,L,data,p,z=evaluate(a,b,W,np.ones(2)/2)
    exact=max(abs(np.linalg.eigvalsh(P[0]-N[0])))
    assert abs(exact-(r if kind=='rotated' else r*r))<tol
    assert exact**2<=top(L)+tol
    return dict(kind=kind,amplitude=r,exact=exact,**data),p,z

data=[]
trials=[]
for kind in ('rotated','stochastic'):
    for r in [0.,.01,.1,.2,.4]:
        row,p,z=binary(r,kind)
        data.append(row)
        for n in [640000,64000000]:
            avg=rng.multinomial(n,p)@z/n
            se=np.sqrt((p@z**2-(p@z)**2)/n)
            m=n//160000
            k=rng.binomial(m,r*r)
            assert abs(avg-p@z)<5*se+tol
            assert abs(k/m-r*r)<5*np.sqrt(r*r*(1-r*r)/m)+tol
            trials.append(dict(kind=kind,r=r,n=n,mean=avg,predicted=p@z,se=se,
                               filtered=int(avg<.00035),direct_n=m,wrong=k,direct=int(k==0)))
save(name+'-data',data)
save(name+'-trials',trials)

mult=[]
a=np.array([1.,.65,.65,.19,.09])
d=len(a)
g=gaps(a)
opt=g**-2/sum(g**-2)
worst=np.full(d,(1-1.e-6)/(d-1))
worst[-1]=1.e-6
u=unitary(d)
h=u@np.diag(np.linspace(-1.,1.,d))@u.conj().T
v,eig=np.linalg.eigh(h)
rot=eig@np.diag(np.exp(.04j*v))@eig.conj().T
cases={'misaligned':(rot,a),'general':(np.vstack([np.sqrt(.999)*rot,np.sqrt(.001)*u]),
                       np.r_[a,[.8,.58,.22,.21,.12]]),
       'blind':(np.eye(d),np.r_[a[:-1],a[-2]]),
       'near_edge':(np.eye(d),np.r_[a[:-1],(a[-2]+a[-1])/2+1e-8])}
for case,(W,b) in cases.items():
    for design,w in [('uniform',np.ones(d)/d),('gaps',opt),('rare',worst)]:
        P,N,L,out,_,_=evaluate(a,b,W,w)
        res=reference(P,N,L,80)
        if case=='near_edge' and design=='gaps':
            assert abs(out['square']/out['weight_min']-out['total'])<1e-6
        if case=='blind' and design=='rare':
            assert abs(out['square']-1.e-8)<tol and abs(top(L)-1.)<tol
        mult.append(dict(case=case,design=design,**out,**res))
save(name+'-many',mult)
assert min(g*g*opt)>min(g*g/d)
a0=.2**2*(.375**2/2)/4
margin=a0-.0001-.00035
risk1=np.exp(-2*64000000*margin**2)
risk2=(1-(.2**2/2-.0001))**400
assert risk1+risk2<.001
save(name+'-cost',[dict(target=.2,min_score=a0,filtered=risk1,direct=risk2,combined=risk1+risk2,
     filtered_miss_perfect=np.exp(-2*64000000*(.00035-.0001)**2),
     direct_miss_perfect=1-.9999**400)])
fig,(l,r)=figure(name,'The same calibration mistakes can hide different risks',(11.2,4.25))
x=np.linspace(.0001,.16,201)
l.plot(x,np.sqrt(x),color=blue,label='Rotated basis')
l.plot(x,x,color=orange,label='Classical flips')
l.plot(x,np.sqrt(2*x),ls='--',color=gray,label='Bound from labels')
l.set(title='Error on the worst input',xlabel='Fraction wrong on known levels',ylabel='Distinguishability')
l.legend(fontsize=8)
y=np.logspace(-7,-2,200)
for w,col,lab in [(np.ones(d)/d,blue,'Uniform'),(opt,green,'Weighted by gaps'),(worst,orange,'One rare level')]:
    r.semilogx(y,np.minimum(1.,np.sqrt(4*y/min(w*g*g))),color=col,label=lab)
r.set(title='Five dimensions, four energy bins',xlabel='Upper limit on mean signed score',ylabel='Guaranteed upper bound')
r.legend(fontsize=8,loc='lower right')
finish(fig,name)
