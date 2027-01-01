"""Controlled wait, conditional flag correction and independent finite-time checks."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product

rng=np.random.default_rng(71026)
tol=1.e-10
name='delaycheck'

def interferometer(k,b,W,X,t,phase=0.):
    # A two-state flag controls the wait. Each detector row gets its own correction.
    H=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
    n=len(k)
    start=np.vstack([X,np.zeros_like(X)]).astype(complex)
    state=np.kron(H,np.eye(n))@start
    state[n:]*=np.exp(1j*(phase-t*k[:,None]))
    post=np.kron(np.eye(2),W)@state
    post[len(b):]*=np.exp(1j*t*b[:,None])
    out=np.kron(H,np.eye(len(b)))@post
    hist=np.sum(abs(out)**2,axis=1).reshape(2,-1)
    assert abs(hist.sum()-1)<tol
    fail=hist[1].sum()
    err=W*np.exp(-1j*t*k+1j*phase)[None,:]-np.exp(-1j*t*b)[:,None]*W
    assert abs(fail-np.linalg.norm(err@X)**2/4)<tol
    return fail

def rotation(t):
    return np.array([[1,t],[-t,1]])/np.hypot(1,t)

k=np.array([1.,3.])
t=np.pi/2
U=rotation(-1/3)
A=np.eye(2)
X=np.ones((2,1))/np.sqrt(2)
Z=np.array([[1.],[0.]])
L=np.eye(2)/np.sqrt(2)
cases={
   'perfect':(k,A,X,t,0.,0.),
   'false_zero_71x':(k,U,X,t,0.,.1),
   'coherent_quarter':(k,U,X*np.array([[1.],[1j]]),t,0.,.1),
   'mixed':(k,U,L,t,0.,.1),
   'whole_period':(k,U,X,2*t,0.,0.),
   'wrong_sign':(-k,A,X,t,0.,1.),
   'blind_input':(k[[0,0]],A,Z,t,0.,0.),
   'hidden_phase':(k+.3,A,X,t,-.3*t,0.),
   'offset':(k+.3,A,X,t,0.,np.sin(.15*t)**2),
   'drift':(1.1*k,A,X,t,0.,np.mean(np.sin(.05*t*k)**2))}
rows=[]
trials=[]
for label,(b,W,x,u,phase,truth) in cases.items():
    p=interferometer(k,b,W,x,u,phase)
    assert abs(p-truth)<tol
    rows.append(dict(case=label,delay=u,actual=p,expected=truth))
    for n in [400,40000]:
        count=rng.binomial(n,min(1.,p))
        se=np.sqrt(truth*(1-truth)/n)
        assert abs(count/n-truth)<=5*se+1/n+tol
        trials.append(dict(case=label,n=n,failures=count,estimate=count/n,se=se))
save(name+'-data',rows)
save(name+'-trials',trials)
assert (1-.0199)**400<.001
curve=[]
for u in np.linspace(0,2*np.pi,301):
    val=interferometer(k,k,U,X,u)
    assert abs(val-.1*np.sin(u)**2)<tol
    curve.append(dict(t=u,perfect=interferometer(k,k,A,X,u),rotation=val,
                      drift=interferometer(k,1.1*k,A,X,u),offset=interferometer(k,k+.3,A,X,u)))
save(name+'-curve',curve)

# Midpoint quadrature for a continuous mismatch, averaged across [0,2 pi].
quad=[]
for d in (1.01,1.1,1.5):
    exact=.5*(1-np.sinc(2*(d-1)*k).mean())
    prev=1.
    for n in [64,1024]:
        ts=(np.arange(n)+.5)*2*np.pi/n
        avg=np.mean([interferometer(k,d*k,A,X,u) for u in ts])
        err=abs(avg-exact)
        bound=(2*np.pi)**2*max(abs(d-1)*k)**2/(48*n*n)
        assert err<prev and err<bound+tol
        prev=err
        quad.append(dict(multiplier=d,n=n,exact=exact,estimate=avg,error=err,bound=bound))
save(name+'-quadrature',quad)

# Held out: three noncommensurate energies. Reset flags independently of input phase.
f=np.array([1.,np.sqrt(3),np.pi])
V=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
gaps=np.array([f[1]-f[0],f[2]-f[1],f[2]-f[0]])
times=np.array([np.dot(bits,np.pi/gaps) for bits in product((0,1),repeat=3)])
F=np.exp(-1j*times[:,None]*f)
assert np.linalg.norm(F.conj().T@F/len(times)-np.eye(3))<tol
off=V-np.diag(np.diag(V))
diag=np.linalg.norm(off)**2/3
held=[]
for phi in np.linspace(0.,2*np.pi,101):
    x=np.exp(1j*np.array([[0.],[phi],[2*phi]]))/np.sqrt(3)
    avg=np.mean([interferometer(f,f,V,x,u) for u in times])
    expected=(diag+np.linalg.norm(off@x)**2)/4
    assert abs(avg-expected)<tol and avg>=diag/4-tol
    held.append(dict(phase=phi,avg=avg,expected=expected,floor=diag/4))
save(name+'-held',held)
fig,(left,right)=figure(name,'A half turn checks a binary label. A full turn can hide the error.',(11.5,4.25))
for key,col,lab in [('rotation',blue,'Tilted meter'),('drift',orange,'10% scale error'),('perfect',green,'Ideal')]:
    left.plot([r['t']/np.pi for r in curve],[r[key] for r in curve],color=col,label=lab)
left.axvline(.5,color=gray,ls=':')
left.set(title='One pulse, two levels',xlabel='Delay in units of π / reference frequency',ylabel='Failure probability')
left.legend(fontsize=8)
right.plot([r['phase']/np.pi for r in held],[r['avg'] for r in held],color=blue,label='Eight possible delays')
right.axhline(diag/4,ls='--',color=orange,label='Bound from wrong labels')
right.set(title='Three levels, unequal gaps',xlabel='Input phase in units of π',ylabel='Average failure probability',ylim=(0,None))
right.legend(fontsize=8)
finish(fig,name)
