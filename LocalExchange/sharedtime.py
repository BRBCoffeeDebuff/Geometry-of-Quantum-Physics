"""Independently fit one commutator to all full state histories."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from math import pi,sqrt
rng=np.random.default_rng(70004)
def ring(rates,open_end=False):
    M=len(rates)
    d=M+int(open_end)
    A=np.zeros((M,d),complex)
    W=np.zeros((M,d))
    for i,w in enumerate(rates):
        A[i,[i,(i+1)%d]]=1/sqrt(2)
        W[i,(i+1)%d]=w
    return A,W
def hidden():
    return np.array([[1,1,0,1],[1,-1,1,0],[0,0,1,1]])/np.sqrt([[3],[3],[2]]),np.array(
        [[0,1,0,0],[0,1,0,0],[0,0,0,1.]])
def state(model,t):
    A,W=model
    return A*np.exp(-1j*np.asarray(t)[...,None]*W)
def history(model,t):
    return state(model,np.asarray(t)[:,None])
def pair(X,Y):
    return abs(X.conj()@Y.T)**2
def loop(X):
    return np.prod(np.sum(X.conj()*np.roll(X,-1,axis=-2),axis=-1),axis=-1)
def hermitian(d):
    for k in range(d):
        z=np.zeros((d,d),complex)
        z[k,k]=1
        yield z
        for l in range(k):
            for m in (1,1j):
                z=np.zeros((d,d),complex)
                z[k,l]=m/sqrt(2)
                yield z+z.conj().T
def projector(X):
    return X[...,None]*X.conj()[...,None,:]
def flat(x):
    return np.r_[x.real.ravel(),x.imag.ravel()]
def fit(model,t,Q,h=None):
    def P(t):
        return projector(history(model,t)@Q)
    Z=P(t)
    if h is None:
        X=history(model,t)
        Y=(-1j*X*model[1])@Q
        R=Y[...,None]*(X@Q).conj()[...,None,:]
        V=R+R.conj().swapaxes(-2,-1)
    else:
        V=(P(t+h)-P(t-h))/(2*h)
    L=np.column_stack([flat(-1j*(B@Z-Z@B)) for B in hermitian(len(Q))])
    v=flat(V)
    x=np.linalg.lstsq(L,v,rcond=1e-11)[0]
    return np.linalg.norm(L@x-v)/sqrt(len(t)*len(model[0]))
bad=ring([1.,1.,1.])
good=ring([1.,2.,-3.])
models=[('three',bad),('balanced',good),('chain',ring([1.,1.,1.],True)),
        ('two',tuple(v[:2] for v in bad)),('four',ring([1.,1.,1.,1.])),
        ('five',ring([1.,1.,1.,1.,1.])),('equal-time zero',hidden())]
out=[]
for label,model in models:
    A,W=model
    m,d=A.shape
    Q=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
    err=[]
    for _ in range(220):
        s,t,h=rng.uniform(-4,4,3)
        err.append(np.max(abs(pair(state(model,s),state(model,t))-pair(state(model,s+h),state(model,t+h)))))
        y=state(model,s)
        x=(y@Q)*np.exp(1j*rng.normal(size=(m,1)))
        assert abs(loop(x)-loop(y))<1e-9
    assert max(err)<1e-9
    for N in [13,33,72]:
        t=np.arange(N)*2*pi/N
        r=fit(model,t,Q)
        assert (r<1e-9 if label in ('balanced','chain','two') else r>.01)
        out.append(dict(case=label,states=m,modes=d,steps=N,worst_pair=max(err),commutator_rms=r,
                        loop0=abs(loop(state(model,0.)))))
save('sharedtime-data',out)
refine=[]
for label,model in [('ring',bad),('balanced',good)]:
    t=np.arange(24)*2*pi/24
    for h in [.1,.05,.025,.0125,.00625]:
        y=history(model,t)
        V=projector(y)*(-1j*(model[1][:,:,None]-model[1][:,None,:]))
        E=(projector(history(model,t+h))-projector(history(model,t-h)))/(2*h)
        refine.append(dict(case=label,step=h,diff=max(abs(E-V).ravel()),fit=fit(model,t,np.eye(3),h)))
save('sharedtime-step',refine)
data=[]
for t in np.linspace(0,2*pi,145):
    x=state(bad,t)
    z=loop(x)
    assert abs(z-np.exp(3j*t)/8)<1e-9
    # cyclic permutation checked on the full product
    psi=np.einsum('i,j,k->ijk',*x)
    assert abs(np.vdot(psi,psi.transpose(1,2,0))-z)<1e-9
    h=loop(state(hidden(),t+np.array([0.,pi,0.])))
    assert abs(h-np.exp(1j*t)/9)<1e-9 and abs(loop(state(hidden(),t)))<1e-9
    data.append(dict(t=t,pair01=pair(x,x)[0,1],real=z.real,imag=z.imag,staggered=h.real,
                     common=loop(state(good,t)).real))
save('sharedtime-loops',data)
# Holding only equal times fixed can miss a failure already between two trajectories.
A=np.array([[1,1,1],[1,-1,1]])/sqrt(3)
W=np.array([[0.,1.,2.],[1.,2.,0.]])
sub=[]
for t in np.linspace(0,2*pi,121):
    X=state((A,W),t)
    Y=state((A,W),t+pi)
    sub.append(dict(t=t,equal=pair(X,X)[0,1],delayed=pair(X,Y)[0,1]))
assert np.ptp([r['equal'] for r in sub])<1e-9 and np.ptp([r['delayed'] for r in sub])>.8
save('sharedtime-missing',sub)
trials=[]
for name,r in [('null',.505),('alternative',.545)]:
    N=9000
    risk=binom.sf(4724,N,r) if name=='null' else binom.cdf(4724,N,r)
    assert risk<.001
    x=rng.binomial(N,r,50000)
    se=sqrt(r*(1-r)/N/len(x))
    assert abs(x.mean()/N-r)<5*se
    trials.append(dict(case=name,N=N,cut=4725,risk=risk,rate=r,batches=len(x),mean=x.mean()/N,se=se,
                       reject=np.mean(x>=4725)))
save('sharedtime-trials',trials)
fig,(a,b)=figure('sharedtime','Every pair can agree on time while the three states disagree',(10.4,4))
x=np.array([r['t'] for r in data])/pi
a.plot(x,[r['pair01'] for r in data],color=blue,label='any two preparations')
a.plot(x,[r['real'] for r in data],color=orange,label='real part of three-state loop')
a.set(xlabel='shared start time in units of π',ylabel='measured value',ylim=(-.16,.39))
a.legend(fontsize=9,loc='upper center')
x=np.array([r['t'] for r in sub])/pi
b.plot(x,[r['equal'] for r in sub],color=blue,label='simultaneous')
b.plot(x,[r['delayed'] for r in sub],color=green,label='offset by π')
b.set(xlabel='start time in units of π',ylabel='two-state match in the second example',ylim=(0,1.25))
b.legend(fontsize=9,loc='upper center',ncol=2)
finish(fig,'sharedtime')
