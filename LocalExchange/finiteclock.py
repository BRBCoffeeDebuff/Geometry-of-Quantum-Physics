"""Exact interpolation theorem, finite spectral examples and binary clock cost."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.optimize import linprog
from scipy.linalg import expm,null_space
from scipy.integrate import quad

name='finiteclock'
pi=np.pi
rng=np.random.default_rng(75018)
a=.30
h=np.arcsin(a)/2
d=pi/4
X,Y,Z=np.eye(3)
pauli=np.array([[[0.,1.],[1.,0.]],[[0.,-1j],[1j,0.]],[[1.,0.],[0.,-1.]]])


def target(r):
    rho=(np.eye(2)+np.einsum('j,jik->ik',r,pauli))/2
    val,Q=np.linalg.eigh(rho)
    return (Q*np.sqrt(np.maximum(val,0.)))@Q.conj().T


def reduced(z):
    W=z.reshape(2,-1)
    return np.einsum('ijk,kj->i',pauli,W@W.conj().T).real


def clock(label,times,signals,mesh):
    # Solve a separate finite cosine-moment problem. This numerical grid
    # constructs examples and does not enter the existence proof.
    delta=min(np.diff(times))
    if delta<=0:
        raise ValueError('times must increase')
    times=np.array(times)/delta
    n=len(times)
    gaps=np.unique(np.round(abs(times[:,None]-times).ravel(),11))
    grid=np.arange(0,11*mesh+1)*pi/mesh
    C=np.cos(np.outer(gaps,grid))
    b=np.r_[1.,np.zeros(len(gaps)-1)]
    fit=linprog(grid*grid,A_eq=C,b_eq=b,method='highs',
                options={'primal_feasibility_tolerance':1.e-10,
                         'dual_feasibility_tolerance':1.e-10})
    assert fit.success
    active=fit.x>1.e-11
    E=grid[active]
    weights=np.linalg.lstsq(C[:,active],b,rcond=None)[0]
    assert min(weights)>0 and max(abs(C[:,active]@weights-b))<1.e-9
    E=np.r_[E,-E[E>0]]
    w=np.r_[weights,weights[grid[active]>0]]/2
    w[E==0]*=2
    v=np.sqrt(w)[:,None]*np.exp(-1j*E[:,None]*times)
    partner=max(2*n,(len(E)+1)//2)
    targets=[]
    for j,z in enumerate(signals):
        W=np.zeros((2,partner),complex)
        W[:,2*j:2*j+2]=target(z)
        targets.append(W.flatten())
    U=np.array(targets).T
    M=U@v.conj().T+null_space(U.conj().T)[:,:len(E)-n]@null_space(v.conj().T).conj().T
    G=(M*E)@M.conj().T
    error=max(np.linalg.norm(v.conj().T@v-np.eye(n)),np.linalg.norm(M.conj().T@M-np.eye(len(E))))
    for j,x in enumerate(times):
        y=expm(-1j*x*G)@U[:,0]
        error=max(error,np.linalg.norm(y-U[:,j]),np.linalg.norm(reduced(y)-signals[j]),
                  np.linalg.norm(y-M@v[:,j]))
    sigma=np.sqrt(w@(E**2))
    assert sigma<pi+1.e-7 and error<1.e-8
    for e,r in zip(E,w):
        spectra.append(dict(law=label,mesh=mesh,scaled_energy=e,weight=r))
    data.append(dict(law=label,mesh=mesh,times=n,gaps=len(gaps)-1,levels=len(E),
                     delta=delta,scaled_spread=sigma,spread=sigma/delta,error=error))
    return lambda x:reduced(M@(np.sqrt(w)*np.exp(-1j*E*x/delta)))


data=[]
spectra=[]
t0=np.array([0,d,d+h,d+2*h,2*d+2*h])
states=[Z,a*X,0.*X,a*Y,-Z]
for mesh in [24,60,120]:
    read=clock('five',t0,states,mesh)
    clock('binary',np.array([0.,1.,2.,3.5]),[Z,-Z,Z,-Z],mesh)
    clock('regular',np.arange(5.),states,mesh)
    clock('held out',np.array([0.,1.,np.sqrt(7),4.,6.1]),[X,Y,.3*Z,-.6*X,.7*Y],mesh)
save(name+'-data',data)
save(name+'-spectrum',spectra)
try:
    clock('collision',np.array([0.,0.]),[Z,-Z],24)
    raise RuntimeError('coincident contradictory labels should fail')
except ValueError:
    pass
# Known wave program, sampled between the fitted times.
c,s=np.cos(h),np.sin(h)
v=[np.array(x,complex) for x in [[c,s,0,0],[c,s,s,c],[1,0,0,1],[c,-1j*s,1j*s,c],[0,0,1j*s,c]]]
v=[x/np.linalg.norm(x) for x in v]
def switched(t):
    j=min(np.searchsorted(t0[1:],t),3)
    dt=t0[j+1]-t0[j]
    u=t-t0[j]
    return reduced((np.sin(dt-u)*v[j]+np.sin(u)*v[j+1])/np.sin(dt))


history=[]
for t in np.unique(np.r_[np.linspace(0,t0[-1],241),t0,d/2]):
    r=read(t)
    p=switched(t)
    history.append(dict(time=t,arm_static=(1+r[2])/2,arm_switched=(1+p[2])/2,
                        trace_distance=np.linalg.norm(r-p)/2))
assert max(np.linalg.norm(read(t)-switched(t)) for t in t0)<1.e-8
assert np.linalg.norm(read(d/2)-switched(d/2))>.01
save(name+'-between',history)
# Check the known compact autocorrelation by real-space quadrature.
def v0(x):
    return np.sqrt(2)*np.cos(pi*x) if abs(x)<=.5 else 0.


pulse=[]
for t in [0.,.01,.1,.25,.6,.75,.99,1.,1.2,2.]:
    value=quad(lambda u:v0(u)*v0(u+t),-.5,.5,points=[max(-.5,.5-t)])[0]
    exact=(1-t)*np.cos(pi*t)+np.sin(pi*t)/pi if t<1 else 0.
    assert abs(value-exact)<1.e-10
    pulse.append(dict(t=t,integral=value,exact=exact))
assert abs(quad(lambda x:2*pi*pi*np.sin(pi*x)**2,-.5,.5)[0]-pi*pi)<1.e-10
save(name+'-pulse',pulse)


def bound(n,m,p=0.):
    w=np.sin(pi*np.arange(1,m+2)/(m+2))*np.sqrt(2/(m+2))
    w1=w[:-1]@w[1:]
    assert abs(w1-np.cos(pi/(m+2)))<1.e-10
    total=((sum(w)**2-1)/2-sum(w[:-j]@w[j:] for j in range(1,n)))
    b=np.cos(pi/(n+1))
    if n<32:
        D=np.diag(np.full(n-1,.5),1)
        assert abs(np.linalg.eigvalsh(D+D.T)[-1]-b)<1.e-10
        assert abs(total-sum(w[:-j]@w[j:] for j in range(n,m+1)))<1.e-9
    z=(1+4*np.sqrt(p)*total)*b/w1
    return n*np.arccos(min(1.,z)),total


limits=[]
for n,m in [(2,2),(2,3),(2,4),(2,5),(3,4)]+[(i,i*i) for i in [3,4,5,8,12,16,24,32,64,96,128]]:
    sigma,B=bound(n,m)
    eps=(max(0.,np.cos(1.8/n)*np.cos(pi/(m+2))/np.cos(pi/(n+1))-1)/(4*B))**2
    limits.append(dict(n=n,m=m,pairs=m-n+1,perfect=sigma,one_ppm=bound(n,m,1.e-6)[0],
                   hundred_ppm=bound(n,m,1.e-4)[0],max_error_for_1_8=eps))
assert bound(2,3,6.e-6)[0]>1.8 and bound(2,2)[0]<1.8
save(name+'-limits',limits)
# A fixed half-turn every unit time alternates perfectly on an integer grid.
# At 3.5 its wrong-arm rate is one half. A collision remains impossible.
assert abs(np.cos(3.5*pi/2)**2-.5)<1.e-12
trials=[]
N=2_000_000
for law,p in [('perfect',[0.]*4),('tiny error',[1.e-7]*4),('one ppm',[1.e-6]*4),
              ('relaxed null',[0.,0.,0.,.000005]),('regular clock',[0.,0.,0.,.5])]:
    x=rng.binomial(N,p,size=(20000,4))
    trials.append(dict(law=law,n=N,expected_reject=np.prod((1.-np.array(p))**N),
                       reject=np.sum(x.sum(axis=1)==0),repeats=len(x),
                       discard_wrong=np.sum(x.max(axis=1)<N)))
save(name+'-trials',trials)
fig,(l,r)=figure(name,'One steady law can fit all the scheduled observations',(11.9,4.45))
for field,lab,col in [('arm_static','One fixed generator',blue),('arm_switched','Four rotations',orange)]:
    l.plot([w['time'] for w in history],[w[field] for w in history],color=col,label=lab,lw=2)
l.scatter(t0,[(1+x[2])/2 for x in states],color=green,edgecolor='white',s=50,zorder=8,label='Required times')
l.set(xlabel='Scaled time',ylabel='Initial arm fraction',ylim=(-.045,1.14),
      title='Identical visible states at all five stops')
l.legend(fontsize=8,ncol=2,loc='upper center')
z=limits[5:]
for key,lab,col in [('perfect','Exact labels',blue),('one_ppm','One error in a million',orange)]:
    r.plot([row['pairs'] for row in z],[row[key] for row in z],'o-',ms=4,color=col,label=lab)
r.axhline(pi,ls='--',color=green,label='Universal upper bound')
r.axhline(pi/2,ls=':',color=gray,label='One opposite pair')
r.set(xscale='log',xlabel='Number of opposite-arm pairs',ylabel='Energy spread × minimum gap',
      title='What one proof using all gaps certifies',ylim=(-.1,3.38))
r.legend(loc='center right',bbox_to_anchor=(1,.26),fontsize=8)
finish(fig,name)
