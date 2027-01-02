"""Coherence across two energy gaps from one local output."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
name='endcoherence'
rng=np.random.default_rng(76014)
I=np.eye(3)
R=2*np.ones((3,3))/3-I
w=R[:,1]
u=(I[0]+I[2])/np.sqrt(2)
v=(I[0]-I[2])/np.sqrt(2)


def P(a):
    return np.outer(a,a.conj())


X=P(u)-P(v)
W=P(w)


def upper(b):
    b=np.minimum(8/9,b)
    return np.where(b<=2/3,5*(1+b)/9,(np.sqrt(8*b)+np.sqrt(1-b))**2/9)


def lower(t):
    t=np.clip(t,0,1)
    return np.where(t<=25/27,np.maximum(0,9*t/5-1),
                    (np.sqrt(8*t)-np.sqrt(1-t))**2/9)


def state(b):
    b=min(b,8/9)
    p=max(b,2*(1+b)/5)
    m=p-b
    q=1-p-m
    return P(np.sqrt(p)*u-np.sqrt(q)*I[1])+m*P(v)


def dual(b):
    # Max eigenvalue supplies a state-independent certificate.
    def obj(lam):
        return np.linalg.eigvalsh(W-lam*X).max()+lam*b
    # Convex but nonsmooth where the two active eigenvalues cross.
    lo,hi=0.,1.
    for _ in range(90):
        a,beta=(2*lo+hi)/3,(lo+2*hi)/3
        if obj(a)<obj(beta):hi=beta
        else:lo=a
    return min(obj((lo+hi)/2),obj(0.),obj(1.))


def middle(rho):
    p=(R@rho@R.T)[1,1].real
    assert -1.e-12<=p<=1+1.e-12
    return np.clip(p,0,1)


def record(label,rho):
    assert np.linalg.eigvalsh(rho).min()>-1.e-10 and abs(np.trace(rho)-1)<1.e-10
    score=middle(rho)
    b=2*abs(rho[0,2])
    assert score<=upper(b)+1.e-10
    assert 2*rho[0,2].real>=lower(score)-1.e-10 or score<5/9+1.e-10
    return dict(case=label,t=score,coherence=b,real=2*rho[0,2].real,minimum=lower(score))


data=[]
for b in np.unique(np.r_[np.linspace(0,1,181),.44,2/3,8/9,lower(.98)]):
    rho=state(b)
    z=record('optimal',rho)
    check=dual(b)
    assert abs(z['t']-check)<1.e-9,(z,b,check)
    assert abs(upper(b)-check)<1.e-9
    data.append(dict(cap=b,dual=check,**z))
save(name+'-data',data)
controls=[record('outer pair',P(u)),record('incoherent outer pair',np.diag(u**2)),
          record('middle',P(I[1])),record('perfect',W),record('opposite phase',P(v)),
          record('broad diagonal',np.diag([.45,.1,.45]))]
adj=(P(np.array([2.,-1.,0.]))+P(np.array([0.,-1.,2.])))/10
assert np.allclose(adj,state(0))
controls.append(record('adjacent mixture',adj))
# Joint readout rotates a degenerate space. A local readout of the same
# memory acts as R on the first factor and cannot access the supply.
H=np.diag(np.arange(3))
Ht=np.kron(H,I)+np.kron(I,H)
V=np.column_stack([np.kron(I[i],I[2-i]) for i in range(3)])
joint=np.eye(9)+V@(R-I)@V.T
psi=V@w
assert np.linalg.norm(Ht@psi-2*psi)<1.e-10
assert np.linalg.norm(joint@joint.T-np.eye(9))<1.e-10
assert np.linalg.norm(Ht@joint-joint@Ht)<1.e-10
assert np.linalg.norm(joint@psi-V[:,1])<1.e-10
mem=psi.reshape(3,3)
controls.append(record('fixed total local',mem@mem.T))
assert abs(controls[-1]['t']-11/27)<1.e-10
save(name+'-controls',controls)
# A separate sharp-energy balance for the joint and local controls.
gates=[]
for tag,U in [('joint',joint),('local',np.kron(R,I))]:
    y=U@psi
    a=y.reshape(3,3)
    gates.append(dict(gate=tag,middle=np.linalg.norm(a[1])**2,
                      commutator=np.linalg.norm(Ht@U-U@Ht),
                      total_mean=y@Ht@y,total_variance=np.linalg.norm(Ht@y-(y@Ht@y)*y)**2))
save(name+'-gates',gates)
# Independent mixed-state controls. Norm of the highest gap under partial trace.
scan=[]
for i in range(10000):
    Z=rng.normal(size=(3,1+i%3))+1j*rng.normal(size=(3,1+i%3))
    rho=Z@Z.conj().T/np.linalg.norm(Z)**2
    z=record('random',rho)
    if i%10==0:scan.append(z)
    if i<300:
        T=rng.normal(size=(9,3))+1j*rng.normal(size=(9,3))
        joint_rho=T@T.conj().T/np.linalg.norm(T)**2
        loc=np.einsum('iaja->ij',joint_rho.reshape(3,3,3,3))
        E=np.diag(Ht)
        mode=joint_rho*((E[:,None]-E[None,:])==2)
        assert abs(loc[2,0])<=np.linalg.svd(mode,compute_uv=False).sum()+1.e-10
save(name+'-scan',scan)
N,n=20000,300
k=int(binom.isf(.001,n,5/9+.01))+1
assert binom.sf(k-1,n,5/9+.01)<=.001 and binom.sf(k-2,n,5/9+.01)>.001
trial=[]
for label,t in [('null',5/9),('adverse null',5/9+.01),('test',.8),('adverse test',.79),
                ('local correlated',11/27),('joint at fixed energy',1.)]:
    y=rng.binomial(n,t,N)
    trial.append(dict(law=label,t=t,n=n,cut=k,campaigns=N,reject=(y>=k).sum(),
                      exact=binom.sf(k-1,n,t)))
save(name+'-trials',trial)
# Direct validation with three-outcome measurement +, -, zero on fresh trials.
valid=[]
for label,rho in [('null',adj),('test',state(.44)),('ideal',W),('wrong phase',P(v))]:
    p=np.array([u@rho@u,v@rho@v,rho[1,1]]).clip(min=0.)
    p/=p.sum()
    ns=5000
    y=rng.binomial(ns,middle(rho),N)
    c=rng.multinomial(ns,p,N)
    x=(c[:,0]-c[:,1])/ns
    rad=np.sqrt(np.log(1000)/(2*ns))
    tlo=y/ns-rad-.01
    up=x+2*rad+.02
    fail=(tlo>5/9)&(up<lower(tlo))
    valid.append(dict(law=label,N=N,n=ns,mean_t=np.mean(y)/ns,mean_x=x.mean(),
                      mean_lower=lower(tlo).mean(),conflicts=sum(fail)))
save(name+'-validation',valid)
fig,(l,r)=figure(name,'What can one middle reading reveal about the outer energies?',(11.9,4.35))
x=np.linspace(0,1,601)
l.scatter([a['coherence'] for a in scan],[a['t'] for a in scan],s=6,color=gray,alpha=.24)
l.plot(x,upper(x),color=blue,lw=2.2,label='Largest rate under a cap')
l.plot([0,.44,.44],[.8,.8,0],color=orange,ls='--',lw=1.6)
l.scatter([.44],[.8],color=orange,s=50)
l.text(.53,.76,'80% requires at least .44',color=orange,fontsize=9)
l.set(xlim=(-.02,1.02),ylim=(-.02,1.045),xlabel='Twice the magnitude of the outer coherence',
      ylabel='Middle probability after reflection',title='Local operation on the memory')
l.legend(loc='lower right',fontsize=8)
r.bar([0,1],[11/27,1],width=.56,color=[blue,orange])
r.axhline(5/9,color=gray,ls=':',lw=1.5)
r.text(-.33,.58,'Local limit without\nouter coherence',color=gray,fontsize=8.8)
for i,a in enumerate(['11/27','1']):
    r.text(i,[.35,.94][i],a,ha='center',color='white',weight='bold')
r.set(ylim=(0,1.08),xticks=[0,1],xticklabels=['Memory alone','Memory and supply'],
      ylabel='Middle probability',title='Same initial state, same sharp total energy')
finish(fig,name)
