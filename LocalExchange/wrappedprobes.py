"""Two coherent paths, random pairs, and a principal-phase acceptance test."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom

name='wrappedprobes'
rng=np.random.default_rng(77002)
pi=np.pi
N=1.5
sigma=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def pauli(a):
    return np.einsum('j,jab->ab',a,sigma)
def rot(a):
    h=np.linalg.norm(a)/2
    return np.cos(h)*np.eye(2)-.5j*np.sinc(h/pi)*pauli(a)
def rays(v):
    return np.einsum('...a,jab,...b->...j',v.conj(),sigma,v).real/N
def inner(v,w):
    return (v.conj()*w).sum(axis=-1)
def pairs(n):
    z=rng.normal(size=(n,2))+1j*rng.normal(size=(n,2))
    z/=np.linalg.norm(z,axis=1,keepdims=True)
    perp=z[:,::-1].conj()*np.array([-1,1])
    return np.sqrt(N)*np.stack([z,(z+perp)/np.sqrt(2)],axis=1)
def phase(v,out):
    return np.angle(inner(out[:,0],out[:,1])*inner(v[:,1],v[:,0]))
def diff(n):
    return n[:,1]-n[:,0]
A=np.array([1.2,-.6,1.7])
B=np.array([.7,1.5,-.4])
def field(v):
    total=inner(v,v).real
    rate=inner(v,v@pauli(B).T).real
    return -.5j*(v@pauli(A).T+total[...,None]*(v@pauli(B).T)+rate[...,None]*v)
def evolve(x,n):
    v=x.copy()
    for _ in range(n):
        k=field(v)
        k2=field(v+k/(2*n))
        k3=field(v+k2/(2*n))
        k4=field(v+k3/n)
        v+=(k+2*k2+2*k3+k4)/(6*n)
    return v
v=pairs(96)
rays0=rays(v)
assert np.max(abs(np.linalg.norm(diff(rays0),axis=-1)-np.sqrt(2)))<1e-12
unit=rot(A+N*B)
def predict(h):
    derivative=(rot(A+(N+h)*B)-rot(A+(N-h)*B))/(2*h)
    K=-1j*unit.conj().T@derivative
    k=np.einsum('ij,aji->a',K,sigma).real/2
    return N*(diff(rays0)@k)
def wrap(x):
    return np.angle(np.exp(1j*x))
pred=predict(1e-5)
checks=[]
for m in [8,16,32,64,128]:
    y=evolve(v,m)
    discrepancy=max(abs(wrap(pred-phase(v,y))))
    checks.append(dict(steps=m,phase_error=discrepancy,
                       ray_error=np.max(abs(rays(y)-rays(v@unit.T))),
                       derivative_step=.01/m,
                       derivative_shift=max(abs(pred-predict(.01/m)))))
assert discrepancy<1e-6 and max(abs(phase(v,v@unit.T)))<1e-10 and max(abs(pred))>.4
save(name+'-checks',checks)
# Exactly solvable Hamiltonian pi X/2 + beta (total-N) X on the fixed-total sphere
def out(v,beta):
    x=2*(v[...,0].conj()*v[...,1]).real
    return -1j*v[...,::-1]*np.exp(-1j*beta*x)[...,None]
def probability(t,r):
    if not t:
        return 1.
    m=np.floor((t+pi)/(2*pi))
    return (2*m*r+np.clip(t-2*m*pi,-r,r))/t if m else min(1.,r/t)
v=pairs(2**18)
rows=[]
for t in [0,.03,.06,.12,1,3,2*pi,4*pi,10*pi*N*np.sqrt(2),100]:
    y=out(v,t/N/np.sqrt(2))
    angle=phase(v,y)
    assert np.max(abs(rays(y)-rays(v[...,::-1])))<1e-10
    for n in [1024,16384,len(v)]:
        P=probability(t,.03)
        K=np.sinc(t/pi)
        rows.append(dict(t=t,pairs=n,kernel=K,average=np.mean(np.cos(angle[:n])),
                         pass_ideal=P,pass_sample=np.mean(abs(angle[:n])<=.03)))
    assert abs(rows[-1]['average']-K)<.01
    assert abs(rows[-1]['pass_sample']-P)<.01
save(name+'-data',rows)
# All three coordinate differences wrap by whole turns at this speed.
def spinor(n):
    return np.sqrt(N)*np.stack([np.sqrt((1+n[:,2])/2),
                    (n[:,0]+1j*n[:,1])/np.sqrt(2*(1+n[:,2]))],axis=-1)
basis=np.eye(3)
side=np.roll(basis,1,axis=1)
v=np.stack([spinor((side-basis)/np.sqrt(2)),spinor((side+basis)/np.sqrt(2))],axis=1)
assert max(abs(phase(v,out(v,2*pi/N/np.sqrt(2)))))<1e-10
# A canonical pulse hidden away from the measurement points.
def angle(total):
    return pi/2*(1+np.sin(10*pi*(total-1.2))**2)
assert np.max(abs(np.cos(angle(np.arange(12,19)/10))))<1e-12
assert np.min(abs(np.cos(angle(np.arange(12,18)/10+.05))))>1-1e-12
trials=[]
for tag,p in [('fast upper',.53),('zero lower',.98),('full turn ideal',.03/pi)]:
    vals=rng.binomial(32,p,100000)
    trials.append(dict(case=tag,success_probability=p,certify_theory=binom.sf(28,32,p),
                       certify_simulation=np.mean(vals>=29)))
assert trials[0]['certify_theory']<.001 and trials[1]['certify_theory']>.95
save(name+'-trials',trials)
fig,(a,b)=figure(name,'A whole turn can vanish in three directions at once',(10.8,4.05))
t=np.linspace(0,4*pi,1101)
a.plot(t,(2+np.cos(t))/3,color=orange,label='Three axes, rotation along one')
a.plot(t,np.sinc(t/pi),color=blue,label='Fresh orientations')
show=[r for r in rows if r['pairs']==2**18 and r['t']<=4*pi]
a.scatter([r['t'] for r in show],[r['average'] for r in show],s=19,color=green,label='Simulated paths',zorder=3)
a.set(xlabel='Largest unwrapped phase (radians)',ylabel='Average cosine',title='Repeated blind spots',ylim=(-.36,1.53))
a.legend(loc='upper center',fontsize=8,ncol=2)
t=np.linspace(0,.18,401)
b.plot(t,[probability(x,.03) for x in t],label='Within .03 radian',c=blue)
b.scatter([r['t'] for r in show if r['t']<=.18],[r['pass_sample'] for r in show if r['t']<=.18],color=green,s=22,label='Simulated paths',zorder=3)
b.axvline(.06,c=orange,ls='--',label='Exclusion target')
b.set(xlabel='Largest unwrapped phase (radians)',ylabel='Fraction near zero',title='A finite window near zero',ylim=(-.02,1.09))
b.legend(loc='upper right',fontsize=8)
finish(fig,name)
