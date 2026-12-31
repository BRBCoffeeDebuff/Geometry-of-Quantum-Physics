"""Early survival and the energy of a later departure. W = hbar = 1."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.optimize import brentq
rng=np.random.default_rng(620704)
early=np.pi/2
late=21*np.pi/4
def needed(c,mu,nu):
    if c<1.e-10: return nu
    return nu/(1+c)**2+(1+3*c)*mu**2/(4*c*c*(1+c)**3)

def run(H,T=late,delta=.8):
    # Center at the last coordinate, zero of energy set at its initial mean.
    H=H-H[-1,-1]*np.eye(len(H))
    vals,V=np.linalg.eigh(H)
    mass=abs(V[-1,:])**2
    dx=vals[:,None]-vals[None,:]
    tails=.5*mass@(dx**2*(abs(dx)>1+1.e-10))@mass
    first=expm(-1j*early*H)[:,-1]
    psi=expm(-1j*T*H)[:,-1]
    observed=np.linalg.norm(first[:-1])**2
    assert abs(observed-2*mass@(np.sin(early*dx/2)**2)@mass)<1.e-9
    assert np.linalg.norm(psi-V@(np.exp(-1j*T*vals)*V[-1,:].conj()))<1.e-9
    ksq=np.linalg.norm(H[:-1,-1])**2
    E,Q=np.linalg.eigh(H[:-1,:-1])
    prob=abs(Q.conj().T@psi[:-1])**2
    c=abs(psi[-1])
    mu=prob@E
    nu=prob@(E**2)
    d=prob.sum()
    high=prob[E>=delta-1.e-12].sum()
    L=needed(c,mu,nu)
    if min(E)>=-1.e-12: assert needed(c,high*delta,high*delta**2)<=L+1.e-9
    assert L<=ksq+1.e-9 and ksq<=.5*observed+tails+1.e-9
    return dict(width=np.ptp(vals),early=observed,late=d,high=high,first=mu,second=nu,
                from_late=L,actual=ksq,from_early=.5*observed,tail=tails)

controls,tests,curves,tails=[],[],[],[]
def pair(gap,K,T=late):
    return run(np.array([[gap,K],[K,0.]]),T)
for name,g,K in [('resonant',0.,np.arcsin(.3)/early),('high',.8,.3/np.sqrt(2-.36)),
                 ('saturating',.8,.3)]:
    if name=='high':
        K=brentq(lambda v:pair(g,v)['early']-.09,0.,.30)
    w=pair(g,K)
    if name!='saturating': assert abs(w['early']-.09)<1.e-9
    controls.append(dict(case=name,gap=g,coupling=K,T=late,**w))
for label,x,y in [('matched 1',.33,.40),('matched 2',.46,.54)]:
    f=lambda s:.09*np.sin(10.5*s)**2/np.sin(s)**2-.30
    phi=brentq(f,x,y)
    width=2*phi/early
    m=.09/np.sin(phi)**2
    g=width*np.sqrt(1-m)
    K=.5*width*np.sqrt(m)
    w=pair(g,K)
    assert abs(w['early']-.09)<1.e-9 and abs(w['late']-.3)<1.e-9 and w['high']==0.
    controls.append(dict(case=label,gap=g,coupling=K,T=late,**w))
for T in [np.pi,5*np.pi]:
    w=pair(.8,.3,T)
    assert abs(w['early']-2*w['from_late'])<1.e-9
    controls.append(dict(case='both endpoints',gap=.8,coupling=.3,T=T,**w))
M=np.array([[0.,0.,np.sqrt(7/108)],[0.,1.,np.sqrt(5/27)],[np.sqrt(7/108),np.sqrt(5/27),0.]])/1.5
w=run(M,3*np.pi)
assert w['from_early']>w['from_late']+1.e-6
controls.append(dict(case='three energies',gap='',coupling=.5/1.5,T=3*np.pi,**w))

for n in [1,3,9,27,81]:
    eps=.05/n
    width=4.*n
    g=width*(1-2*eps)
    K=width*np.sqrt(eps*(1-eps))
    w=pair(g,K)
    assert abs(w['early'])<1.e-9 and abs(w['late']-4*eps*(1-eps))<1.e-9
    tails.append(dict(turns=n,tail_mass=eps,**w))

for size in [2,3,5,9,14]:
    gaps=[]
    for j in range(150):
        I=np.eye(size)
        D=rng.normal(size=I.shape)+1j*rng.normal(size=I.shape)
        D=(D+D.conj().T)/2
        E=np.linalg.eigvalsh(D)
        D*=rng.uniform(.3,1.4)/np.ptp(E)
        w=run(D,T=rng.uniform(2,24))
        gaps.append(w['from_early']+w['tail']-w['from_late'])
    tests.append(dict(dimension=size,random_cases=len(gaps),smallest_slack=min(gaps)))
for f in np.linspace(.001,.48,241):
    c=np.sqrt(1-f)
    curves.append(dict(high=f,min_early=2*needed(c,.8*f,.64*f)))
save('two-times-data',curves)
save('two-times-tests',controls)
save('two-times-random',tests)
save('two-times-tails',tails)
fig,(a,b)=figure('two-times','Compare a source reading with the energy of a later release',size=(10.,3.8))
x=np.array([r['high'] for r in curves])
y=np.array([r['min_early'] for r in curves])
a.fill_between(x,0,y,color=orange,alpha=.13,label="Excluded by the test")
a.plot(x,y,color=orange,lw=1.4)
a.errorbar(.30,.09,xerr=.01,yerr=.01,fmt='o',color=blue,label="Hypothetical readings")
a.scatter([.36],[.18],color=green,marker='D',label="Saturating pair at 5π")
a.set(xlabel="Late high-band rate",ylabel="Early departure rate",title="High band starts at 0.8 widths",xlim=(0,.48),ylim=(0,.3))
a.legend(fontsize=8,loc='upper left')
b.loglog([t['tail_mass'] for t in tails],[t['actual'] for t in tails],color=blue,marker='o')
b.set(xlabel="Population of the omitted level",ylabel="Squared coupling in width units",title="Hidden levels, perfect early return")
finish(fig,'two-times')
print(2*needed(np.sqrt(.71),.8*.29,.64*.29))
