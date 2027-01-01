"""Compare direct conditional amplitudes, measurement noise and the signed score."""
from common import np,save,figure,finish,blue,orange,green,gray

rng=np.random.default_rng(71024)
name='quietoperator'
tol=1e-10

def meter(t):
    # rows are the two measurement bras
    return np.array([[1.,t],[-t,1.]])/np.hypot(1,t)

def paths(a,W,b,X):
    # X columns form a subnormalized pure state ensemble
    p=[]
    z=[]
    for q,w in enumerate([.25,.5,.25]):
        u=X.copy()
        miss=0.
        for _ in range(q):
            miss+=np.linalg.norm(np.sqrt(1-a)[:,None]*u)**2
            u=np.sqrt(a)[:,None]*u
        probs=np.sum(np.abs(W@u)**2,axis=1)
        p.extend(w*np.r_[miss,probs])
        z.extend((-1)**q*(np.r_[0.,b**(2-q)]-.5))
    p,z=np.array(p),np.array(z)
    assert min(p)>=0 and abs(p.sum()-1)<tol
    return p,z

def check(case,a,W,b,X):
    rho=X@X.T.conj()
    assert np.linalg.norm(W.T.conj()@W-np.eye(len(a)))<tol
    A,D=np.diag(a),np.diag(np.sqrt(a))
    B=W.T.conj()@np.diag(b)@W
    C=W.T.conj()@np.diag(b*b)@W
    def avg(op):
        return np.trace(rho@op).real
    observed=avg(C-2*D@B@D+A@A)
    noise=avg(C-B@B+(A-B)@(A-B))
    diff=D@B-B@D
    correction=avg(D@diff-diff@D)
    p,z=paths(a,W,b,X)
    norm=np.linalg.norm((np.diag(b)@W-W@A)@X)**2
    assert max(abs(p@z*4-observed),abs(noise-norm),abs(observed-noise-correction))<tol
    return dict(case=case,mean=p@z,operator=observed,noise=noise,correction=correction)

def twirl(X,levels,k):
    return np.hstack([np.exp(-2j*np.pi*j*np.array(levels)[:,None]/k)*X
                      for j in range(k)])/np.sqrt(k)

a=np.array([1.,.25])
X=np.ones((2,1))/np.sqrt(2)
I=np.eye(2)/np.sqrt(2)
b=np.array([.5,.125])
U=meter(-1/3)
cases={
    'perfect':(a,meter(0),a,X),
    'negative':(a,meter(-1/6),a,X),
    'false_zero':(a,U,a,X),
    'no_phase':(a,U,a,I),
    'blind':(a,np.eye(2),np.ones(2),np.array([[1.],[0.]])),
    'degenerate':(b[[0,0]],U,b[[0,0]],X),
    'unsharp':(a,np.vstack([np.eye(2),U])/np.sqrt(2),np.tile(a,2),I),
    'number_twirl':(b,U,b,twirl(X,[1,1],4)),
    'delay_four':(b,U,b,twirl(X,[1,3],4)),
    'delay_32':(b,U,b,twirl(X,[1,3],32))}
rows=[check(k,*v) for k,v in cases.items()]
lookup={r['case']:r for r in rows}
for k in ['perfect','false_zero','blind','degenerate','number_twirl']:
    assert abs(lookup[k]['mean'])<tol
assert lookup['negative']['mean']<-.0037
for k in ['false_zero','number_twirl']:
    assert lookup[k]['noise']>.01
for k in ['unsharp','delay_four','delay_32','no_phase']:
    assert abs(lookup[k]['correction'])<tol and lookup[k]['mean']>0
save(name+'-data',rows)

trials=[]
for k in ['perfect','negative','false_zero','no_phase','delay_four']:
    p,z=paths(*cases[k])
    for n in (20000,2000000):
        counts=rng.multinomial(n,p/p.sum())
        mean=counts@z/n
        se=np.sqrt(counts@((z-mean)**2)/(n*(n-1)))
        assert abs(mean-p@z)<5*se+tol
        risk=np.exp(-2*n*(abs(.0019+p@z)-.0003)**2) if k in ('perfect','negative') else None
        if risk is not None and n==2000000:
            assert risk<.001
        trials.append(dict(case=k,n=n,expected=p@z,mean=mean,se=se,bound=risk))
save(name+'-trials',trials)
curve=[]
for t in np.linspace(-.55,.32,301):
    r=check('coherent',a,meter(t),a,X)
    r0=check('dephased',a,meter(t),a,I)
    assert abs(r['noise']-4*r0['mean'])<tol
    assert abs(4*r['mean']-(9*t*t+3*t)/(16*(1+t*t)))<tol
    curve.append(dict(tangent=t,coherent=r['mean'],dephased=r0['mean'],noise=r['noise']))
save(name+'-curve',curve)
fig,(l,r)=figure(name,'Interference can make the error score vanish twice',(10.8,4.3))
for key,col,lab in [('coherent',blue,'Coherent'),('dephased',orange,'Random relative phase')]:
    l.plot([x['tangent'] for x in curve],[x[key] for x in curve],color=col,label=lab)
l.axhline(0,color=gray,ls=':',lw=1)
l.scatter([-1/3,0],[0,0],color=blue)
l.annotate('False zero',(-1/3,0),(-.49,.009),arrowprops=dict(arrowstyle='->',color=gray))
l.set(title='Two levels, rotated meter',xlabel='Tangent of rotation angle',ylabel='Mean signed score')
l.legend(fontsize=8)
labels=['Perfect','Negative','False zero','Phase mixed','One color pair']
y=np.arange(5)
r.axvline(0,color=gray,ls=':')
r.barh(y,[x['expected'] for x in trials[1::2]],color=blue,alpha=.65)
r.errorbar([x['mean'] for x in trials[1::2]],y,xerr=[2*x['se'] for x in trials[1::2]],fmt='.',color=orange,capsize=3)
r.set(yticks=y,yticklabels=labels,title='Two million launches per simulation',xlabel='Mean score and two standard errors')
r.invert_yaxis()
r.tick_params(axis='y',labelsize=8)
finish(fig,name)
