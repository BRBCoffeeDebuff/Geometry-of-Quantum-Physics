"""Certifying a passive device from difference light. Independent number blocks and pulses."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import nbinom,beta,binom,poisson

name='unknownunitary'
rng=np.random.default_rng(77005)
pi=np.pi
d=2
nu=.5
H=np.array([[1,1],[1,-1]])/np.sqrt(2)
def destroy(n):
    A=np.zeros((2,n,n+1),complex)
    k=np.arange(n)
    A[0,k,k+1]=np.sqrt(k+1)
    A[1,k,k]=np.sqrt(n-k)
    return A
def lift(V,K):
    blocks=[np.eye(1,dtype=complex)]
    for n in range(1,K+1):
        a=destroy(n)
        blocks.append(sum(a[i].conj().T@blocks[n-1]@a[j]*V[i,j]
                       for i in range(2) for j in range(2))/n)
    return blocks
def phase(j,k,tag):
    if tag=='Kerr':
        return .25*j*(j-1)
    if tag=='rotated':
        return .17*j*(j+k-1)
    if tag=='rare':
        return pi*(j+k==10)
    if tag=='weak':
        return .01*j*(j-1)
    return .6*j-.3*k
def device(K,tag):
    basis=lift(H if tag=='rotated' else np.eye(2),K)
    W=[]
    for n in range(K+1):
        j=np.arange(n+1)
        R=basis[n]
        W.append(R.conj().T@np.diag(np.exp(-1j*phase(j,n-j,tag)))@R)
    return W
def weight(n):
    return (nu/(1+nu))**n/(1+nu)**d
def inner(x,y):
    return np.vdot(x,y)
def blocks(tag,K):
    W=device(K,tag)
    M=np.zeros((d,d),complex)
    for n in range(1,K+1):
        a=destroy(n)
        b=W[n-1].conj().T@a@W[n]
        M+=weight(n)*np.array([[inner(aj,bi) for aj in a] for bi in b])/nu
    l,s,r=np.linalg.svd(M)
    V=l@r
    T=[g.conj().T@w for g,w in zip(lift(V,K),W)]
    F=abs(sum(weight(n)*np.trace(t) for n,t in enumerate(T)))**2
    C=0.
    for n in range(1,K+1):
        a=destroy(n)
        comm=a@T[n]-T[n-1]@a
        C+=weight(n)*np.linalg.norm(comm)**2
    return M,F,C,1-(s@s)/d,2*(1-s.mean())

def norm2(x):
    return (abs(x)**2).sum(-1)
def amplitude(x,tag):
    # Independent coherent-state formulas from number increments, with no fitted matrix.
    if tag=='rare':
        r=norm2(x)
        return x*(1-2*(poisson.pmf(9,r)+poisson.pmf(10,r)))[...,None]
    if tag=='rotated':
        z=x@H
        f=abs(z)**2
        return (z*np.exp(f@np.expm1(-1j*np.array([[.34,.17],[.17,0]]))))@H
    if tag=='linear':
        return x*np.exp(-1j*np.array([.6,-.3]))
    k=.5 if tag=='Kerr' else .02
    return x*np.exp(abs(x)**2*np.expm1(-1j*np.array([k,0.])))
def random_pulses(n):
    return np.sqrt(nu/2)*(rng.normal(size=(n,2,d))+1j*rng.normal(size=(n,2,d)))
def probe(x,tag):
    before=amplitude(H@x,tag)
    after=H@amplitude(x,tag)
    return (norm2(x).sum(-1)-(before.conj()*after).real.sum((1,2)))/(4*d*nu)
x=random_pulses(2**18)
rows,checks,sampling=[],[],[]
for tag in ['linear','weak','Kerr','rotated','rare']:
    ratios=probe(x,tag)
    mu=ratios.mean()
    assert min(ratios)>-1e-12
    for K in [6,12,20,32,48]:
        M,F,C,R,B=blocks(tag,K)
        checks.append(dict(case=tag,K=K,thermal_tail=nbinom.sf(K,d,1/(1+nu)),
                 trace_infidelity=1-F,comm=C,comm_discrepancy=abs(C-d*nu*B)))
    for n in [4096,32768,len(x)]:
        a=x[:n,0]
        Z=amplitude(a,tag)
        fit=Z.T@a.conj()@np.linalg.inv(a.T@a.conj())
        sampling.append(dict(case=tag,n=n,mu=ratios[:n].mean(),se=ratios[:n].std()/np.sqrt(n),
                             fit_error=np.max(abs(M-fit))))
    assert np.max(abs(M-fit))<.01
    assert abs(C-d*nu*B)<1e-10
    assert 1-F<=(nu+1)*C+1e-10
    assert 2*mu<=R+.01 and R<=4*mu+.01 and B<=2*R+1e-10
    if tag=='Kerr':
        gamma=np.exp(-.5j)-1
        assert abs(M[0,0]-(1-nu*gamma)**-2)<1e-10
        analytic=(1-(1-2*nu*gamma.real+.5*nu**2*abs(gamma)**2)**-2)/(2*d)
        assert abs(mu-analytic)<.01
    if tag=='rare':
        assert abs(F-(1-2*11*weight(10))**2)<1e-10
    rows.append(dict(case=tag,mu=mu,residual=R,passive_error=B,comm=C,infidelity=1-F,
                     gap_bound=(nu+1)*C,measurement_bound=8*d*nu*(nu+1)*mu))
save(name+'-data',rows)
save(name+'-checks',checks)
save(name+'-sampling',sampling)
# Threshold comparison and tail. Total count is a gamma mixture of Poisson variables.
shots=20000
cap=20
bias=.0001
bg=.00001
eff=.8
tail=4*nbinom.sf(cap-1,5,.5)-cap*nbinom.sf(cap,4,.5)
j=np.arange(200)
assert abs(tail-np.sum(nbinom.pmf(j,4,.5)*np.maximum(j-cap,0)))<1e-12
p0=bias+bg
trial=[]
for count in range(13):
    upper=beta.ppf(.999,count+1,shots-count)
    limit=(cap*(upper+bias)/eff+tail)/(4*d*nu)
    trial.append(dict(events=count,p_upper=upper,tail=tail,mu_upper=limit,
                      fidelity_lower=1-8*d*nu*(nu+1)*limit,pass_ideal=binom.cdf(count,shots,p0)))
threshold=6
assert trial[threshold]['fidelity_lower']>.92 and trial[threshold]['pass_ideal']>.95
save(name+'-trials',trial)
control=[]
for p in [p0,trial[threshold]['p_upper'],.002]:
    scores=rng.binomial(shots,p,100000)
    control.append(dict(p=p,pass_exact=binom.cdf(threshold,shots,p),
                       pass_sample=np.mean(scores<=threshold)))
save(name+'-batches',control)
fig,(a,b)=figure(name,'What can nearly dark outputs tell us about a quantum device?',(11.6,4.15))
loc=np.arange(4)
r=rows[1:]
for i,(key,c,title) in enumerate([('infidelity',blue,'Thermal error'),('gap_bound',green,'From the commutator'),('measurement_bound',orange,'From light alone')]):
    a.scatter(loc,[s[key] for s in r],color=c,marker=['o','s','^'][i],s=55,label=title,zorder=4-i)
a.set_xticks(loc,['Weak','Kerr','Rotated','Rare flip'])
a.set(yscale='log',ylim=(3e-5,23),title='Bounds for four devices',ylabel='Infidelity or upper bound')
a.axhline(1,color=gray,ls=':',lw=1)
a.legend(loc='upper center',ncol=2,fontsize=8)
b.plot([t['events'] for t in trial],[100*t['fidelity_lower'] for t in trial],c=blue,marker='o',ms=4)
b.scatter(threshold,100*trial[threshold]['fidelity_lower'],s=65,color=green,label='Reserved cut',zorder=4)
b.axhline(90,color=orange,ls='--',label='90% target')
b.set(title='20,000 launches',ylabel='Certified thermal fidelity (%)',xlabel='Trials with any signal in the difference ports')
b.legend(fontsize=8)
finish(fig,name)
